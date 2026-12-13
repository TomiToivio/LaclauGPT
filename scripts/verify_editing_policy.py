#!/usr/bin/env python3
"""Offline guard: the two editing regimes and the LaclauGPT attribution (#247).

The policy is written once in `docs/HUMAN_IN_THE_LOOP.md`, and every repository points at it. What prose
cannot do is fail. This guard is the part that can:

* **manuscripts are human-only** — each active manuscript file carries its authorship statement, the publication plan
  lists exactly those four, and no agent commit changed one without declaring the specific task it was
  asked to perform (`LaclauGPT-Task: proofreading|translation|references|editorial-comment` plus
  `Authorized-By:`);
* **everything else is human-in-the-loop** — a Markdown file an agent touched in the reviewed range carries
  the collaborative-assemblage note, so a later reader can tell whose working material the text is;
* **the name is the name** — an agent commit is authored *and* committed by
  `LaclauGPT <tomi.toivio@helsinki.fi>`, never by a model name, a persona or a human's identity.

Two modes, because they answer different questions:

    python3 scripts/verify_editing_policy.py                       # static: is the canon intact?
    python3 scripts/verify_editing_policy.py --range origin/main..HEAD   # review: what did this change do?

Static mode runs on every push. Range mode runs on a pull request and only judges files the range touched,
so adopting the note does not require a mass rewrite of untouched documents — which the policy explicitly
forbids.

Scope is deliberately narrow. The guard cannot tell a proof-reading edit from a rewrite inside a manuscript;
it enforces that an agent *declared* the task and that a human is named, which is exactly the reviewable
part. Judgement stays with the reviewer, and the policy says so.

Human commits are never required to carry any of this: preserving human authorship means not demanding
agent notices from people.

Offline and dependency-free, like its siblings `verify_reported_ports.py` and `verify_two_machine_policy.py`.

Run: python3 scripts/verify_editing_policy.py [--range BASE..HEAD] [--json PATH]
Exit: 0 clean, 1 findings, 2 usage or git problem.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: The two active Tomi-owned manuscript files (docs/PUBLICATION_PLAN.md is the authority; parity is
#: checked below). The two planned later manuscripts (AC/DT Assemblages and Graphs; AI26 Preliminary
#: Results) are listed in the plan as TBD without placeholder files after the owner's 2026-12-13
#: decision (LaclauGPT#149) — repair CI/Pages for the existing manuscripts, do not restore placeholders.
MANUSCRIPTS = (
    "LaclauGPT_Ideological_Contestation_Over_AI.md",
    "LaclauGPT_AC_DT_Discourse_Machine.md",
)

#: What makes a manuscript file self-describing when it travels alone.
MANUSCRIPT_STATEMENT = "This manuscript is human-written"

#: Instruction files that must point an agent at the policy it is bound by.
INSTRUCTION_FILES = ("AGENTS.md", "CLAUDE.md", "CODEX.md", "HERMES.md")

POLICY_DOC = "docs/HUMAN_IN_THE_LOOP.md"
PRACTICE_DOC = "docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md"
PUBLICATION_PLAN = "docs/PUBLICATION_PLAN.md"

#: The collaborative note, whitespace-normalised so line wrapping and bold markers cannot hide it.
COLLABORATIVE_NOTE = "Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet"

AGENT_NAME = "LaclauGPT"
AGENT_EMAIL = "tomi.toivio@helsinki.fi"

#: The only tasks an agent may perform on a manuscript, and only when a human asked for that task.
ALLOWED_TASKS = ("proofreading", "translation", "references", "editorial-comment")
TASK_TRAILER = re.compile(r"^LaclauGPT-Task:\s*(?P<task>[a-z-]+)\s*$", re.MULTILINE)
AUTHORIZER_TRAILER = re.compile(r"^Authorized-By:\s*(?P<who>\S.{0,80})$", re.MULTILINE)

#: Model and tool names that must never appear as a commit identity. Deliberately a heuristic: the
#: policy's rule is "agents call themselves LaclauGPT, not a model name or a persona", and a model name
#: in the author field is the observable form of that violation. A match is a request for a human to
#: look, not a machine verdict on authorship.
AGENT_ALIASES = re.compile(
    r"(?i)\b(qwen|gemma|gpt|chatgpt|claude|llama|deepseek|mistral|mixtral|sonnet|opus|haiku"
    r"|copilot|cursor|codex|hermes|assistant|openai|anthropic|dashscope)"
)

#: Files whose regime is stated in the text itself; a notice for the wrong regime is a defect.
NOTICE_HUMAN_ONLY = "Editing regime: HUMAN-ONLY"
NOTICE_HUMAN_IN_THE_LOOP = "HUMAN-IN-THE-LOOP"


@dataclass(frozen=True)
class Finding:
    """One policy violation, with the rule that produced it and the evidence that shows it."""

    rule: str
    detail: str

    def line(self) -> str:
        return f"FAIL  {self.rule}: {self.detail}"


def _normalise(text: str) -> str:
    return " ".join(text.split())


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _git(*args: str, root: Path = ROOT) -> str:
    """Run one git command and return stdout; a failure is a usage problem, not a finding."""
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {result.stderr.strip()[:200]}")
    return result.stdout


# --------------------------------------------------------------------------- static mode


def check_static(root: Path = ROOT) -> list[Finding]:
    """The canon itself: manuscripts, plan parity, policy documents, instruction pointers."""
    findings: list[Finding] = []

    for name in MANUSCRIPTS:
        path = root / name
        if not path.is_file():
            findings.append(Finding("manuscript-missing", name))
            continue
        text = _normalise(_read(path))
        if MANUSCRIPT_STATEMENT not in text:
            findings.append(Finding("manuscript-statement-missing", name))
        if AGENT_EMAIL not in text:
            findings.append(Finding("manuscript-author-missing", name))
        if POLICY_DOC not in _read(path):
            findings.append(Finding("manuscript-policy-link-missing", name))
        if NOTICE_HUMAN_IN_THE_LOOP in text:
            findings.append(Finding("manuscript-claims-collaborative-regime", name))

    plan = root / PUBLICATION_PLAN
    if not plan.is_file():
        findings.append(Finding("publication-plan-missing", PUBLICATION_PLAN))
    else:
        listed = set(re.findall(r"blob/main/(LaclauGPT_[A-Za-z_]+\.md)", _read(plan)))
        if listed != set(MANUSCRIPTS):
            findings.append(
                Finding(
                    "publication-plan-parity",
                    f"plan lists {sorted(listed)}; guard knows {sorted(MANUSCRIPTS)}",
                )
            )

    for document in (POLICY_DOC, PRACTICE_DOC):
        if not (root / document).is_file():
            findings.append(Finding("policy-document-missing", document))

    policy = root / POLICY_DOC
    if policy.is_file():
        if "status: canonical" not in _read(policy)[:400]:
            findings.append(Finding("policy-not-marked-canonical", POLICY_DOC))

    for name in INSTRUCTION_FILES:
        path = root / name
        if not path.is_file():
            findings.append(Finding("instruction-file-missing", name))
            continue
        text = _read(path)
        if POLICY_DOC not in text and PRACTICE_DOC not in text:
            findings.append(Finding("instruction-file-does-not-point-at-policy", name))

    return findings


# --------------------------------------------------------------------------- range mode


@dataclass(frozen=True)
class Commit:
    sha: str
    author_name: str
    author_email: str
    committer_name: str
    committer_email: str
    message: str

    @property
    def is_agent(self) -> bool:
        return AGENT_NAME in {self.author_name, self.committer_name}

    @property
    def names_an_agent_alias(self) -> bool:
        """Does an identity field read like a model or tool rather than a person or the collective?"""
        return bool(
            AGENT_ALIASES.search(self.author_name)
            or AGENT_ALIASES.search(self.author_email.split("@")[0])
            or AGENT_ALIASES.search(self.committer_name)
            or AGENT_ALIASES.search(self.committer_email.split("@")[0])
        )


def read_commits(base: str, head: str, root: Path = ROOT) -> list[Commit]:
    """Every commit in the range, with both identities and the full message."""
    fmt = "%H%x1f%an%x1f%ae%x1f%cn%x1f%ce%x1f%B%x1e"
    raw = _git("log", f"--format={fmt}", f"{base}..{head}", root=root)
    commits: list[Commit] = []
    for chunk in raw.split("\x1e"):
        if not chunk.strip():
            continue
        sha, an, ae, cn, ce, message = chunk.lstrip("\n").split("\x1f", 5)
        commits.append(Commit(sha, an, ae, cn, ce, message))
    return commits


def changed_paths(sha: str, root: Path = ROOT) -> list[tuple[str, str]]:
    """``(status, path)`` for files added or modified by one commit, deletions excluded."""
    raw = _git("diff-tree", "--no-commit-id", "--name-status", "-r", "-z", "--diff-filter=AM", sha,
               root=root)
    parts = [part for part in raw.split("\0") if part]
    return [(parts[index], parts[index + 1]) for index in range(0, len(parts) - 1, 2)]


def _blob(rev: str, path: str, root: Path = ROOT) -> str:
    return _git("show", f"{rev}:{path}", root=root)


def check_range(base: str, head: str, root: Path = ROOT) -> list[Finding]:
    """Identity, manuscript authorization and collaborative notes over one reviewed range."""
    findings: list[Finding] = []
    commits = read_commits(base, head, root)
    touched_by_agent: set[str] = set()

    for commit in commits:
        short = commit.sha[:8]
        if not commit.is_agent:
            if commit.names_an_agent_alias:
                findings.append(
                    Finding(
                        "agent-alias-identity",
                        f"{short}: author {commit.author_name!r} <{commit.author_email}>; agents "
                        f"commit as {AGENT_NAME} <{AGENT_EMAIL}>",
                    )
                )
            continue
        if (commit.author_name, commit.author_email) != (AGENT_NAME, AGENT_EMAIL):
            findings.append(
                Finding(
                    "agent-commit-author",
                    f"{short}: author {commit.author_name!r} <{commit.author_email}>",
                )
            )
        if (commit.committer_name, commit.committer_email) != (AGENT_NAME, AGENT_EMAIL):
            findings.append(
                Finding(
                    "agent-commit-committer",
                    f"{short}: committer {commit.committer_name!r} <{commit.committer_email}>",
                )
            )

        manuscripts = [
            path for _status, path in changed_paths(commit.sha, root) if path in MANUSCRIPTS
        ]
        if manuscripts:
            task = TASK_TRAILER.search(commit.message)
            authorizer = AUTHORIZER_TRAILER.search(commit.message)
            if task is None or task.group("task") not in ALLOWED_TASKS:
                findings.append(
                    Finding(
                        "manuscript-change-unauthorized",
                        f"{short}: {', '.join(manuscripts)} without a LaclauGPT-Task trailer "
                        f"({', '.join(ALLOWED_TASKS)})",
                    )
                )
            if authorizer is None:
                findings.append(
                    Finding(
                        "manuscript-change-without-authorizer",
                        f"{short}: {', '.join(manuscripts)} without an Authorized-By trailer",
                    )
                )

        for _status, path in changed_paths(commit.sha, root):
            if path.endswith(".md") and path not in MANUSCRIPTS:
                touched_by_agent.add(path)

    for path in sorted(touched_by_agent):
        try:
            text = _normalise(_blob(head, path, root))
        except RuntimeError:
            continue  # deleted later in the range; nothing left to carry the note
        if COLLABORATIVE_NOTE not in text:
            findings.append(Finding("collaborative-note-missing", path))

    return findings


# --------------------------------------------------------------------------- cli


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify the #247 editing regimes and attribution")
    parser.add_argument("--range", dest="range_spec", default=None,
                        help="BASE..HEAD to review (default: static checks only)")
    parser.add_argument("--json", type=Path, default=None, help="write findings here as JSON")
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    findings = check_static(args.root)
    if args.range_spec:
        if ".." not in args.range_spec:
            print("--range must look like BASE..HEAD", file=sys.stderr)
            return 2
        base, head = args.range_spec.split("..", 1)
        try:
            findings += check_range(base or "HEAD~1", head or "HEAD", args.root)
        except RuntimeError as exc:
            print(str(exc), file=sys.stderr)
            return 2

    for finding in findings:
        print(finding.line())
    if not findings:
        print("ok    editing regimes, manuscript authorization and attribution")

    if args.json is not None:
        args.json.write_text(
            json.dumps([finding.__dict__ for finding in findings], indent=2) + "\n", encoding="utf-8"
        )
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
