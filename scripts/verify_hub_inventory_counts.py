"""Check that the hub inventory counts match the tracked tree (issue #421)."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "docs" / "CODE_AND_MARKDOWN_INVENTORY.md"


def main() -> int:
    text = INVENTORY.read_text(encoding="utf-8")
    tracked = subprocess.check_output(
        ["git", "ls-files"], cwd=ROOT, text=True
    ).splitlines()
    total = len(tracked)
    python = sum(name.endswith(".py") for name in tracked)
    markdown = sum(name.endswith(".md") for name in tracked)
    docs = [name for name in tracked if name.startswith("docs/")]
    docs_markdown = sum(name.endswith(".md") for name in docs)

    totals = re.search(
        r"Totals: \*\*(\d+) files — (\d+) Python, (\d+) Markdown\*\*", text
    )
    if totals is None:
        raise SystemExit("inventory: Totals line not found")
    actual = (total, python, markdown)
    claimed = tuple(int(value) for value in totals.groups())
    if claimed != actual:
        raise SystemExit(
            f"inventory totals say {claimed}, tree has files/python/markdown={actual}"
        )
    row = re.search(r"\| `docs/` \| (\d+) \| (\d+) \|", text)
    if row is None:
        raise SystemExit("inventory: docs/ row not found")
    claimed_docs = (int(row.group(1)), int(row.group(2)))
    actual_docs = (len(docs), docs_markdown)
    if claimed_docs != actual_docs:
        raise SystemExit(
            f"inventory docs/ row says {claimed_docs}, tree has {actual_docs}"
        )
    print(
        "hub inventory counts match the tree: "
        f"{total} files, {python} Python, {markdown} Markdown; docs/ {len(docs)}/{docs_markdown}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
