#!/usr/bin/env python3
"""Offline guard for the AI26 arena contract (issue #214).

Reads `schemas/ai26_arena_v1.json` and its synthetic cases in
`fixtures/cross_module/ai26_arena_v1.json` and asserts what Collection, Analysis and
Visualization are allowed to assume: three arenas, assignment by context and role with
evidence, multiple and unknown values permitted, and the grassroots safeguards that keep
ordinary participants out of the analytical and published record.

Contacts nothing; the exit status is the gate.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "ai26_arena_v1.json"
FIXTURE = ROOT / "fixtures" / "cross_module" / "ai26_arena_v1.json"

EXPECTED_ARENAS = {"elite", "parliamentary", "grassroots"}
EXPECTED_DIMENSIONS = {"arena", "geography", "language", "actor_type", "ai_relevance"}


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check_contract(schema: dict, fixture: dict) -> None:
    assert schema["contract"] == "ai26-arena"
    assert schema["version"] == fixture["contract_version"], "fixture and schema versions must agree"
    assert set(schema["arenas"]) == EXPECTED_ARENAS, sorted(schema["arenas"])
    for name, arena in schema["arenas"].items():
        assert arena["definition"].strip(), name
        assert arena["examples"], name

    assert set(schema["dimensions"]["separate"]) == EXPECTED_DIMENSIONS
    rules = " ".join(schema["dimensions"]["rules"]).lower()
    assert "not an immutable identity" in rules
    assert "never inferred from arena" in rules

    assignment = schema["assignment"]
    assert assignment["multiple_allowed"] is True
    assert assignment["unknown_allowed"] is True
    assert assignment["evidence_required"] is True
    assert assignment["from_actor_identity"] is False
    assert assignment["from_platform"] is False
    assert assignment["from_hashtag"] is False
    assert assignment["organization_blanket_rule"] is False

    grassroots = schema["grassroots"]
    assert grassroots["anonymise_participants_in_analysis_and_publication"] is True
    assert grassroots["relevance_gate_before_analysis"] is True
    assert grassroots["exclusion_reasons_recorded"] is True
    assert grassroots["infer_identity_or_link_pseudonyms"] is False
    assert grassroots["identifying_details_allowed_in_publication"] is False


def check_cases(fixture: dict) -> None:
    cases = {case["id"]: case for case in fixture["cases"]}
    assert len(cases) == len(fixture["cases"]), "case ids must be unique"

    # 1. Overlapping public roles are allowed, with evidence, and not derived from identity.
    overlap = cases["overlapping-roles"]
    assert overlap["expect"]["arena_count"] == len(overlap["record"]["arena"]) >= 2
    assert overlap["record"]["assignment_evidence"], "a multi-arena assignment needs evidence"
    assert overlap["expect"]["derived_from_identity"] is False

    # 2. An organization's official account and an ordinary participant are not one arena.
    org = cases["organization-account-and-participant"]
    roles = {c["role"]: c for c in org["record"]["contributions"]}
    assert roles["organization_official_account"]["arena"] != roles["ordinary_participant"]["arena"]
    assert roles["ordinary_participant"]["anonymised"] is True
    assert org["expect"]["blanket_rule_applied"] is False

    # 3. Unknown stays unknown; nothing defaults it to the platform's usual arena.
    unknown = cases["unknown-arena"]
    assert unknown["record"]["arena"] == ["unknown"]
    assert unknown["record"]["assignment_evidence"] is None
    assert unknown["expect"]["defaulted"] is False

    # 4. The relevance gate runs before analysis; the arena and the reason survive.
    gate = cases["grassroots-relevance-gate"]
    assert gate["record"]["excluded_before_analysis"] is True
    assert gate["record"]["analysis_performed"] is False
    assert gate["record"]["exclusion_reason"].strip()
    assert gate["record"]["arena"] == ["grassroots"]

    # 5. Publication carries no identifier; the restricted record keeps its reference.
    privacy = cases["privacy-safe-presentation"]
    published = privacy["record"]["published_view"]
    assert all(published[k] is None for k in ("author", "source_url"))
    assert privacy["record"]["restricted_view"]["raw_ref"].startswith("fixture://")
    assert privacy["expect"]["published_identifiers"] == 0

    # 6. A hashtag is a discovery cue, never a formation or an ideology label.
    tag = cases["hashtag-is-not-ideology"]
    assert tag["record"]["formation"] is None
    assert tag["record"]["ideology"] is None


def main() -> int:
    schema, fixture = _load(SCHEMA), _load(FIXTURE)
    check_contract(schema, fixture)
    print(f"ok    arena contract {schema['version']}: {len(schema['arenas'])} arenas, "
          f"{len(schema['dimensions']['separate'])} separate dimensions")
    check_cases(fixture)
    print(f"ok    {len(fixture['cases'])} synthetic cases: overlap, organization vs participant, "
          "unknown, relevance gate, privacy, hashtag")
    print("all AI26 arena checks passed")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"FAIL  {exc}", file=sys.stderr)
        sys.exit(1)
