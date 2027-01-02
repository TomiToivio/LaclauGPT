#!/usr/bin/env python3
"""Offline guard for the canonical language policy (#412).

Owner decision 2027-01-02: the project stays Python-first with a three-tier
language hierarchy (primary / secondary / tertiary + experimental-only).
Canonical text: docs/LANGUAGE_POLICY.md.

This guard keeps the document, AGENTS.md and README.md from drifting apart:
the hierarchy must name every tier and every allowed language, and both agent
instructions and the README must point at the canonical document.

Run: python3 scripts/verify_language_policy.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "docs" / "LANGUAGE_POLICY.md"
AGENTS = ROOT / "AGENTS.md"
README = ROOT / "README.md"

#: Tokens the canonical document must keep (tier names and every allowed language).
REQUIRED_POLICY_TOKENS = [
    "Primary", "Python",
    "Secondary", "JavaScript", "R",
    "Tertiary", "Rust", "Julia", "Hy", "SWI-Prolog", "Datalog", "ProbLog", "SPARQL", "Lean 4",
    "Experimental only", "MeTTa",
]


def main() -> int:
    errors: list[str] = []

    for path in (POLICY, AGENTS, README):
        if not path.is_file():
            errors.append(f"missing {path.relative_to(ROOT)}")

    if POLICY.is_file():
        text = POLICY.read_text(encoding="utf-8")
        for token in REQUIRED_POLICY_TOKENS:
            if token not in text:
                errors.append(f"docs/LANGUAGE_POLICY.md is missing the required token: {token}")
        if "Python-first" not in text and "Python**" not in text:
            errors.append("docs/LANGUAGE_POLICY.md does not state the Python-first rule")

    for pointer in (AGENTS, README):
        if pointer.is_file() and "LANGUAGE_POLICY.md" not in pointer.read_text(encoding="utf-8"):
            errors.append(f"{pointer.relative_to(ROOT)} does not link to docs/LANGUAGE_POLICY.md")

    if errors:
        for err in errors:
            print("FAIL:", err)
        return 1
    print("OK: language policy present (three tiers, all languages), AGENTS.md and README.md point at it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
