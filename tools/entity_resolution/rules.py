"""The merge vetoes: cases where no similarity score may authorise a merge (#313, comment A3).

The list is closed on purpose. Each class is a case where the *difference carries the claim*, so merging
destroys the finding rather than deduplicating a nuisance.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

from .normalise import classify_defect, lookup_key, split_qualifier

Decision = Literal["merge", "review", "separate"]

#: Words that mark an evaluative reversal ("not X but Y", "X, however Y").
CONTRAST_MARKERS = ("not", "but", "however", "whereas", "instead", "rather", "yet")

#: Role nouns: an actor may *be* a politician, but "politician" is not a person's name.
ROLE_NOUNS = frozenset({
    "politician", "politicians", "voter", "voters", "candidate", "candidates", "campaigner",
    "campaigners", "influencer", "influencers", "activist", "activists", "journalist",
    "journalists", "citizen", "citizens", "audience", "supporters", "volunteers", "speaker",
})

#: Institutional suffixes that make an acronym-bearing label an organisation rather than a person.
INSTITUTION_WORDS = frozenset({
    "party", "union", "commission", "parliament", "ministry", "agency", "institute", "foundation",
    "association", "council", "committee", "bank", "fund", "authority", "office", "department",
    "community", "assembly", "court", "tribunal",
})

#: Ideology suffixes: "Keynesianism" is not "Keynes".
IDEOLOGY_SUFFIXES = ("ism", "ist", "ian", "ean", "ism's")


@dataclass(frozen=True)
class Verdict:
    """The outcome of a pairwise check, with the reason stated as a code."""

    decision: Decision
    reason: str

    @property
    def may_merge(self) -> bool:
        return self.decision == "merge"


def _is_role(label: str) -> bool:
    return lookup_key(split_qualifier(label)[0]) in ROLE_NOUNS


def _is_institution(label: str) -> bool:
    name = lookup_key(split_qualifier(label)[0])
    return any(word in name.split() for word in INSTITUTION_WORDS)


def _acronym(label: str) -> str:
    words = [w for w in lookup_key(split_qualifier(label)[0]).split() if w]
    if len(words) < 2:
        return ""
    return "".join(word[0] for word in words)


def _ideology_of(person: str) -> str:
    key = lookup_key(person)
    return key


def check(left: str, right: str) -> Verdict:
    """Decide whether two labels may be merged, must be reviewed, or are separate.

    Rules run from the most destructive error to the least: a veto that fires on a *substring* of the evidence
    still vetoes, because the cost of a wrong merge is a false claim about a political actor.
    """
    if not left or not right:
        return Verdict("separate", "empty_label")

    name_l, qual_l = split_qualifier(left)
    name_r, qual_r = split_qualifier(right)
    key_l, key_r = lookup_key(name_l), lookup_key(name_r)

    if not key_l or not key_r:
        return Verdict("review", "no_lookup_key")
    if key_l == key_r and qual_l == qual_r:
        return Verdict("merge", "same_key_same_qualifier")

    # 1. A role noun is never a named actor. "the politician" and "Sanna Marin" are not one entity.
    if _is_role(left) != _is_role(right) and (key_l in key_r or key_r in key_l):
        return Verdict("separate", "role_noun_vs_named_actor")
    if _is_role(left) and _is_role(right) and key_l != key_r:
        return Verdict("separate", "two_distinct_roles")

    # 2. An actor and the ideology named after it. Derivation adds a suffix, so test the suffix, not equality
    #    with a fixed list: "Keynes" -> "Keynesianism" and "Marx" -> "Marxism" must both fire.
    for a, b in ((key_l, key_r), (key_r, key_l)):
        if b.startswith(a) and len(b) > len(a):
            stem_suffix = b[len(a):]
            if stem_suffix in IDEOLOGY_SUFFIXES or stem_suffix in {"n", "ianism", "ism's", "ians"}:
                return Verdict("separate", "actor_vs_ideology")

    # 3. Same name, different qualifier: undecidable by rule, so it is reviewed. Checked before the acronym
    #    tests, because "Example Party (Finland)" and "Example Party (Sweden)" share an initialism and would
    #    otherwise be scattered by the collision rule.
    if "qualifier_only" in classify_defect(left, right):
        return Verdict("review", "qualifier_only")

    # 4. Two institutional acronyms: equal initialism for different bodies, or one letter apart.
    acr_l, acr_r = _acronym(left), _acronym(right)
    if acr_l and acr_r and len(acr_l) <= 6 and len(acr_r) <= 6 and _is_institution(left) and _is_institution(right):
        # Same initialism for different institutions is worse than different initialisms: "European Commission"
        # and "European Community" are both EC, and merging them would silently equate two treaty bodies.
        if acr_l == acr_r and key_l != key_r:
            return Verdict("separate", "acronym_collision")
        # Different by one or two letters: EC vs EP, SPD vs SDP.
        if len(acr_l) == len(acr_r) and sum(a != b for a, b in zip(acr_l, acr_r)) <= 2:
            return Verdict("separate", "acronyms_differ_by_letter")

    # 5. A person and an institution built from that person ("Marin" vs "Marin Institute").
    if _is_institution(left) != _is_institution(right) and (key_l in key_r or key_r in key_l):
        return Verdict("separate", "person_vs_institution")

    # 6. Reversed order under a contrast marker: "AI for workers" vs "workers for AI".
    words_l, words_r = key_l.split(), key_r.split()
    if sorted(words_l) == sorted(words_r) and words_l != words_r:
        if any(marker in words_l + words_r for marker in CONTRAST_MARKERS):
            return Verdict("separate", "reversed_order_under_contrast")

    defects = classify_defect(left, right)

    # 7. A transliteration beside its source script: a human decides, and the pairing is recorded.
    if "transliteration" in defects:
        return Verdict("review", "transliteration")

    # Only these are safe to merge automatically.
    if defects[0] in {"case_only", "whitespace_only", "punctuation_only", "diacritic_only"}:
        return Verdict("merge", f"syntactic:{defects[0]}")

    # Subsumption and abbreviation are proposals, never merges.
    if {"subsumption", "abbreviation"} & set(defects):
        return Verdict("review", "subsumption_or_abbreviation")

    return Verdict("review", "unclassified_difference")


def is_acronym_of(short: str, long: str) -> bool:
    """Whether ``short`` is the initialism of ``long`` (used by the crate, not by the vetoes)."""
    words = [w for w in re.split(r"[\s\-]+", long) if w]
    if len(words) < 2:
        return False
    return "".join(w[0] for w in words).casefold() == short.strip().casefold()
