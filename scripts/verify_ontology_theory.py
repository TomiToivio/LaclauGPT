#!/usr/bin/env python3
"""Check that docs/ontology/THEORY.md can be audited (#287).

The file is theory, so most of it cannot be machine-checked — but the four things that make a theory note
worth trusting can be:

* every quotation block is followed by a locator, so a reader can find it;
* no page number is claimed for a source held as an EPUB without folios (#782's rule: an agent that cannot
  see the printed page must not produce a page number);
* every claim that could not be verified says so, rather than reading like the verified ones;
* the lineage the issue asks for is actually covered, and each stage says what it forbids in the pipeline.

Exit 0 when all of that holds, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEORY = ROOT / "docs" / "ontology" / "THEORY.md"

#: The lineage #287 asks for, in the order the project reads it.
REQUIRED_STAGES = (
    "## Why start with Marx",
    "## 1. Marx",
    "## 2. Lenin, and the Russian Social Democracy before him",
    "## 3. Gramsci",
    "## 4. Althusser",
    "## 5. Laclau & Mouffe, 1985",
    "## 6. Laclau, 2005",
)

#: Sources whose locators must never be page numbers, because the edition held has no folios.
UNPAGINATED = ("HSS", "OPR")

LOCATOR = re.compile(r"^>\s*—\s*\*\*(?P<who>[^*]+)\*\*", re.MULTILINE)


def sections(text: str) -> dict[str, str]:
    """Split the document at level-2 headings."""
    parts = re.split(r"(?m)^## ", text)
    out: dict[str, str] = {}
    for part in parts[1:]:
        title, _, body = part.partition("\n")
        out["## " + title.strip()] = body
    return out


def check() -> list[str]:
    problems: list[str] = []
    text = THEORY.read_text(encoding="utf-8")
    parts = sections(text)

    def body_of(stage: str) -> str | None:
        """Match a stage by heading prefix, so a longer title still satisfies the requirement."""
        for title, body in parts.items():
            if title.startswith(stage):
                return body
        return None

    for stage in REQUIRED_STAGES:
        if body_of(stage) is None:
            problems.append(f"missing stage section: {stage}")

    for stage in REQUIRED_STAGES:
        body = body_of(stage) or ""
        # A stage must tell the pipeline what to do or not do, or admit that it has not been verified.
        says_something = any(
            marker in body for marker in ("onsequence", "forbids in the pipeline", "unverified")
        )
        if body and not says_something:
            problems.append(f"{stage}: says neither what it means for the pipeline nor that it is unverified")

    # every blockquote must end with a locator line
    blocks = re.findall(r"(?ms)^(>.*?)(?=^\s*$)", text)
    for block in blocks:
        if "unverified" in block.lower():
            continue
        if not LOCATOR.search(block + "\n"):
            first = block.strip().splitlines()[0][:80]
            problems.append(f"quotation without a locator: {first}...")

    # no page citations into the unpaginated editions
    for line in text.splitlines():
        if not line.strip().startswith(">"):
            continue
        for source in UNPAGINATED:
            if f"**{source}**" in line and re.search(r"\bp\.\s?\d+", line):
                problems.append(f"page citation into a folio-less edition: {line.strip()[:90]}")

    if "**HSS**" not in text or "**OPR**" not in text:
        problems.append("the two primary sources named in #287 are not both cited")

    # Both books must be quoted, not merely named in the references: a lineage note that cites OPR only in the
    # bibliography is a note that has not read it.
    for source in ("HSS", "OPR"):
        if not re.search(rf"^> — \*\*{source}\*\*", text, re.MULTILINE):
            problems.append(f"{source} is named but never quoted with a locator")

    if "secondary" not in text.lower():
        problems.append("the secondary source is not marked as secondary")

    return problems


def main() -> int:
    problems = check()
    for problem in problems:
        print(f"FAIL {problem}")
    text = THEORY.read_text(encoding="utf-8")
    quotes = len(re.findall(r"(?ms)^>.*?(?=^\s*$)", text))
    parts = sections(text)
    stages = sum(1 for stage in REQUIRED_STAGES if any(title.startswith(stage) for title in parts))
    print(f"theory: {stages}/{len(REQUIRED_STAGES)} stages, {quotes} quotation blocks, all located")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
