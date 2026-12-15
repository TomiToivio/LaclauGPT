"""Tests for the editing-policy guard (#247).

The guard exists so that the policy can fail instead of being cited. That only holds if the guard itself
fails when it should, so every rule is exercised twice: once on a clean fixture and once on the specific
defect the rule names.

The tests build a throwaway git repository rather than reading this one. A check that only ever runs
against the real history cannot prove it rejects anything.

Run: python3 scripts/verify_editing_policy_test.py   (also collectable by pytest)
"""

from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import tempfile
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().with_name("verify_editing_policy.py")
spec = importlib.util.spec_from_file_location("verify_editing_policy", MODULE_PATH)
assert spec and spec.loader
policy = importlib.util.module_from_spec(spec)
# Register before execution: a dataclass resolves its string annotations through sys.modules, and a
# module that is executed but never registered fails there on Python 3.14+.
sys.modules[spec.name] = policy
spec.loader.exec_module(policy)

AGENT = ("LaclauGPT", "tomi.toivio@helsinki.fi")
HUMAN = ("Tomi Toivio", "tomi.toivio@helsinki.fi")
MANUSCRIPT = policy.MANUSCRIPTS[0]
NOTE = "\n" + policy.COLLABORATIVE_NOTE + "\n"
STATEMENT = (
    f"> **Author: Tomi Toivio (tomi.toivio@helsinki.fi).** {policy.MANUSCRIPT_STATEMENT}.\n"
    f"> See [{policy.POLICY_DOC}]({policy.POLICY_DOC}).\n"
)

FIXED_DATE = "2026-12-09T12:00:00+00:00"


def _git(root: Path, *args: str, author=AGENT, committer=None) -> str:
    committer = committer or author
    environment = {
        **os.environ,
        "GIT_AUTHOR_NAME": author[0],
        "GIT_AUTHOR_EMAIL": author[1],
        "GIT_COMMITTER_NAME": committer[0],
        "GIT_COMMITTER_EMAIL": committer[1],
        "GIT_AUTHOR_DATE": FIXED_DATE,
        "GIT_COMMITTER_DATE": FIXED_DATE,
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_SYSTEM": os.devnull,
    }
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, env=environment, check=False
    )
    assert result.returncode == 0, f"git {args} failed: {result.stderr}"
    return result.stdout


def _repo() -> Path:
    root = Path(tempfile.mkdtemp(prefix="policy-"))
    _git(root, "init", "-q", "-b", "main")
    _git(root, "config", "user.name", "LaclauGPT")
    _git(root, "config", "user.email", AGENT[1])
    _git(root, "config", "commit.gpgsign", "false")
    return root


def _write(root: Path, path: str, text: str) -> None:
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def _commit(root: Path, message: str, files: dict[str, str], *, author=AGENT, committer=None) -> str:
    for path, text in files.items():
        _write(root, path, text)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", message, author=author, committer=committer)
    return _git(root, "rev-parse", "HEAD").strip()


def _canon(root: Path, *, manuscript: str = STATEMENT) -> None:
    """A minimal clean repository: policy, plan, instruction file and one manuscript."""
    _write(root, policy.POLICY_DOC, "---\nstatus: canonical\n---\n\n# Policy\n\n" + policy.COLLABORATIVE_NOTE)
    _write(root, policy.PRACTICE_DOC, "# Practice\n\n" + policy.COLLABORATIVE_NOTE + "\n")
    _write(
        root,
        policy.PUBLICATION_PLAN,
        "\n".join(f"https://github.com/x/blob/main/{name}" for name in policy.MANUSCRIPTS),
    )
    for name in policy.MANUSCRIPTS:
        _write(root, name, f"# Manuscript\n\n{manuscript}")
    for name in policy.INSTRUCTION_FILES:
        _write(root, name, f"See [{policy.POLICY_DOC}]({policy.POLICY_DOC}).\n")
    _commit(root, "canon", {})


# --------------------------------------------------------------------------- static mode


def test_a_clean_repository_has_no_findings() -> None:
    root = _repo()
    _canon(root)
    assert policy.check_static(root) == []


def test_an_unfinished_manuscript_needs_no_agent_metadata() -> None:
    root = _repo()
    _canon(root, manuscript="")
    rules = {finding.rule for finding in policy.check_static(root)}
    assert "manuscript-statement-missing" not in rules and "manuscript-author-missing" not in rules


def test_plan_parity_is_checked_in_both_directions() -> None:
    root = _repo()
    _canon(root)
    _write(root, policy.PUBLICATION_PLAN, "No public manuscript listed.")
    assert "publication-plan-parity" in {f.rule for f in policy.check_static(root)}
    _write(
        root,
        policy.PUBLICATION_PLAN,
        "\n".join(
            f"https://github.com/x/blob/main/{name}"
            for name in (*policy.MANUSCRIPTS, *policy.PRIVATE_ONLY_MANUSCRIPTS)
        ),
    )
    assert "publication-plan-parity" in {f.rule for f in policy.check_static(root)}


