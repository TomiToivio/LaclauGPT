#!/usr/bin/env python3
"""Codebook audit as a gate (#313 Part B.5).

Counts, per codebook, how many entries carry a definition, a scope, an authority id, a validity bound and a
reviewer, and fails when the share of signed entries drops against a recorded baseline. "The codebooks need
improving" is not actionable; "signed share fell from 0.42 to 0.31" is.

Usage:
    python tools/codebook_audit.py --codebook path/to/codebook.json
    python tools/codebook_audit.py --codebook x.json --baseline baseline.json   # gate mode
    python tools/codebook_audit.py --codebook x.json --write-baseline baseline.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.entity_resolution.codebook import audit, load  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--codebook", required=True, help="JSON file holding the entries")
    parser.add_argument("--baseline", help="previous audit result; the gate fails if signed share drops")
    parser.add_argument("--write-baseline", help="write the current result here as the new baseline")
    parser.add_argument("--tolerance", type=float, default=0.0, help="allowed drop in signed share (default 0)")
    args = parser.parse_args(argv)

    entries = load(args.codebook)
    result = audit(entries)
    result["codebook"] = str(args.codebook)
    print(json.dumps(result, indent=2))

    if args.write_baseline:
        Path(args.write_baseline).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"\nbaseline written: {args.write_baseline}", file=sys.stderr)
        return 0

    if not args.baseline:
        return 1 if result["invalid"] else 0

    baseline = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
    regressions = []
    for field, previous in baseline.get("signed_share", {}).items():
        current = result["signed_share"].get(field, 0.0)
        if current < previous - args.tolerance:
            regressions.append(f"{field}: {previous:.3f} -> {current:.3f}")
    if regressions:
        print("\nFAIL signed share dropped:", file=sys.stderr)
        for line in regressions:
            print("  " + line, file=sys.stderr)
        return 1
    if result["invalid"]:
        print(f"\nFAIL {result['invalid']} invalid entries", file=sys.stderr)
        return 1
    print("\nOK no signed-share regression, no invalid entries", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
