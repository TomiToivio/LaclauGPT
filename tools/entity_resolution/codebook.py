"""Codebook entries: validation, migration from bare-alias v1, and the audit that turns a complaint into a number.

A v1 codebook stores ``aliases: ["Finns Party", "Perussuomalaiset"]``. That shape cannot hold a language, a scope
or a validity window, so a reviewer's decision has nowhere to live and the same string is re-litigated every run.
v2 makes each alias an object and each entry carry its own provenance and review state (#313, Part B.1).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, Mapping

REQUIRED_FIELDS = ("id", "kind", "label", "definition", "status", "version")
KINDS = {"person", "organisation", "party", "place", "country", "role", "topic", "signifier", "emotion"}
STATUSES = {"proposed", "reviewed", "superseded"}
PROVENANCE_CLASSES = {"public", "restricted", "synthetic"}
SIGNED_FIELDS = ("definition", "scope", "authority_ids", "valid_from", "reviewed_by")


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


def migrate_v1(entries: Iterable[Mapping[str, Any]], *, version: str = "2.0.0") -> list[dict[str, Any]]:
    """Turn bare-alias entries into v2 alias objects without inventing any metadata.

    Everything the old shape could not express is left empty *and marked as unknown*, rather than filled with a
    plausible default: an empty scope means "unchecked", not "global".
    """
    migrated: list[dict[str, Any]] = []
    for raw in entries:
        aliases = []
        for alias in raw.get("aliases", []) or []:
            if isinstance(alias, str):
                aliases.append({
                    "label": alias.strip(),
                    "language": "",
                    "scope": "",
                    "valid_from": "",
                    "valid_to": "",
                    "reviewed_by": "",
                })
            else:
                aliases.append(dict(alias))
        entry = {
            "id": raw.get("id") or raw.get("label", ""),
            "kind": raw.get("kind", "topic"),
            "label": raw.get("label", ""),
            "definition": raw.get("definition", ""),
            "inclusion": raw.get("inclusion", ""),
            "exclusion": raw.get("exclusion", ""),
            "scope": raw.get("scope", ""),
            "provenance_class": raw.get("provenance_class", "public"),
            "sources": list(raw.get("sources", []) or []),
            "aliases": aliases,
            "authority_ids": list(raw.get("authority_ids", []) or []),
            "synthetic_examples": list(raw.get("synthetic_examples", []) or []),
            "ambiguity_flags": list(raw.get("ambiguity_flags", []) or []),
            "version": version,
            "status": raw.get("status", "proposed"),
            "reviewed_by": raw.get("reviewed_by", ""),
            "reviewed_on": raw.get("reviewed_on", ""),
            "migrated_from": "v1",
        }
        migrated.append(entry)
    return migrated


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
    for entry in rows:
        if validate_entry(entry):
            invalid += 1
        for field in SIGNED_FIELDS:
            value = entry.get(field)
            if value not in (None, "", [], {}):
                signed[field] += 1
        if any(isinstance(a, str) for a in entry.get("aliases", []) or []):
            bare_aliases += 1
    share = {field: (count / total if total else 0.0) for field, count in signed.items()}
    return {
        "entries": total,
        "invalid": invalid,
        "entries_with_bare_aliases": bare_aliases,
        "signed_counts": signed,
        "signed_share": {k: round(v, 3) for k, v in share.items()},
        "fully_signed": all(count == total for count in signed.values()) if total else False,
    }


def load(path: str | Path) -> list[dict[str, Any]]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        for key in ("entries", "topics", "signifiers"):
            if key in data:
                return list(data[key])
        return [data]
    return list(data)
