#!/usr/bin/env python3
"""Offline guard: the shared artifact-location contract (#337).

Enforces docs/ARTIFACT_LOCATIONS.md — one canonical location per artifact
family, nothing data-like or private tracked in Git.

Exit codes:
  0  every rule holds
  1  a rule is violated (details on stdout)
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FAILURES: list[str] = []


def fail(msg: str) -> None:
    FAILURES.append(msg)


def tracked_files() -> list[Path]:
    out = subprocess.check_output(
        ["git", "ls-files"], cwd=ROOT, text=True
    ).splitlines()
    return [ROOT / p for p in out if p]


CONTRACT = "docs/ARTIFACT_LOCATIONS.md"

#: Tokens that are references to something other than a path in this repository.
#: Each needs a reason, because a silent allowlist is how a real break hides.
CONTRACT_REFERENCE_EXEMPTIONS = {
    "TomiToivio/": "another repository, cited by name",
    "LaclauGPT-Private/": "the private repository, which is not this tree",
    "archive/SOURCES.md": "a path inside the private repository",
    "data": "gitignored by design: the contract says it must not be tracked",
    "config": "module-local, gitignored by design",
    "config/secrets": "forbidden by design",
    "sources/pdfs": "gitignored by design",
    "docs/fixtures": "retired by rule 1, so it must not exist",
}


def broken_contract_references() -> list[str]:
    """Backticked repo paths in the contract that do not exist."""
    import re

    text = (ROOT / CONTRACT).read_text(encoding="utf-8")
    broken = []
    for token in sorted(set(re.findall(r"`([^`\n]+)`", text))):
        if "/" not in token:
            continue
        # Patterns and placeholders are not paths.
        if any(ch in token for ch in "*<>{}#|…") or token.startswith(("http", "git@")):
            continue
        # Date and version placeholders are patterns, not paths.
        if "YYYY" in token or token.endswith(".v<N>.yaml"):
            continue
        # A trailing command is not part of the path (`tools/… check`).
        token = token.split()[0]
        if any(token.startswith(prefix) or token == prefix for prefix in CONTRACT_REFERENCE_EXEMPTIONS):
            continue
        if not (ROOT / token.rstrip("/")).exists():
            broken.append(token)
    return broken


DATA_LIKE_SUFFIXES = (
    ".jsonl", ".ndjson", ".parquet", ".sqlite", ".sqlite3", ".db", ".bson",
    ".rdb", ".aof", ".dump", ".har", ".warc", ".warc.gz", ".mp4", ".mov",
    ".avi", ".mkv", ".wav", ".mp3", ".m4a", ".zip", ".tar", ".tar.gz", ".tgz",
    ".7z", ".rar", ".tiktok",
)

CSV_ALLOWED_ROOTS = (("fixtures",), ("docs", "ontology", "inspection"))

SECRET_PATTERNS = (
    ".env", "credentials.json", "client_secret", "service-account",
    "service_account", "application_default_credentials", "token.json",
    "oauth", "cookies.txt", "cookies.json", "cookies.sqlite", ".pem", ".key",
    ".p12", ".pfx", "*.session", "secrets/",
)

ROOT_OK = {
    ".github", ".gitignore", ".gitattributes", "AGENTS.md", "CITATION.cff",
    "CLAUDE.md", "CODE_OF_CONDUCT.md", "CODEX.md", "CONTRIBUTING.md",
    "HERMES.md", "LICENSE", "MANUSCRIPTS.md", "PROPOSED_CONCEPTS.md",
    "README.md", "THEORY.md", "assets", "codebooks", "deploy", "docs",
    "fixtures", "research", "schemas", "scripts", "skills", "sources",
    "tools", "LaclauGPT_Ideological_Contestation_Over_AI.md",
    "LaclauGPT_AC_DT_Discourse_Machine.md",
    "LaclauGPT_AC_DT_Assemblages_and_Graphs.md",
    "LaclauGPT_Ideological_Contestation_Over_AI_Preliminary_Results.md",
}


def _data_like_tracked(files: list[Path]) -> list[str]:
    """Tracked data-like formats; none may be committed."""
    return [
        str(p.relative_to(ROOT))
        for p in files
        if any(str(p.relative_to(ROOT)).endswith(s) for s in DATA_LIKE_SUFFIXES)
    ]


def _csv_outside_allowed(files: list[Path]) -> list[str]:
    """CSV files are allowed only in the two canonical inspection roots."""
    denied = []
    for p in files:
        rel = p.relative_to(ROOT)
        if str(rel).endswith(".csv") and not any(
            rel.parts[: len(root)] == root for root in CSV_ALLOWED_ROOTS
        ):
            denied.append(str(rel))
    return denied


def _secret_like_tracked(files: list[Path]) -> list[str]:
    """Tracked paths whose name looks like a secret or credential file."""
    hits = []
    for p in files:
        rel = str(p.relative_to(ROOT))
        rel_l = rel.lower()
        if any(pat.lower() in rel_l or rel_l.endswith(pat.lower()) for pat in SECRET_PATTERNS):
            hits.append(rel)
    return hits


def _non_example_deploy_files(files: list[Path]) -> list[str]:
    """Anything under deploy/ other than *.example.* profiles or its README."""
    bad = []
    for p in files:
        rel = p.relative_to(ROOT)
        name = str(rel).rsplit("/", 1)[-1]
        if rel.parts[:1] == ("deploy",) and not (".example" in name or name == "README.md"):
            bad.append(str(rel))
    return bad


def _stray_root_entries(files: list[Path]) -> list[str]:
    """Root entries outside the canonical root file/directory set."""
    entries = sorted({p.relative_to(ROOT).parts[0] for p in files})
    return sorted(set(entries) - ROOT_OK)


def _missing_required_dirs() -> list[str]:
    """Required canonical directories that are absent."""
    required = [
        "codebooks/ai26", "codebooks/audit", "deploy/ai26-distributed",
        "docs/ontology", "docs/glossary-sources", "docs/proposals",
        "docs/reports", "docs/topics", "docs/validation", "fixtures/acdt",
        "fixtures/cross_module", "fixtures/interoperability",
        "fixtures/knowledge_graph", "research/drafts", "schemas",
        "skills/laclaugpt", "skills/cross-module-contracts", "tools/entity_resolution",
    ]
    return [d for d in required if not (ROOT / d).is_dir()]


def main() -> int:
    files = tracked_files()

    retired_fixtures = [
        p for p in files if p.relative_to(ROOT).parts[:2] == ("docs", "fixtures")
    ]
    if retired_fixtures:
        fail(
            "docs/fixtures/ is retired (one fixture root): "
            + ", ".join(str(p.relative_to(ROOT)) for p in retired_fixtures)
        )

    data_like = _data_like_tracked(files)
    if data_like:
        fail("data-like formats are never tracked: " + ", ".join(data_like))

    csv_denied = _csv_outside_allowed(files)
    if csv_denied:
        fail("CSV outside fixtures/ and docs/ontology/inspection/: " + ", ".join(csv_denied))

    secret_hits = _secret_like_tracked(files)
    if secret_hits:
        fail("secret/credential-like files must never be tracked: " + ", ".join(secret_hits))

    deploy_bad = _non_example_deploy_files(files)
    if deploy_bad:
        fail("deploy/ holds example profiles only: " + ", ".join(deploy_bad))

    stray = _stray_root_entries(files)
    if stray:
        fail("root entries outside the canonical set: " + ", ".join(stray))

    for missing in _missing_required_dirs():
        fail("required canonical directory missing: " + missing)

    # A location contract that names a path nobody created, or one that was
    # deleted, is worse than silence: an agent follows it and creates the wrong
    # thing in the wrong place. Two such references were already present when
    # this rule was added (`codes/AGENTS.md`, `scripts/verify_entity_resolution.py`),
    # which is why the check is mechanical rather than a review habit.
    for ref in broken_contract_references():
        fail(f"docs/ARTIFACT_LOCATIONS.md names a path that does not exist: {ref}")

    if FAILURES:
        print("ARTIFACT-LOCATION VIOLATIONS:")
        for failure in FAILURES:
            print(" - " + failure)
        return 1
    print("artifact-location contract: all rules hold")
    return 0


if __name__ == "__main__":
    sys.exit(main())