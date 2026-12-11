#!/usr/bin/env python3
"""Check the ontology crosswalk against the RDF profile (issue #259).

The point is not to validate Turtle (rdflib does that). The point is to catch the two failures this
kind of file always has:

* a term in the profile that nobody mapped, sitting in the vocabulary unowned;
* a mapping that claims more than it can — an ``equivalentClass`` between a general concept and a
  theoretical one, which quietly imports a doctrine nobody agreed to.

Exit 0 when the crosswalk covers the profile and every mapping is defensible; 1 otherwise.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "schemas" / "laclaugpt-rdf-profile.ttl"
CROSSWALK = ROOT / "schemas" / "ontology_crosswalk.v1.yaml"

RELATIONS = {"equivalentClass", "subClassOf", "closeMatch", "useInstead", "local"}

#: Terms whose meaning is the project's contribution. Claiming equivalence for one of these would
#: import a general concept and lose the distinction the pipeline exists to make.
THEORETICAL = {
    "laclaugpt:Articulation",
    "laclaugpt:DiscourseFormation",
    "laclaugpt:ChainOfEquivalence",
    "laclaugpt:Antagonism",
    "laclaugpt:DiscursiveFrontier",
    "laclaugpt:DiscursiveRoleAssignment",
    "laclaugpt:Signifier",
    "laclaugpt:Reading",
    "laclaugpt:Claim",
    "laclaugpt:hasEquivalentMoment",
}


def profile_terms() -> set[str]:
    """Every laclaugpt: term declared as a class or a property in the profile."""
    text = PROFILE.read_text(encoding="utf-8")
    declared = set(
        re.findall(
            r"^(laclaugpt:[A-Za-z]+)\s+a\s+owl:(?:Class|ObjectProperty|DatatypeProperty)",
            text,
            re.M,
        )
    )
    return declared


def crosswalk_terms(document: dict) -> dict[str, dict]:
    entries: dict[str, dict] = {}
    for key in ("terms", "stage1_extensions", "stage2_extensions"):
        for entry in document.get(key) or []:
            entries[entry["local"]] = {**entry, "_section": key}
    return entries


def check() -> list[str]:
    problems: list[str] = []
    document = yaml.safe_load(CROSSWALK.read_text(encoding="utf-8"))

    for key in ("version", "issue", "profile", "external_vocabularies", "terms"):
        if key not in document:
            problems.append(f"crosswalk is missing {key!r}")

    prefixes = set(document.get("external_vocabularies") or {})
    entries = crosswalk_terms(document)
    declared = profile_terms()

    for term in sorted(declared - set(entries)):
        problems.append(f"profile term not mapped: {term}")
    for term in sorted(set(entries) - declared):
        problems.append(f"crosswalk maps a term the profile does not declare: {term}")

    for term, entry in entries.items():
        relation = entry.get("relation")
        if relation not in RELATIONS:
            problems.append(f"{term}: unknown relation {relation!r}")
            continue
        if relation == "local":
            if not str(entry.get("reason") or "").strip():
                problems.append(
                    f"{term}: local term must say why nothing external fits"
                )
        else:
            target = str(entry.get("target") or "")
            if not target:
                problems.append(f"{term}: {relation} needs a target")
            elif target.split(":")[0] not in prefixes:
                problems.append(
                    f"{term}: target prefix {target.split(':')[0]!r} is not an approved vocabulary"
                )

    for term in THEORETICAL & set(entries):
        if entries[term]["relation"] == "equivalentClass":
            problems.append(
                f"{term}: a theoretical term must not be equivalentClass to a general one "
                "(use closeMatch or local with a reason)"
            )

    for pair in document.get("non_equivalences") or []:
        if len(pair.get("pair") or []) != 2:
            problems.append(f"non-equivalence must name a pair: {pair!r}")
        if not str(pair.get("why") or "").strip():
            problems.append(f"non-equivalence without a reason: {pair.get('pair')}")

    return problems


def main() -> int:
    problems = check()
    document = yaml.safe_load(CROSSWALK.read_text(encoding="utf-8"))
    entries = crosswalk_terms(document)
    local = sum(1 for entry in entries.values() if entry["relation"] == "local")
    reused = len(entries) - local

    for problem in problems:
        print(f"FAIL {problem}")
    print(
        f"crosswalk {document.get('version')}: {len(entries)} terms "
        f"({reused} mapped to {len(document.get('external_vocabularies') or {})} vocabularies, "
        f"{local} local with a stated reason), "
        f"{len(document.get('non_equivalences') or [])} explicit non-equivalences"
    )
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
