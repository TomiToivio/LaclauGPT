"""Entity resolution: normalisation, vetoes, cascade and codebook audit (#313 Part B).

Synthetic fixtures only. No corpus content, no real person, no identifier from any study: the public repository
tests the mechanism, never the material.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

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
    lookup_key,
    migrate_v1,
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
