#!/usr/bin/env python3
"""Keep the shared project description identical across repository READMEs (#244).

The canonical text lives once, between the markers in ``docs/PROJECT_DESCRIPTION.md``. Every README carries
a copy between the same markers, because a reader arriving at a module repository should be told the same
thing about the project as a reader arriving at the hub. Copies drift; this script is how a drift becomes a
failing check instead of a slow divergence.

Usage::

    python scripts/sync_shared_description.py --check README.md
    python scripts/sync_shared_description.py --write README.md

In a sibling repository clone, point the same command at the hub script:

    python ../LaclauGPT/scripts/sync_shared_description.py --check README.md
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

START = "<!-- shared-description:start -->"
END = "<!-- shared-description:end -->"
CANONICAL = Path(__file__).resolve().parents[1] / "docs" / "PROJECT_DESCRIPTION.md"


def read_canonical(canonical: Path = CANONICAL) -> str:
    """Return the marked block, markers included."""
    text = canonical.read_text(encoding="utf-8")
    block = extract_block(text)
    if block is None:
        raise SystemExit(f"{canonical}: no {START} … {END} block found")
    return block


def extract_block(text: str) -> str | None:
    start = text.find(START)
    end = text.find(END)
    if start == -1 or end == -1 or end < start:
        return None
    return text[start : end + len(END)]


def check(target: Path, canonical: Path = CANONICAL) -> tuple[bool, str]:
    if not target.is_file():
        return False, f"{target}: file not found"
    want = read_canonical(canonical)
    got = extract_block(target.read_text(encoding="utf-8"))
    if got is None:
        return False, f"{target}: no {START} … {END} block found"
    if got != want:
        return False, f"{target}: shared description differs from {canonical}"
    return True, f"{target}: shared description is identical to the canonical block"


def write(target: Path, canonical: Path = CANONICAL) -> str:
    text = target.read_text(encoding="utf-8")
    block = read_canonical(canonical)
    existing = extract_block(text)
    if existing is None:
        raise SystemExit(f"{target}: no {START} … {END} block to replace")
    target.write_text(text.replace(existing, block, 1), encoding="utf-8")
    return f"{target}: shared description replaced from {canonical}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check or update the shared project description block.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="fail when a README has drifted")
    mode.add_argument("--write", action="store_true", help="replace the block in a README")
    parser.add_argument("files", nargs="+", type=Path, help="README files to check or update")
    parser.add_argument(
        "--canonical",
        type=Path,
        default=CANONICAL,
        help="override the canonical document (default: docs/PROJECT_DESCRIPTION.md)",
    )
    args = parser.parse_args(argv)

    failures = 0
    for path in args.files:
        if args.write:
            print(write(path, args.canonical))
            continue
        ok, message = check(path, args.canonical)
        print(message)
        failures += 0 if ok else 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
