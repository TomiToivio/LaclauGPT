"""Entity resolution: normalisation, vetoes, cascade and codebook audit (#313 Part B).

Synthetic fixtures only. No corpus content, no real person, no identifier from any study: the public repository
tests the mechanism, never the material.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
import yaml

# The meta-repo has no top-level `tests/` package (its CI asserts that), so this file is run from anywhere by
# putting the repository root on the path itself.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.entity_resolution import (
    Alias,
    Identifier,
    Resolver,
    audit,
    check,
    classify_defect,
    entries_from_v1,
    load,
    lookup_key,
    migrate_v1,
    regressions,
    split_qualifier,
    validate_entry,
)

# ------------------------------------------------------------------ normalisation --


def test_diacritics_fold_into_one_lookup_key():
    assert lookup_key("Müller") == lookup_key("Muller")


def test_hyphen_is_kept_because_removing_it_merges_different_names():
    assert lookup_key("coalition-party") != lookup_key("coalition party")


def test_honorific_is_not_part_of_the_key():
    assert lookup_key("Dr. Example Name") == lookup_key("Example Name")


def test_qualifier_is_split_not_discarded():
    name, qualifier = split_qualifier("Example Party (Finland)")
    assert name == "Example Party" and qualifier == "Finland"


def test_case_only_difference_is_classified_as_syntactic():
    assert "case_only" in classify_defect("Example Party", "example party")


def test_qualifier_only_difference_is_classified_apart():
    assert "qualifier_only" in classify_defect("Example Party (Finland)", "Example Party (Sweden)")


# ------------------------------------------------------------------------- vetoes --


def test_case_difference_may_merge():
    assert check("Example Party", "example party").may_merge


def test_role_noun_never_merges_with_a_named_actor():
    verdict = check("politician", "Example Politician")
    assert verdict.decision == "separate"
    assert verdict.reason == "role_noun_vs_named_actor"


def test_actor_and_ideology_are_separate():
    verdict = check("Keynes", "Keynesianism")
    assert verdict.decision == "separate"
    assert verdict.reason == "actor_vs_ideology"


def test_two_institutional_acronyms_differing_by_a_letter_are_separate():
    verdict = check("European Commission", "European Community")
    assert verdict.decision == "separate"


def test_person_and_institution_built_from_that_person_are_separate():
    verdict = check("Example Minister", "Example Minister Institute")
    assert verdict.decision == "separate"


def test_transliteration_goes_to_review_not_to_merge():
    verdict = check("Пример", "Primer")
    assert verdict.decision == "review"
    assert verdict.reason == "transliteration"


def test_same_name_different_qualifier_goes_to_review():
    verdict = check("Example Party (Finland)", "Example Party (Sweden)")
    assert verdict.decision == "review"
    assert verdict.reason == "qualifier_only"


def test_subsumption_is_a_proposal_not_a_merge():
    verdict = check("Example Party of Finland", "Example Party")
    assert verdict.decision == "review"


# ------------------------------------------------------------------------- cascade --


def _resolver() -> Resolver:
    return Resolver(
        identifiers=[Identifier("orcid", "0000-0000-0000-0000", "person:example")],
        aliases=[
            Alias("Example Person", "person:example", scope="FI", language="en"),
            Alias("Esim Erkki", "person:example", scope="FI", language="fi"),
            Alias("Former Name", "person:example", scope="FI", valid_to="2020-01-01"),
            Alias("Ambiguous Label", "party:a", scope="FI"),
            Alias("Ambiguous Label", "party:b", scope="FI"),
        ],
        public_facts={"Example Town": "place:example-town"},
    )


def test_identifier_wins_before_any_string_matching():
    result = _resolver().resolve("totally different label", scheme="orcid", value="0000-0000-0000-0000")
    assert result.status == "resolved"
    assert result.method == "identifier:orcid"


def test_alias_resolves_inside_its_scope():
    result = _resolver().resolve("Esim Erkki", scope="FI")
    assert result.status == "resolved" and result.canonical_id == "person:example"


def test_alias_outside_its_scope_abstains_with_a_named_reason():
    result = _resolver().resolve("Esim Erkki", scope="SE")
    assert result.status == "abstained"
    assert result.reason == "scope_mismatch"


def test_a_form_outside_its_validity_window_abstains():
    result = _resolver().resolve("Former Name", scope="FI", on="2026-01-01")
    assert result.status == "abstained"
    assert result.reason == "outside_validity_window"


def test_conflicting_aliases_are_reported_not_chosen_between():
    result = _resolver().resolve("Ambiguous Label", scope="FI")
    assert result.status == "ambiguous"
    assert result.reason == "conflicting_authorities"
    assert result.candidates == ["party:a", "party:b"]


def test_a_public_fact_resolves_without_similarity():
    result = _resolver().resolve("Example Town")
    assert result.status == "resolved" and result.method == "public_fact"


def test_an_unknown_label_abstains_rather_than_guessing():
    result = _resolver().resolve("Nothing Like Anything Else")
    assert result.status == "abstained"
    assert result.reason == "no_candidate"


def test_similarity_only_ever_proposes():
    resolver = Resolver(aliases=[Alias("Example Party of Finland", "party:example", scope="FI")])
    result = resolver.resolve("Example Party")
    assert result.status in {"ambiguous", "abstained"}
    assert result.canonical_id is None


# ------------------------------------------------------------------------ codebook --


def test_validate_flags_a_bare_alias_string():
    entry = {"id": "x", "kind": "topic", "label": "X", "definition": "d", "status": "proposed",
             "version": "2", "aliases": ["bare"]}
    assert "alias_is_bare_string" in validate_entry(entry)


def test_reviewed_entry_requires_a_reviewer():
    entry = {"id": "x", "kind": "topic", "label": "X", "definition": "d", "status": "reviewed", "version": "2"}
    assert "reviewed_without_reviewer" in validate_entry(entry)


def test_migration_does_not_invent_scope_or_language():
    migrated = migrate_v1([{"label": "Topic", "aliases": ["Alias One"]}])
    alias = migrated[0]["aliases"][0]
    assert alias["label"] == "Alias One"
    assert alias["scope"] == "" and alias["language"] == ""
    assert migrated[0]["migrated_from"] == "v1"


def test_audit_counts_signed_fields_rather_than_describing_them():
    entries = [
        {"id": "a", "kind": "topic", "label": "A", "definition": "d", "status": "proposed", "version": "2",
         "scope": "S", "authority_ids": ["x"], "valid_from": "2020-01-01", "reviewed_by": "r", "aliases": []},
        {"id": "b", "kind": "topic", "label": "B", "definition": "d", "status": "proposed", "version": "2",
         "aliases": ["bare"]},
    ]
    result = audit(entries)
    assert result["entries"] == 2
    assert result["signed_counts"]["scope"] == 1
    assert result["entries_with_bare_aliases"] == 1
    assert result["fully_signed"] is False


# ------------------------------------------------------- the live v1 codebook shape --


def _v1_document() -> dict:
    """The shape the shared codebooks actually have: bilingual blocks, signifiers, no scope, no reviewer."""
    return {
        "codebook_id": "ai26",
        "format_version": "1",
        "version": "2026-12-10.2",
        "entries": [
            {
                "kind": "sign",
                "id": "example_sign",
                "english": {
                    "signified": "Example sign",
                    "definition": "A sign used by the fixture.",
                    "signifiers": {"symbols": ["example", "the example"]},
                },
                "finnish": {
                    "signified": "Esimerkki",
                    "definition": "Testimerkitsijä.",
                    "signifiers": {"symbols": ["esimerkki"]},
                },
                "provenance": "public-theory",
                "state": "PROVISIONAL",
            },
            {
                "kind": "formation",
                "id": "example_formation",
                "english": {"label": "Formation", "definition": "A formation."},
                "finnish": {"label": "Formaatio"},
                "aliases": ["formationism"],
                "state": "discovered",
            },
        ],
    }


def test_v1_adapter_tags_the_language_the_block_states_and_nothing_else():
    entries = entries_from_v1(_v1_document())
    sign = entries[0]
    by_label = {alias["label"]: alias for alias in sign["aliases"]}
    assert by_label["example"]["language"] == "en"
    assert by_label["esimerkki"]["language"] == "fi"
    assert all(alias["scope"] == "" for alias in sign["aliases"]), "v1 scope is unchecked, not global"
    assert all(alias["valid_from"] == "" for alias in sign["aliases"])


def test_v1_adapter_keeps_the_codebook_kind_instead_of_translating_it():
    entries = entries_from_v1(_v1_document())
    assert [entry["kind"] for entry in entries] == ["sign", "formation"], (
        "a sign is not a signifier and a formation is not a topic: translating the kind changes the claim"
    )
    assert all(validate_entry(entry) == [] for entry in entries)


def test_v1_adapter_leaves_unrecorded_fields_empty_rather_than_plausible():
    entries = entries_from_v1(_v1_document())
    assert entries[0]["scope"] == "" and entries[0]["authority_ids"] == []
    assert entries[0]["reviewed_by"] == ""
    assert entries[0]["version"] == "2026-12-10.2", "the entry carries the document version it came from"
    assert entries[0]["status"] == "proposed" and entries[1]["status"] == "proposed"


def test_an_entry_without_an_english_definition_is_still_read_from_the_finnish_block():
    document = _v1_document()
    del document["entries"][1]["english"]["definition"]
    entry = entries_from_v1(document)[1]
    assert entry["definition"] == ""
    assert entry["label"] == "Formation", "the label still exists; only what is absent stays absent"


def test_load_reads_a_v1_document_through_the_adapter(tmp_path):
    path = tmp_path / "codebook.yaml"
    path.write_text(yaml.safe_dump(_v1_document(), allow_unicode=True), encoding="utf-8")
    entries = load(path)
    assert len(entries) == 2
    assert entries[0]["migrated_from"] == "v1"
    assert audit(entries)["entries"] == 2


def test_audit_counts_alias_languages_separately_from_entries():
    entries = entries_from_v1(_v1_document())
    result = audit(entries)
    assert result["aliases"] == 4
    assert result["aliases_with_language"] == 3, "the top-level formation alias states no language"
    assert result["aliases_with_scope"] == 0
    assert result["signed_share"]["definition"] == 1.0


def test_a_signed_share_drop_is_a_regression_and_a_rise_is_not():
    baseline = {"signed_share": {"definition": 1.0, "scope": 0.5}}
    worse = {"signed_share": {"definition": 1.0, "scope": 0.25}}
    better = {"signed_share": {"definition": 1.0, "scope": 0.75}}
    assert regressions(worse, baseline) == ["scope: 0.500 -> 0.250"]
    assert regressions(better, baseline) == []
    assert regressions(worse, baseline, tolerance=0.3) == [], "tolerance absorbs a deliberate, bounded drop"


def test_the_gate_and_its_baseline_agree_end_to_end(tmp_path):
    """The gate has to be exercised as a gate: a baseline recorded, then a signed-share drop refused."""
    from tools.codebook_audit import main

    codebook = tmp_path / "codebook.yaml"
    baseline_dir = tmp_path / "audit"
    codebook.write_text(yaml.safe_dump(_v1_document(), allow_unicode=True), encoding="utf-8")
    argv = ["--codebooks-dir", str(tmp_path), "--baseline-dir", str(baseline_dir)]

    assert main(argv + ["--update-baselines"]) == 0
    assert main(argv) == 0

    document = _v1_document()
    del document["entries"][0]["english"]["definition"]
    del document["entries"][0]["finnish"]["definition"]
    codebook.write_text(yaml.safe_dump(document, allow_unicode=True), encoding="utf-8")
    assert main(argv) == 1, "one of two entries lost its definition, so signed share fell from 1.0 to 0.5"
