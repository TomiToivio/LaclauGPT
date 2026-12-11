"""Lookup normalisation and defect classification for entity labels.

Pure standard library: no model, no network, no corpus. Everything here is deterministic so that a
resolution decision can be replayed and audited.

The central distinction: normalisation produces a *lookup key*, never a *merge decision*. Two labels that
share a key are candidates for the same entity; whether they are is decided by ``rules`` and, where the
rules refuse, by a human.
"""

from __future__ import annotations

import re
import unicodedata

_WS = re.compile(r"\s+")
_PUNCT = re.compile(r"[^\w\s-]", re.UNICODE)
_HONORIFIC = re.compile(
    r"^(mr|mrs|ms|dr|prof|professor|president|minister|mp|mep)\.?\s+", re.IGNORECASE
)

#: Defect codes, ordered by how safe a merge would be if this were the only difference.
DEFECT_CODES = (
    "exact",
    "case_only",
    "whitespace_only",
    "punctuation_only",
    "honorific_only",
    "diacritic_only",
    "abbreviation",
    "transliteration",
    "subsumption",
    "qualifier_only",
    "different",
)


def strip_diacritics(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def lookup_key(text: str, *, keep_hyphen: bool = True) -> str:
    """A stable key for alias matching.

    NFKC, casefold, optional diacritic folding, punctuation removed, whitespace collapsed. Hyphens are kept by
    default because ``coalition-party`` and ``coalition party`` are not reliably the same name, and removing the
    hyphen merges them silently.
    """
    if text is None:
        return ""
    folded = unicodedata.normalize("NFKC", str(text)).casefold()
    # Diacritics are folded so that `Müller` and `Muller` share a key; the source form is never lost, because
    # the key is only a lookup handle and the alias record keeps the label as written.
    folded = strip_diacritics(folded)
    if not keep_hyphen:
        folded = folded.replace("-", " ")
    folded = _PUNCT.sub(" ", folded)
    folded = _WS.sub(" ", folded).strip()
    folded = _HONORIFIC.sub("", folded)
    return folded


def split_qualifier(label: str) -> tuple[str, str]:
    """Split ``Name (Qualifier)`` into name and qualifier.

    The legacy EP24 convention is ``Name (Party; Country)`` and ``Place (Country)``. A qualifier is *not*
    automatically removable: it may be a translation gloss, a provenance note, or the only thing distinguishing
    two actors — which is why ``classify_defect`` reports ``qualifier_only`` as a review case, never a merge.
    """
    text = _WS.sub(" ", str(label or "")).strip()
    match = re.match(r"^(?P<name>.*?)\s*\((?P<qual>[^()]*)\)\s*$", text)
    if not match:
        return text, ""
    return match.group("name").strip(), match.group("qual").strip()


def classify_defect(left: str, right: str) -> tuple[str, ...]:
    """Classify the differences between two labels, most specific first.

    Returns a tuple of codes so a caller can ask "is this only a case difference?" without parsing prose.
    """
    a, b = str(left or ""), str(right or "")
    if a == b:
        return ("exact",)

    name_a, qual_a = split_qualifier(a)
    name_b, qual_b = split_qualifier(b)
    codes: list[str] = []

    if a.casefold() == b.casefold():
        codes.append("case_only")
    if _WS.sub("", a) == _WS.sub("", b):
        codes.append("whitespace_only")
    if _PUNCT.sub("", a) == _PUNCT.sub("", b):
        codes.append("punctuation_only")
    if strip_diacritics(a).casefold() == strip_diacritics(b).casefold():
        codes.append("diacritic_only")
    if lookup_key(a).replace(" ", "") == lookup_key(b).replace(" ", ""):
        codes.append("abbreviation")

    # Same name, different qualifier: undecidable by rule.
    if lookup_key(name_a) == lookup_key(name_b) and qual_a != qual_b:
        codes.append("qualifier_only")

    # One label contained in the other ("Party" vs "Party of Finland"): subsumption, not identity.
    ka, kb = lookup_key(name_a), lookup_key(name_b)
    if ka and kb and (ka in kb or kb in ka) and ka != kb:
        codes.append("subsumption")

    # Latin transliteration side by side with its source script.
    if any(ord(ch) > 0x2FF for ch in a) != any(ord(ch) > 0x2FF for ch in b):
        codes.append("transliteration")

    return tuple(codes) if codes else ("different",)
