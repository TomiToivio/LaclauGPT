"""Codebook entries: validation, migration from bare-alias v1, and the audit that turns a complaint into a number.

A v1 codebook stores ``aliases: ["Finns Party", "Perussuomalaiset"]``. That shape cannot hold a language, a scope
or a validity window, so a reviewer's decision has nowhere to live and the same string is re-litigated every run.
v2 makes each alias an object and each entry carry its own provenance and review state (#313, Part B.1).

The repository's live codebooks are still format version 1 — bilingual entry blocks, signifiers rather than alias
objects, no scope, no reviewer. ``entries_from_v1`` reads that shape as it is, instead of asking anyone to rewrite
a pinned codebook, so the audit can report for the codebooks that actually exist how many entries are able to
record each signed field. That is what turns "the codebooks need improving" into a number.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = ("id", "kind", "label", "definition", "status", "version")
KINDS = {
    # Entity kinds: a row in the resolved registry refers to a kind of thing.
    "person", "organisation", "party", "place", "country", "role", "topic", "signifier", "emotion",
    # Codebook-vocabulary kinds, preserved verbatim by the v1 adapter rather than translated: a `sign` is not a
    # `signifier` entry and a `formation` is not a `topic`. Translating them would quietly change what is stored.
    "concept", "sign", "formation", "actor_role",
}
STATUSES = {"proposed", "reviewed", "superseded"}
PROVENANCE_CLASSES = {"public", "restricted", "synthetic"}
SIGNED_FIELDS = ("definition", "scope", "authority_ids", "valid_from", "reviewed_by")
V1_STATE_TO_STATUS = {"PROVISIONAL": "proposed", "CANONICAL": "reviewed", "discovered": "proposed"}


def validate_entry(entry: Mapping[str, Any]) -> list[str]:
    """Return a list of problems; empty means the entry is structurally valid."""
    problems: list[str] = []
    for field in REQUIRED_FIELDS:
        if not entry.get(field):
            problems.append(f"missing:{field}")
    if entry.get("kind") and entry["kind"] not in KINDS:
        problems.append(f"bad_kind:{entry['kind']}")
    if entry.get("status") and entry["status"] not in STATUSES:
        problems.append(f"bad_status:{entry['status']}")
    if entry.get("provenance_class") and entry["provenance_class"] not in PROVENANCE_CLASSES:
        problems.append(f"bad_provenance_class:{entry['provenance_class']}")

    for alias in entry.get("aliases", []) or []:
        if isinstance(alias, str):
            problems.append("alias_is_bare_string")
            break
        if not alias.get("label"):
            problems.append("alias_without_label")
            break

    if entry.get("status") == "reviewed" and not entry.get("reviewed_by"):
        problems.append("reviewed_without_reviewer")
    return problems


#: Alias record template used during v1 migration; every field carries an explicit default.
_BARE_ALIAS_TEMPLATE = {
    "language": "",
    "scope": "",
    "valid_from": "",
    "valid_to": "",
    "reviewed_by": "",
}


def migrate_v1(entries: Iterable[Mapping[str, Any]], *, version: str = "2.0.0") -> list[dict[str, Any]]:
    """Turn bare-alias entries into v2 alias objects without inventing any metadata.

    Everything the old shape could not express is left empty *and marked as unknown*, rather than filled with a
    plausible default: an empty scope means "unchecked", not "global".
    """
    migrated: list[dict[str, Any]] = []
    for raw in entries:
        aliases = [_make_alias(a) for a in raw.get("aliases") or []]
        entry = _build_entry(raw, version, aliases)
        migrated.append(entry)
    return migrated


def _make_alias(alias: str | Mapping[str, Any]) -> dict[str, Any]:
    """Convert one alias from the input format to a v2 alias object."""
    if isinstance(alias, str):
        out = dict(_BARE_ALIAS_TEMPLATE)
        out["label"] = alias.strip()
        return out
    return dict(alias)


def _build_entry(raw: Mapping[str, Any], version: str, aliases: list[dict[str, Any]]) -> dict[str, Any]:
    """Assemble one v2 entry from a raw source row."""
    return {
        "id": raw.get("id") or raw.get("label", ""),
        "kind": raw.get("kind", "topic"),
        "label": raw.get("label", ""),
        "definition": raw.get("definition", ""),
        "inclusion": raw.get("inclusion", ""),
        "exclusion": raw.get("exclusion", ""),
        "scope": raw.get("scope", ""),
        "provenance_class": raw.get("provenance_class", "public"),
        "sources": list(raw.get("sources") or []),
        "aliases": aliases,
        "authority_ids": list(raw.get("authority_ids") or []),
        "synthetic_examples": list(raw.get("synthetic_examples") or []),
        "ambiguity_flags": list(raw.get("ambiguity_flags") or []),
        "version": version,
        "status": raw.get("status", "proposed"),
        "reviewed_by": raw.get("reviewed_by", ""),
        "reviewed_on": raw.get("reviewed_on", ""),
        "migrated_from": "v1",
    }


def _dedupe(items: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    kept: list[str] = []
    for item in items:
        text = str(item).strip()
        if text and text not in seen:
            seen.add(text)
            kept.append(text)
    return kept


def _v1_aliases(raw: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Surface forms with the language the source states, and with nothing it does not state.

    A bilingual codebook says which block a form came from, so ``en``/``fi`` is read off the structure rather than
    guessed from spelling. Top-level ``aliases`` carry no language, so they stay unlabelled instead of being
    assigned one. Scope and validity stay empty because v1 cannot express them — empty means unchecked, not global.
    """
    aliases: list[dict[str, Any]] = []
    for language, block_key in (("en", "english"), ("fi", "finnish")):
        block = raw.get(block_key) or {}
        forms = list(block.get("aliases") or []) + list((block.get("signifiers") or {}).get("symbols") or [])
        for form in _dedupe(forms):
            aliases.append({
                "label": form,
                "language": language,
                "scope": "",
                "valid_from": "",
                "valid_to": "",
                "reviewed_by": "",
            })
    for form in _dedupe(raw.get("aliases") or []):
        aliases.append({
            "label": form,
            "language": "",
            "scope": "",
            "valid_from": "",
            "valid_to": "",
            "reviewed_by": "",
        })
    return aliases


