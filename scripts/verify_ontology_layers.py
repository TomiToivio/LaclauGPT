#!/usr/bin/env python3
"""Check the three-layer ontology contract (#293).

The layers only stay sane if their joins are mechanical:

1. every layer declares what it may and may not assert, and no layer is empty of that declaration;
2. every captured platform field names a Schema.org term and a destination — either a layer path or the
   explicit `capture_only` marker, so "we forgot to map this" cannot look like "we chose not to";
3. every destination path names a declared layer id;
4. every spaCy class maps to at least one of our types *or* explicitly to nothing (the numeric classes), and
   every mapping says what the class may never establish;
5. our own types that spaCy cannot supply are listed, so nobody assumes a label can create them;
6. the assertion unit requires an evidence span, because that is what stops a label becoming a finding.

Exit 0 when the contract holds, 1 with the violations listed.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "schemas" / "ontology_layers.v1.yaml"

FAILURES: list[str] = []


def fail(message: str) -> None:
    FAILURES.append(message)


def load() -> dict[str, Any]:
    with PROFILE.open(encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    if not isinstance(data, dict):
        raise SystemExit(f"{PROFILE} is not a mapping")
    return data


def check_layers(profile: dict[str, Any]) -> set[str]:
    layers = profile.get("layers") or []
    if not layers:
        fail("no layers declared")
        return set()
    ids = set()
    for layer in layers:
        layer_id = str(layer.get("id") or "")
        if not layer_id:
            fail(f"layer without an id: {layer!r}")
            continue
        if layer_id in ids:
            fail(f"duplicate layer id: {layer_id}")
        ids.add(layer_id)
        # A deferred layer is empty by decision and must say so; any other empty layer is an omission.
        if not layer.get("may_assert") and not layer.get("deferred"):
            fail(f"layer {layer_id} declares nothing it may assert and is not marked deferred")
        # An empty `may_not_assert` is how a layer quietly becomes all-powerful.
        if not layer.get("may_not_assert"):
            fail(f"layer {layer_id} declares no prohibition")
    expected_order = ["capture", "enrichment", "core_phase1", "core_phase2"]
    declared = [layer.get("id") for layer in layers]
    ordered = [layer_id for layer_id in declared if layer_id in expected_order]
    if ordered != expected_order:
        fail(f"layer order must be {' -> '.join(expected_order)}; found {declared}")
    return ids


def check_capture(profile: dict[str, Any], layer_ids: set[str]) -> None:
    fields = profile.get("capture_fields") or []
    if not fields:
        fail("no capture fields declared")
    seen = set()
    for row in fields:
        name = str(row.get("field") or "")
        if not name:
            fail(f"capture row without a field name: {row!r}")
            continue
        if name in seen:
            fail(f"duplicate capture field: {name}")
        seen.add(name)
        if not str(row.get("schemaorg") or ""):
            fail(f"capture field {name} has no Schema.org term")
        destination = str(row.get("destination") or "")
        if not destination:
            fail(f"capture field {name} has no destination")
            continue
        if destination == "capture_only":
            continue
        prefix = destination.split(".")[0]
        if prefix not in layer_ids:
            fail(f"capture field {name} points at undeclared layer {prefix!r}")


def check_spacy(profile: dict[str, Any]) -> None:
    mapping = profile.get("spacy_map") or {}
    if not mapping:
        fail("no spaCy mapping declared")
    for klass, spec in mapping.items():
        if not isinstance(spec, dict):
            fail(f"spaCy {klass} mapping is not a mapping")
            continue
        if "supports" not in spec or "never" not in spec:
            fail(f"spaCy {klass} must declare both `supports` and `never`")
            continue
        if not spec["never"]:
            fail(f"spaCy {klass} declares nothing it may never establish")
        # A class that maps to nothing must say so with an empty list, which is a decision.
        if not isinstance(spec["supports"], list):
            fail(f"spaCy {klass} supports must be a list")
    for numeric in ("TIME", "PERCENT", "MONEY", "QUANTITY", "ORDINAL", "CARDINAL"):
        spec = mapping.get(numeric)
        if spec is None:
            fail(f"spaCy {numeric} is unclassified; say explicitly that it yields no entity")
        elif spec.get("supports"):
            fail(f"spaCy {numeric} must not create an entity (found {spec['supports']})")


def check_own_types(profile: dict[str, Any]) -> None:
    own = profile.get("laclaugpt_only_types") or []
    if not own:
        fail("no laclaugpt-only types declared; spaCy would appear sufficient")
    for required in ("signifier", "demand", "articulation", "nodal_point", "floating_signifier", "ai_actor"):
        if required not in own:
            fail(f"laclaugpt-only type {required} missing: it cannot come from a NER label")


def check_assertion(profile: dict[str, Any]) -> None:
    assertion = profile.get("assertion") or {}
    required = set(assertion.get("required") or [])
    for field in ("evidence_span", "layer", "provenance", "review_status"):
        if field not in required:
            fail(f"assertion unit must require {field!r}")
    if assertion.get("abstention") != "allowed_and_required":
        fail("assertion unit must allow and require abstention")


def evaluate(profile: dict[str, Any]) -> list[str]:
    """Run every check against an in-memory profile and return the violations."""
    global FAILURES
    FAILURES = []
    layer_ids = check_layers(profile)
    check_capture(profile, layer_ids)
    check_spacy(profile)
    check_own_types(profile)
    check_assertion(profile)
    return list(FAILURES)


def self_test() -> int:
    """Prove the check fails on deliberately broken contracts.

    Without this, a guard that has never fired is indistinguishable from a guard that cannot fire — and the
    three mutations below are the ones that would silently pass a naive checker.
    """
    import copy

    base = load()
    mutations = {
        "capture field pointing at an undeclared layer": lambda p: p["capture_fields"][0].__setitem__(
            "destination", "core_phase9.evidence"
        ),
        "layer without a prohibition": lambda p: p["layers"][0].__setitem__("may_not_assert", []),
        "numeric spaCy class creating an entity": lambda p: p["spacy_map"]["MONEY"].__setitem__(
            "supports", ["entity"]
        ),
    }
    failures = 0
    for name, mutate in mutations.items():
        candidate = copy.deepcopy(base)
        mutate(candidate)
        if not evaluate(candidate):
            print(f" SELF-TEST FAILED: {name} was accepted")
            failures += 1
        else:
            print(f" self-test ok: {name} rejected")
    if evaluate(base):
        print(" SELF-TEST FAILED: the shipped profile does not hold")
        failures += 1
    print("ontology layers: self-test passed" if not failures else "ontology layers: self-test FAILED")
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--self-test" in args:
        return self_test()
    violations = evaluate(load())
    if violations:
        print("ONTOLOGY LAYER VIOLATIONS:")
        for message in violations:
            print(f" - {message}")
        return 1
    print("ontology layers: contract holds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