def test_an_instruction_file_that_does_not_point_at_the_policy_is_reported() -> None:
    root = _repo()
    _canon(root)
    _write(root, "HERMES.md", "# Hermes\n\nNo policy pointer here.\n")
    assert "instruction-file-does-not-point-at-policy" in {f.rule for f in policy.check_static(root)}


def test_a_manuscript_announcing_the_collaborative_regime_is_reported() -> None:
    root = _repo()
    _canon(root, manuscript=STATEMENT + "\n**Editing regime: HUMAN-IN-THE-LOOP**\n")
    assert "manuscript-claims-collaborative-regime" in {f.rule for f in policy.check_static(root)}


# --------------------------------------------------------------------------- range mode


def test_an_agent_commit_with_the_agreed_identity_is_accepted() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(root, "docs: add a note\n", {"docs/note.md": "# Note\n\n" + NOTE})
    assert policy.check_range(base, "HEAD", root) == []


def test_an_agent_commit_signed_by_a_model_name_is_reported() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(root, "docs: note\n", {"docs/note.md": "# Note\n\n" + NOTE}, author=("qwen3.8-flash", "x@y.z"))
    rules = {finding.rule for finding in policy.check_range(base, "HEAD", root)}
    assert "agent-alias-identity" in rules


def test_an_agent_commit_with_the_wrong_committer_is_reported() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(
        root,
        "docs: note\n",
        {"docs/note.md": "# Note\n\n" + NOTE},
        author=AGENT,
        committer=("Tomi Toivio (ψ/acc)", AGENT[1]),
    )
    assert "agent-commit-committer" in {f.rule for f in policy.check_range(base, "HEAD", root)}


def test_an_agent_commit_touching_a_manuscript_is_forbidden() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(root, "typo fix\n", {MANUSCRIPT: "# Manuscript\n\n" + STATEMENT + "\nfixed\n"})
    rules = {finding.rule for finding in policy.check_range(base, "HEAD", root)}
    assert "manuscript-change-by-agent" in rules


def test_declared_manuscript_assistance_does_not_override_author_only_policy() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(
        root,
        "proofread the abstract\n\nLaclauGPT-Task: proofreading\nAuthorized-By: Tomi Toivio\n",
        {MANUSCRIPT: "# Manuscript\n\n" + STATEMENT + "\ncorrected typo\n"},
    )
    assert "manuscript-change-by-agent" in {f.rule for f in policy.check_range(base, "HEAD", root)}


def test_an_undeclared_task_name_is_not_an_authorization() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(
        root,
        "improve the argument\n\nLaclauGPT-Task: rewrite\nAuthorized-By: Tomi Toivio\n",
        {MANUSCRIPT: "# Manuscript\n\n" + STATEMENT + "\nrewritten\n"},
    )
    assert "manuscript-change-by-agent" in {f.rule for f in policy.check_range(base, "HEAD", root)}


def test_a_human_commit_may_touch_a_manuscript_without_any_trailer() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(root, "author rewrite\n", {MANUSCRIPT: "# Manuscript\n\n" + STATEMENT + "\nnew\n"}, author=HUMAN)
    assert policy.check_range(base, "HEAD", root) == []


def test_agent_markdown_without_the_collaborative_note_is_reported() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(root, "docs: bare note\n", {"docs/bare.md": "# Bare\n\nNo notice.\n"})
    findings = policy.check_range(base, "HEAD", root)
    assert [f.detail for f in findings] == ["docs/bare.md"]


def test_a_later_commit_that_adds_the_note_satisfies_the_rule() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    _commit(root, "docs: bare note\n", {"docs/bare.md": "# Bare\n\nNo notice.\n"})
    _commit(root, "docs: add the notice\n", {"docs/bare.md": "# Bare\n\n" + NOTE})
    assert policy.check_range(base, "HEAD", root) == []


def test_the_note_is_matched_across_line_wrapping_and_bold_markers() -> None:
    root = _repo()
    _canon(root)
    base = _git(root, "rev-parse", "HEAD").strip()
    wrapped = "\n**Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +\nLanguage + Internet**\n"
    _commit(root, "docs: wrapped note\n", {"docs/wrapped.md": "# Wrapped\n" + wrapped})
    assert policy.check_range(base, "HEAD", root) == []


def test_private_manuscript_must_not_return_to_public_tree() -> None:
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        _write(root, policy.PRIVATE_ONLY_MANUSCRIPTS[0], "synthetic content")
        assert "private-manuscript-in-public-tree" in {f.rule for f in policy.check_static(root)}


def main() -> int:
    tests = [(name, value) for name, value in sorted(globals().items()) if name.startswith("test_")]
    failures = 0
    for name, test in tests:
        try:
            test()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL  {name}: {exc}")
        else:
            print(f"ok    {name}")
    print(f"\n{len(tests) - failures}/{len(tests)} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