def _v1_sources(raw: Mapping[str, Any]) -> list[str]:
    urls: list[str] = []
    for block_key in ("english", "finnish"):
        url = (raw.get(block_key) or {}).get("wikipedia")
        if url:
            urls.append(str(url))
    for source in raw.get("sources") or []:
        if isinstance(source, Mapping):
            urls.append(str(source.get("url") or source.get("citation") or ""))
        else:
            urls.append(str(source))
    return _dedupe(urls)


def entries_from_v1(document: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Read a format-version-1 codebook document into the v2 entry shape, inventing no metadata.

    Everything v1 can say is carried over: id and kind verbatim, label and definition from the bilingual block,
    surface forms with their block language, the document version, and the entry state mapped onto a v2 status.
    Everything v1 cannot say — entry scope, authority ids, validity window, reviewer — is left empty rather than
    filled with a plausible default, because an empty field means "not recorded" and a filled one would be a claim.
    """
    version = str(document.get("version", ""))
    entries: list[dict[str, Any]] = []
    for raw in document.get("entries") or []:
        english = raw.get("english") or {}
        finnish = raw.get("finnish") or {}
        entries.append({
            "id": str(raw.get("id", "")),
            "kind": str(raw.get("kind", "")),
            "label": str(english.get("label") or english.get("signified")
                         or finnish.get("label") or finnish.get("signified") or raw.get("id", "")),
            "definition": str(english.get("definition") or finnish.get("definition") or ""),
            "scope": "",
            "sources": _v1_sources(raw),
            "aliases": _v1_aliases(raw),
            "authority_ids": [],
            "version": version,
            "status": V1_STATE_TO_STATUS.get(str(raw.get("state", "")), "proposed"),
            "reviewed_by": "",
            "migrated_from": "v1",
        })
    return entries


def audit(entries: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Count how many entries carry each signed field, and how many would fail validation.

    The audit is a *gate*: it is meant to be run per release and compared, because "the codebooks need improving"
    is unfalsifiable while "signed share dropped from 0.42 to 0.31" is not.
    """
    rows = list(entries)
    total = len(rows)
    signed = {field: 0 for field in SIGNED_FIELDS}
    invalid = 0
    bare_aliases = 0
    aliases = 0
    aliases_with_language = 0
    aliases_with_scope = 0
    for entry in rows:
        if validate_entry(entry):
            invalid += 1
        for field in SIGNED_FIELDS:
            value = entry.get(field)
            if value not in (None, "", [], {}):
                signed[field] += 1
        for alias in entry.get("aliases", []) or []:
            if isinstance(alias, str):
                bare_aliases += 1
                continue
            aliases += 1
            if alias.get("language"):
                aliases_with_language += 1
            if alias.get("scope"):
                aliases_with_scope += 1
    share = {field: (count / total if total else 0.0) for field, count in signed.items()}
    return {
        "entries": total,
        "invalid": invalid,
        "entries_with_bare_aliases": bare_aliases,
        "aliases": aliases,
        "aliases_with_language": aliases_with_language,
        "aliases_with_scope": aliases_with_scope,
        "signed_counts": signed,
        "signed_share": {k: round(v, 3) for k, v in share.items()},
        "fully_signed": all(count == total for count in signed.values()) if total else False,
    }


def regressions(result: Mapping[str, Any], baseline: Mapping[str, Any], *, tolerance: float = 0.0) -> list[str]:
    """Signed-share drops against a recorded baseline, as human-readable lines; empty means no regression.

    Only drops are regressions: a later release may sign more entries, and a codebook that gains an entry without a
    scope is not a regression in the fields it did sign. The share is the unit because counts follow the codebook's
    size, which changes for legitimate reasons.
    """
    drops: list[str] = []
    for field, previous in (baseline.get("signed_share") or {}).items():
        current = (result.get("signed_share") or {}).get(field, 0.0)
        if current < previous - tolerance:
            drops.append(f"{field}: {previous:.3f} -> {current:.3f}")
    return drops


def _read_document(path: Path) -> Any:
    """Load a codebook document from JSON or YAML."""
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    try:
        import yaml  # only YAML codebooks need it; handled below
    except ModuleNotFoundError as exc:  # pragma: no cover - CI installs PyYAML
        raise SystemExit(f"{path}: reading a YAML codebook needs PyYAML (pip install pyyaml)") from exc
    return yaml.safe_load(text)


def load(path: str | Path) -> list[dict[str, Any]]:
    """Entries from a codebook file in either shape: a v2 entry list, or a format-version-1 document.

    A document that declares ``format_version: 1`` is translated by :func:`entries_from_v1` rather than read as v2,
    so the audit runs against the codebooks the repository actually has instead of only against fixtures.
    """
    source = Path(path)
    data = _read_document(source)
    if isinstance(data, dict) and str(data.get("format_version", "")) == "1":
        return entries_from_v1(data)
    if isinstance(data, dict):
        for key in ("entries", "topics", "signifiers"):
            if key in data:
                return list(data[key])
        return [data]
    return list(data)
