#!/usr/bin/env python3
"""Independent, read-only AI26 production checkout alarm. See issue #152."""

import argparse
import os
import subprocess
from pathlib import Path


def git(path, *args):
    return subprocess.run(
        ["git", "-C", str(path), *args], capture_output=True,
        text=True, timeout=15, check=False,
        env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"},
    )


def checkout_problem(path):
    """Report only fixed reason codes; never print private paths or Git output."""
    try:
        # git -C can find a parent repository; require this exact checkout root.
        root = git(path, "rev-parse", "--show-toplevel")
        if root.returncode or Path(root.stdout.strip()).resolve() != path.resolve():
            return "checkout_unavailable"
        branch = git(path, "symbolic-ref", "--quiet", "--short", "HEAD")
        if branch.returncode or branch.stdout.strip() != "main":
            return "not_main"
        upstream = git(path, "rev-parse", "--verify", "refs/remotes/origin/main")
        if upstream.returncode:
            return "origin_main_unavailable"
        # Behind main is intentionally permitted; divergent/ahead is not.
        ancestor = git(path, "merge-base", "--is-ancestor", "HEAD", "refs/remotes/origin/main")
        if ancestor.returncode:
            return "not_ancestor_of_origin_main"
        dirty = git(path, "status", "--porcelain", "--untracked-files=no")
        if dirty.returncode or dirty.stdout.strip():
            return "dirty_or_unverified"
    except (OSError, subprocess.TimeoutExpired):
        return "checkout_unavailable"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collection", type=Path, required=True)
    parser.add_argument("--analysis", type=Path, required=True)
    args = parser.parse_args()
    failed = False
    for stage in ("collection", "analysis"):
        problem = checkout_problem(getattr(args, stage))
        if problem:
            # Cron MAILTO can relay this directly (requires configured mail transport).
            print(f"AI26 ALERT: {stage}: {problem}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
