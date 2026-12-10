#!/usr/bin/env python3
"""Verify every quotation in the ontology documents against the extracted book texts (#287).

This cannot run in CI: the two books are private and live outside the repository. It is the tool a human runs
on the machine that holds them, and it exists because a theory document's only real failure mode is a quotation
that reads well and says something the author did not write.

Usage:

    python scripts/verify_ontology_quotes.py --hss /tmp/hss.txt --opr /tmp/opr.txt \
        [--doc docs/ontology/THEORY.md docs/ontology/GLOSSARY.md]

A quotation is a line beginning with ``> "`` inside a block that ends with a locator naming a source key. The
quoted text is normalised (curly quotes, dashes, whitespace) and must appear in that source's text. Exit 1 if
any quotation is not found, so the result is a gate for the person editing, not a suggestion.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LOCATOR = re.compile(r"^>\s*—\s*\*\*(?P<keys>[^*]+)\*\*", re.MULTILINE)
INLINE_LOCATOR = re.compile(r"—\s*\*\*(?P<keys>[^*]+)\*\*")


def normalise(text: str) -> str:
    """Collapse the differences that are typography rather than wording."""
    for source, target in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2013", "-"), ("\u2014", "-")):
        text = text.replace(source, target)
    text = text.replace("\u00a0", " ")
    text = re.sub(r"\s+", " ", text)
    # Footnote markers leave a space before the punctuation ("democratic demand ."), which is typography, not
    # wording; the needle written by hand never has it.
    text = re.sub(r"\s+([.,;:!?])", r"\1", text)
    return text.strip()


def quotations(document: str) -> list[tuple[str, str]]:
    """Yield (quoted text, source key) for every quotation that carries a locator.

    Two shapes occur in these documents: a blockquote ending in a locator line, and an inline definition of the
    form ``Definition. "quoted text" — **HSS**, Ch. 3``. Both are checked; a quotation is a quotation wherever
    the editor put it.
    """
    pairs: list[tuple[str, str]] = []
    blocks = re.split(r"\n\s*\n", document)
    for block in blocks:
        inline = INLINE_LOCATOR.search(block)
        if inline and not block.lstrip().startswith(">"):
            key = next((k for k in (k.strip().upper() for k in inline.group("keys").split(",")) if k in {"HSS", "OPR"}), "")
            if key:
                head = block[: inline.start()]
                pairs.extend((quoted, key) for quoted in re.findall(r'"([^"]{15,})"', head))
            continue
        if not block.lstrip().startswith(">"):
            continue
        match = LOCATOR.search(block)
        if not match:
            continue
        keys = [key.strip().upper() for key in match.group("keys").split(",")]
        key = next((k for k in keys if k in {"HSS", "OPR"}), "")
        if not key:
            continue  # a secondary source: not verifiable here, and marked as such
        # The locator line itself quotes a section title, which is not a quotation of the book.
        body = "\n".join(
            line.lstrip("> ").rstrip()
            for line in block.splitlines()
            if line.lstrip().startswith(">") and not LOCATOR.match(line)
        )
        for quoted in re.findall(r'"([^"]{15,})"', body):
            pairs.append((quoted, key))
    return pairs


def elided(quoted: str) -> bool:
    """A quotation with an ellipsis joins two spans; each half must be quoted separately."""
    return "…" in quoted or "..." in quoted


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hss", type=Path, required=True, help="extracted text of HSS")
    parser.add_argument("--opr", type=Path, required=True, help="extracted text of OPR")
    parser.add_argument("--doc", type=Path, nargs="+", required=True)
    args = parser.parse_args()

    corpora = {
        "HSS": normalise(args.hss.read_text(encoding="utf-8", errors="replace")),
        "OPR": normalise(args.opr.read_text(encoding="utf-8", errors="replace")),
    }
    missing = 0
    total = 0
    for path in args.doc:
        document = path.read_text(encoding="utf-8")
        for quoted, key in quotations(document):
            total += 1
            needle = normalise(quoted)
            if elided(quoted):
                print(f"ELIDED {key}: {path.name}: split this quotation: {quoted[:100]}")
                missing += 1
                continue
            if needle not in corpora[key]:
                missing += 1
                print(f"NOT FOUND in {key}: {path.name}: {quoted[:100]}")
    print(f"{total - missing}/{total} quotations verified verbatim across {len(args.doc)} document(s)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
