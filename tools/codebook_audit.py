#!/usr/bin/env python3
"""Codebook audit as a gate (#313 Part B.5).

Counts, per codebook, how many entries carry a definition, a scope, an authority id, a validity bound and a
reviewer, and fails when the share of signed entries drops against a recorded baseline. "The codebooks need
improving" is not actionable; "signed share fell from 0.42 to 0.31" is.

The repository's codebooks are format version 1 (bilingual YAML, signifiers rather than alias objects), so this
reads them through the v1 adapter instead of waiting for them to be rewritten: the gate has to run against the
codebooks that exist to be a gate at all.

Usage:
    python tools/codebook_audit.py --codebook codebooks/ai26/ai26.v6.yaml
    python tools/codebook_audit.py --codebook x.json --baseline baseline.json      # gate, one codebook
    python tools/codebook_audit.py --codebook x.json --write-baseline baseline.json
    python tools/codebook_audit.py --codebooks-dir codebooks --baseline-dir codebooks/audit   # gate, all
    python tools/codebook_audit.py --codebooks-dir codebooks --baseline-dir codebooks/audit --update-baselines
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.entity_resolution.codebook import audit, load, regressions  # noqa: E402

CODEBOOK_SUFFIXES = {".yaml", ".yml", ".json"}
SIGNED_FIELDS = ("definition", "scope", "authority_ids", "valid_from", "reviewed_by")


def _codebook_files(root: Path, baseline_dir: Path | None) -> list[Path]:
    files = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in CODEBOOK_SUFFIXES:
            continue
        if path.name.endswith(".audit.json"):
            continue
        if baseline_dir is not None and baseline_dir.resolve() in path.resolve().parents:
            continue
        files.append(path)
    return files


def _baseline_path(codebook: Path, baseline_dir: Path) -> Path:
    return baseline_dir / f"{codebook.stem}.audit.json"


def _audit_file(codebook: Path) -> dict:
    result = audit(load(codebook))
    result["codebook"] = str(codebook)
    return result


def _line(codebook: Path, result: dict) -> str:
    share = result["signed_share"]
    fields = " ".join(f"{name}={share.get(name, 0.0):.2f}" for name in SIGNED_FIELDS)
    return (
        f"{codebook}  entries={result['entries']}  invalid={result['invalid']}  {fields}  "
        f"aliases={result['aliases']} lang={result['aliases_with_language']} "
        f"scope={result['aliases_with_scope']} bare={result['entries_with_bare_aliases']}"
    )


def _dir_mode(files: list[Path], baseline_dir: Path, *, update: bool, tolerance: float) -> int:
    failures: list[str] = []
    baseline_dir.mkdir(parents=True, exist_ok=True)
    for codebook in files:
        result = _audit_file(codebook)
        print(_line(codebook, result))
        baseline_path = _baseline_path(codebook, baseline_dir)
        if update:
            baseline_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
            continue
        if not baseline_path.is_file():
            failures.append(f"{codebook}: no baseline at {baseline_path} (record one with --update-baselines)")
            continue
        baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
        for drop in regressions(result, baseline, tolerance=tolerance):
            failures.append(f"{codebook}: signed share dropped {drop}")
        if result["invalid"]:
            failures.append(f"{codebook}: {result['invalid']} invalid entries")
    if update:
        print(f"\nbaselines written under {baseline_dir}", file=sys.stderr)
        return 0
    if failures:
        print("\nFAIL", file=sys.stderr)
        for line in failures:
            print("  " + line, file=sys.stderr)
        return 1
    print(f"\nOK {len(files)} codebooks: no signed-share regression, no invalid entries", file=sys.stderr)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--codebook", help="one codebook file (JSON or v1/v2 YAML)")
    parser.add_argument("--codebooks-dir", help="directory to walk for codebooks; audits each against its baseline")
    parser.add_argument("--baseline", help="previous audit result; the gate fails if signed share drops")
    parser.add_argument("--baseline-dir", help="one <codebook-stem>.audit.json per codebook in --codebooks-dir")
    parser.add_argument("--write-baseline", help="write this codebook's current audit result here and stop")
    parser.add_argument("--update-baselines", action="store_true",
                        help="rewrite every baseline under --baseline-dir from the current codebooks")
    parser.add_argument("--tolerance", type=float, default=0.0, help="allowed drop in signed share (default 0)")
    args = parser.parse_args(argv)

    if args.codebooks_dir:
        root = Path(args.codebooks_dir)
        if not root.is_dir():
            parser.error(f"--codebooks-dir {root} is not a directory")
        if args.update_baselines and not args.baseline_dir:
            parser.error("--update-baselines needs --baseline-dir")
        baseline_dir = Path(args.baseline_dir) if args.baseline_dir else None
        files = _codebook_files(root, baseline_dir)
        if not files:
            parser.error(f"no codebook files under {root}")
        return _dir_mode(files, baseline_dir or root / "audit", update=args.update_baselines,
                         tolerance=args.tolerance)

    if not args.codebook:
        parser.error("give --codebook or --codebooks-dir")

    codebook = Path(args.codebook)
    result = _audit_file(codebook)
    print(json.dumps(result, indent=2))

    if args.write_baseline:
        Path(args.write_baseline).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"\nbaseline written: {args.write_baseline}", file=sys.stderr)
        return 0

    if not args.baseline:
        return 1 if result["invalid"] else 0

    baseline = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
    drops = regressions(result, baseline, tolerance=args.tolerance)
    if drops:
        print("\nFAIL signed share dropped:", file=sys.stderr)
        for line in drops:
            print("  " + line, file=sys.stderr)
        return 1
    if result["invalid"]:
        print(f"\nFAIL {result['invalid']} invalid entries", file=sys.stderr)
        return 1
    print("\nOK no signed-share regression, no invalid entries", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
