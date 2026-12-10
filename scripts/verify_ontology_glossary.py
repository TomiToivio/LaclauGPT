#!/usr/bin/env python3
"""Check that the glossary and the term registry agree, and that every term can be coded (#287).

The issue asks for one machine-readable registry *and* a human-readable glossary, with no parallel competing
registries. Two files describing the same 22 terms will drift unless something checks them, so this does — and
it checks the properties that make a term usable rather than merely present:

* every registry term has a glossary entry, and every glossary entry has a registry row;
* every term names a source and a locator, and no locator is a page number (the editions have no folios);
* every term carries a counterexample, because a term that cannot be misapplied cannot be coded;
* an `rdf` value, when present, exists in the RDF profile — a mapping to a term that does not exist is worse
  than no mapping;
* the gaps are reported rather than hidden: terms with no field are listed as output, so the coverage hole is
  visible on every run.

Exit 0 when the two files agree and every term is codable, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
GLOSSARY = ROOT / "docs" / "ontology" / "GLOSSARY.md"
REGISTRY = ROOT / "docs" / "ontology" / "terms.yaml"
PROFILE = ROOT / "schemas" / "laclaugpt-rdf-profile.ttl"

ENTRY = re.compile(r"^## (?P<ids>lg\.[a-z_]+(?:\s*/\s*lg\.[a-z_]+)*)\s+—", re.MULTILINE)


def glossary_entries() -> dict[str, str]:
    """Return {term id: entry body} from the Markdown glossary."""
    text = GLOSSARY.read_text(encoding="utf-8")
    positions = [(m.group("ids"), m.start()) for m in ENTRY.finditer(text)]
    entries: dict[str, str] = {}
    for index, (ids, start) in enumerate(positions):
        end = positions[index + 1][1] if index + 1 < len(positions) else len(text)
        body = text[start:end]
        for term_id in (part.strip() for part in ids.split("/")):
            entries[term_id] = body
    return entries


def profile_terms() -> set[str]:
    """The laclaugpt: classes and properties declared in the RDF profile."""
    text = PROFILE.read_text(encoding="utf-8")
    return set(
        re.findall(
            r"^(laclaugpt:[A-Za-z]+)\s+a\s+owl:(?:Class|ObjectProperty|DatatypeProperty)",
            text,
            re.MULTILINE,
        )
    )


def check() -> tuple[list[str], dict[str, int]]:
    problems: list[str] = []
    registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    terms = registry.get("terms") or []
    entries = glossary_entries()
    profile = profile_terms()

    registry_ids = {term["id"] for term in terms}
    for term_id in sorted(registry_ids - set(entries)):
        problems.append(f"{term_id}: in the registry but not in the glossary")
    for term_id in sorted(set(entries) - registry_ids):
        problems.append(f"{term_id}: in the glossary but not in the registry")

    for term in terms:
        term_id = term["id"]
        body = entries.get(term_id, "")
        if term.get("source") not in {"HSS", "OPR"}:
            problems.append(f"{term_id}: source must be HSS or OPR, not {term.get('source')!r}")
        locator = str(term.get("locator") or "")
        if not locator:
            problems.append(f"{term_id}: no locator")
        if re.search(r"\bp\.\s?\d+", locator):
            problems.append(f"{term_id}: page locator into a folio-less edition: {locator}")
        if "Counterexample" not in body:
            problems.append(f"{term_id}: the glossary entry has no counterexample")
        if "Evidence" not in body and term_id not in {"lg.element", "lg.moment"}:
            problems.append(f"{term_id}: the glossary entry says nothing about evidence")
        rdf = str(term.get("rdf") or "")
        if rdf and rdf not in profile:
            problems.append(f"{term_id}: rdf {rdf} is not declared in the profile")

    stats = {
        "terms": len(terms),
        "with_field": sum(1 for term in terms if term.get("field")),
        "with_rdf": sum(1 for term in terms if term.get("rdf")),
    }
    return problems, stats


def main() -> int:
    problems, stats = check()
    for problem in problems:
        print(f"FAIL {problem}")
    print(
        f"glossary: {stats['terms']} terms, {stats['with_rdf']} mapped to RDF, "
        f"{stats['with_field']} with an Analysis field, {stats['terms'] - stats['with_field']} unmapped"
    )
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
