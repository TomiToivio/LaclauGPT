"""Corpus-independent entity resolution (#313 Part B).

Pure standard library: no model, no network, no corpus, no corpus-derived fixture. The public repository ships the
*mechanism*; the reviewed registry and any real material stay private.
"""

from .cascade import REASONS, Alias, Identifier, Resolution, Resolver
from .codebook import audit, entries_from_v1, load, migrate_v1, regressions, validate_entry
from .normalise import classify_defect, lookup_key, split_qualifier
from .rules import Verdict, check, is_acronym_of

__all__ = [
    "REASONS",
    "Alias",
    "Identifier",
    "Resolution",
    "Resolver",
    "Verdict",
    "audit",
    "check",
    "classify_defect",
    "entries_from_v1",
    "is_acronym_of",
    "load",
    "lookup_key",
    "migrate_v1",
    "regressions",
    "split_qualifier",
    "validate_entry",
]
