"""The resolution cascade: a fixed order of evidence, with named abstention reasons (#313, comment A2).

Order matters, and it is the whole point of the module:

1. a stable published identifier;
2. a reviewed alias, valid inside its declared scope and time window;
3. an independently verifiable public fact;
4. candidate retrieval, for a human to decide;
5. refusal.

Similarity may *propose* candidates and may never *produce* a match. Every refusal names why, because a resolver
that abstains everywhere and one that merges everywhere fail differently and both are measurable.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

from . import rules
from .normalise import classify_defect, lookup_key, split_qualifier

Status = Literal["resolved", "ambiguous", "abstained"]

#: Refusal reasons. Stable strings: they are counted and reported, so they must not drift.
REASONS = (
    "no_candidate",
    "scope_mismatch",
    "outside_validity_window",
    "qualifier_only_difference",
    "transliteration",
    "conflicting_authorities",
    "vetoed_role_noun",
    "vetoed_actor_ideology",
    "vetoed_acronym",
    "vetoed_person_institution",
    "vetoed_reversed_order",
    "ambiguous_multiple_candidates",
    "no_published_identifier",
)


@dataclass(frozen=True)
class Alias:
    """A reviewed alias. The scope and the window belong to the *form*, not to the actor."""

    label: str
    canonical_id: str
    scope: str = ""            # e.g. country code or arena; empty means "global, and therefore unchecked"
    valid_from: str = ""       # ISO date; empty means open
    valid_to: str = ""
    language: str = ""


@dataclass(frozen=True)
class Identifier:
    """A stable published identifier (ORCID, party register id, Wikidata Q, official roster id)."""

    scheme: str
    value: str
    canonical_id: str = ""


@dataclass
class Resolution:
    status: Status
    canonical_id: str | None = None
    reason: str = ""
    candidates: list[str] = field(default_factory=list)
    method: str = ""
    defects: tuple[str, ...] = ()

    def as_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "canonical_id": self.canonical_id,
            "reason": self.reason,
            "candidates": list(self.candidates),
            "method": self.method,
            "defects": list(self.defects),
        }


class Resolver:
    """Evidence-ordered resolver over an in-memory registry. No network, no model."""

    def __init__(
        self,
        *,
        identifiers: list[Identifier] | None = None,
        aliases: list[Alias] | None = None,
        public_facts: dict[str, str] | None = None,
    ) -> None:
        self.identifiers = {(i.scheme.casefold(), str(i.value).strip()): i for i in (identifiers or [])}
        self.aliases = list(aliases or [])
        #: A public fact is a reviewed statement of the form "key -> canonical_id", e.g. an official roster row.
        self.public_facts = {lookup_key(k): v for k, v in (public_facts or {}).items()}

    # -- step 1 ---------------------------------------------------------------------------------------
    def by_identifier(self, scheme: str, value: str) -> Resolution | None:
        found = self.identifiers.get((scheme.casefold(), str(value).strip()))
        if not found or not found.canonical_id:
            return None
        return Resolution("resolved", found.canonical_id, method=f"identifier:{scheme}")

    # -- step 2 ---------------------------------------------------------------------------------------
    def by_alias(self, label: str, *, scope: str = "", on: str = "") -> Resolution | None:
        key = lookup_key(label)
        hits = [a for a in self.aliases if lookup_key(a.label) == key]
        if not hits:
            return None

        in_scope = [a for a in hits if not a.scope or (scope and a.scope.casefold() == scope.casefold())]
        if not in_scope:
            return Resolution("abstained", reason="scope_mismatch", method="alias", candidates=[a.canonical_id for a in hits])

        windowed = []
        for alias in in_scope:
            if on and alias.valid_to and on > alias.valid_to:
                continue
            if on and alias.valid_from and on < alias.valid_from:
                continue
            windowed.append(alias)
        if not windowed:
            return Resolution("abstained", reason="outside_validity_window", method="alias",
                              candidates=[a.canonical_id for a in in_scope])

        ids = sorted({a.canonical_id for a in windowed})
        if len(ids) == 1:
            return Resolution("resolved", ids[0], method="alias")
        return Resolution("ambiguous", reason="conflicting_authorities", method="alias", candidates=ids)

    # -- step 3 ---------------------------------------------------------------------------------------
    def by_public_fact(self, label: str) -> Resolution | None:
        canonical = self.public_facts.get(lookup_key(label))
        if not canonical:
            return None
        return Resolution("resolved", canonical, method="public_fact")

    # -- step 4 ---------------------------------------------------------------------------------------
    def candidates(self, label: str, *, scope: str = "") -> Resolution:
        """Propose candidates and apply the vetoes. Never resolves by similarity."""
        key = lookup_key(label)
        name, _ = split_qualifier(label)
        near = [a for a in self.aliases if lookup_key(a.label) != key and (
            key in lookup_key(a.label) or lookup_key(a.label) in key or lookup_key(name) == lookup_key(a.label)
        )]
        if not near:
            return Resolution("abstained", reason="no_candidate", method="candidates")

        vetoed, permitted = [], []
        for alias in near:
            verdict = rules.check(label, alias.label)
            if verdict.decision == "separate":
                vetoed.append((alias.canonical_id, verdict.reason))
            else:
                permitted.append(alias.canonical_id)

        if vetoed and not permitted:
            return Resolution("abstained", reason=f"vetoed_{vetoed[0][1]}", method="candidates",
                              candidates=[c for c, _ in vetoed],
                              defects=classify_defect(label, near[0].label))
        if not permitted:
            return Resolution("abstained", reason="no_candidate", method="candidates")

        ids = sorted(set(permitted))
        if len(ids) == 1:
            return Resolution("ambiguous", reason="ambiguous_multiple_candidates", method="candidates", candidates=ids)
        return Resolution("ambiguous", reason="ambiguous_multiple_candidates", method="candidates", candidates=ids)

    # -- the cascade ----------------------------------------------------------------------------------
    def resolve(
        self,
        label: str,
        *,
        scheme: str = "",
        value: str = "",
        scope: str = "",
        on: str = "",
    ) -> Resolution:
        if scheme and value:
            hit = self.by_identifier(scheme, value)
            if hit:
                return hit
        hit = self.by_alias(label, scope=scope, on=on)
        if hit and hit.status in {"resolved", "ambiguous"}:
            # An ambiguous alias is a *finding*: two reviewed entries claim the same form. Falling through to
            # candidate retrieval would hide it behind "no candidate" and lose the conflict that needs review.
            return hit
        fact = self.by_public_fact(label)
        if fact:
            return fact
        proposed = self.candidates(label, scope=scope)
        if hit and hit.status == "abstained" and not proposed.candidates:
            return hit
        return proposed
