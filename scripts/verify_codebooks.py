#!/usr/bin/env python3
"""Validate the shared codebooks against format version 1 (issue #222).

Checks mirrors `schemas/codebook.v1.schema.json` without a jsonschema dependency, so CI can run it with
just PyYAML installed. It validates structure and the rules that make ids usable across modules; it does
not judge the wording of a definition.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CODEBOOKS = ROOT / "codebooks"

ID = re.compile(r"^[a-z0-9][a-z0-9_]*$")
CODEBOOK_ID = re.compile(r"^[a-z0-9][a-z0-9_.-]*$")
WIKI = re.compile(r"^https://[a-z]{2,3}\.wikipedia\.org/wiki/[^ ]+$")
KINDS = {"concept", "sign", "formation", "topic", "actor_role"}
STATES = {"PROVISIONAL", "CANONICAL", "discovered"}
PROVENANCE = {"public-paper", "public-theory", "researcher", "model"}


def _check_entry(entry: object, where: str, seen: set[str]) -> list[str]:
    """Validate one codebook entry and return its problems."""
    problems: list[str] = []
    if not isinstance(entry, dict):
        return [f"{where}: must be a mapping"]

    kind = entry.get("kind")
    ident = entry.get("id")
    if kind not in KINDS:
        problems.append(f"{where}: unknown kind {kind!r}")
    if not isinstance(ident, str) or not ID.match(ident):
        problems.append(f"{where}: id must be lowercase snake_case")
    elif ident in seen:
        problems.append(f"{where}: duplicate id {ident!r}")
    else:
        seen.add(ident)

    problems.extend(_check_english(entry.get("english"), where))
    problems.extend(_check_finnish(entry.get("finnish"), kind, where))
    if kind == "concept":
        problems.extend(_check_sources(entry.get("sources"), where))

    provenance = entry.get("provenance")
    if provenance is not None and provenance not in PROVENANCE:
        problems.append(f"{where}: unknown provenance {provenance!r}")
    state = entry.get("state")
    if state is not None and state not in STATES:
        problems.append(f"{where}: unknown state {state!r}")
    if provenance == "model" and state != "discovered":
        problems.append(
            f"{where}: model-originated entries must stay state: discovered"
        )
    return problems


def _check_english(english: object, where: str) -> list[str]:
    if (
        not isinstance(english, dict)
        or not str(english.get("definition") or "").strip()
    ):
        return [f"{where}: english.definition is required"]
    problems: list[str] = []
    if not english.get("label") and not english.get("signified"):
        problems.append(f"{where}: english needs label or signified")
    wiki = english.get("wikipedia")
    if wiki is not None and not WIKI.match(str(wiki)):
        problems.append(f"{where}: english.wikipedia must be a Wikipedia URL")
    return problems


def _check_finnish(finnish: object, kind: object, where: str) -> list[str]:
    problems: list[str] = []
    if kind == "sign":
        if not isinstance(finnish, dict):
            problems.append(f"{where}: sign entries require a finnish block")
        elif not str(finnish.get("definition") or "").strip():
            problems.append(f"{where}: finnish.definition is required for signs")
        elif not (finnish.get("signified") or finnish.get("label")):
            problems.append(f"{where}: finnish needs signified or label")
    if isinstance(finnish, dict):
        wiki = finnish.get("wikipedia")
        if wiki is not None and not WIKI.match(str(wiki)):
            problems.append(f"{where}: finnish.wikipedia must be a Wikipedia URL")
    return problems


def _check_sources(sources: object, where: str) -> list[str]:
    if not isinstance(sources, list) or not sources:
        return [f"{where}: concept entries require at least one source with a locator"]
    problems: list[str] = []
    for index_source, source in enumerate(sources):
        if (
            not isinstance(source, dict)
            or not str(source.get("citation") or "").strip()
        ):
            problems.append(f"{where}: sources[{index_source}] needs a citation")
    return problems


def _check_scope(data: dict, path: Path) -> list[str]:
    scope = data.get("scope") or {}
    arenas = scope.get("arenas")
    if arenas is None:
        return []
    if not isinstance(arenas, list) or not arenas:
        return [f"{path}: scope.arenas must be a non-empty list"]
    bad = [
        arena
        for arena in arenas
        if arena not in {"elites", "parliamentary", "grassroots"}
    ]
    if bad:
        return [f"{path}: unknown arena(s) {bad}"]
    return []


def _check_required_keys(data: dict, path: Path) -> list[str]:
    problems: list[str] = []
    for key in (
        "codebook_id",
        "format_version",
        "version",
        "title",
        "project",
        "entries",
    ):
        if key not in data:
            problems.append(f"{path}: missing required key {key!r}")
    return problems


def _check_identity(data: dict, path: Path) -> list[str]:
    problems: list[str] = []
    if data.get("format_version") != "1":
        problems.append(f"{path}: format_version must be '1'")
    if not CODEBOOK_ID.match(str(data["codebook_id"])):
        problems.append(f"{path}: codebook_id must match {CODEBOOK_ID.pattern}")
    return problems


def check_codebook(path: Path) -> list[str]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return [f"{path}: top level must be a mapping"]

    problems = _check_required_keys(data, path)
    if problems:
        return problems

    problems.extend(_check_identity(data, path))
    problems.extend(_check_scope(data, path))
    entries = data.get("entries")
    if not isinstance(entries, list):
        return problems + [f"{path}: entries must be a list"]

    seen: set[str] = set()
    for index, entry in enumerate(entries):
        problems.extend(_check_entry(entry, f"{path}: entries[{index}]", seen))
    return problems


def main() -> int:
    files = sorted(CODEBOOKS.rglob("*.yaml")) + sorted(CODEBOOKS.rglob("*.yml"))
    if not files:
        print(f"no codebooks found under {CODEBOOKS}", file=sys.stderr)
        return 1
    problems: list[str] = []
    for path in files:
        problems.extend(check_codebook(path))
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"codebooks OK: {len(files)} file(s) valid at format version 1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
