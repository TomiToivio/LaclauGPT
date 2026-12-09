---
document: docs/AGENT_POLICY_COVERAGE.md
status: implementation record
issue: 247
owner: Tomi Toivio
---

# Agent policy coverage

Implementation record for [#247](https://github.com/TomiToivio/LaclauGPT/issues/247). This public table
records the active public repositories only. The private inventory and private exceptions are kept in
`LaclauGPT-Private`; no private repository name, path or operational state is copied here.

## Public repositories

| Repository | Effective instruction entry | Rollout PR | State on 9 December 2026 |
|---|---|---|---|
| `LaclauGPT` | `AGENTS.md`, `HERMES.md`, `CLAUDE.md`, `CODEX.md`; umbrella skill | #248 (merged), #249 (merged), #251 | Canonical policy and root pointer are on `main`. #248 was merged with author **and** committer `Tomi Toivio (ψ/acc) <tomi.toivio@helsinki.fi>`, not `LaclauGPT`; this is recorded as a policy exception because correcting it needs a history rewrite, which is the owner's decision. #251 adds this coverage record, the journal-signature correction and the `CLAUDE.md`/`CODEX.md` pointers. |
| `LaclauGPT-Data-Collection` | `AGENTS.md`; `HERMES.md`, `CLAUDE.md`, `CODEX.md` defer to it | #710 | Open. `lint Python tree` and `tests` fail; not mergeable as green until those failures are explained or fixed. |
| `LaclauGPT-Data-Analysis` | `AGENTS.md`, `skills/laclaugpt-data-analysis/SKILL.md`; other instruction files defer to `AGENTS.md` | #818 | Merged. All reported checks passed. |
| `LaclauGPT-Data-Visualization` | `AGENTS.md`; other instruction files defer to it | #450 | Open. `test (3.11)`, `test (3.12)` and `test (3.13)` fail; the failures must be diagnosed before merge. |
| `LaclauGPT-Multimodal-Analysis` | `AGENTS.md` | #457 | Open but conflicting. The branch also changes `docs/REPO_MAP.md` and `tests/test_issue188_roihu_harness.py`, which are outside the policy scope; do not merge as-is. |
| `LaclauGPT-TikTok-Scraper` | `AGENTS.md` | #34 | Open. `node-and-extension` fails on an out-of-sync `package-lock.json` (`npm ci`), a pre-existing repository issue; the policy change is documentation-only. |

## Attribution checks

| Check | Evidence | State |
|---|---|---|
| Public message signature | This record's PR bodies and the rollout PR bodies end with a standalone `LaclauGPT` line. | Checked in the rollout PRs. |
| Git author and committer | Policy commits on #251 and the module rollout branches show `LaclauGPT <tomi.toivio@helsinki.fi>` for both fields. | Verified by the GitHub commit API for #251, #710, #818, #450, #457, #34 and the private rollout. #248 (merged) fails: both fields are `Tomi Toivio (ψ/acc)`; recorded as an exception, not silently accepted. |
| Markdown signature | The canonical policy, this record and each rollout block end with `LaclauGPT`. | Present. |
| Human responsibility | The canonical policy records proposed interpretation, evidence, uncertainty and the separate researcher decision. | Present. |

## Verification: what is enforced, and what is not

`scripts/verify_editing_policy.py` is the reviewable part of the policy. It runs in CI on every push
(static mode) and, for a pull request, over the commits of that request:

| Rule | What fails |
| --- | --- |
| `manuscript-statement-missing`, `manuscript-author-missing`, `manuscript-policy-link-missing` | A manuscript does not carry its authorship statement or the policy link. |
| `publication-plan-parity` | The publication plan and the guard disagree about which files are manuscripts. |
| `manuscript-claims-collaborative-regime` | A manuscript announces the wrong regime. |
| `instruction-file-does-not-point-at-policy` | `AGENTS.md`, `CLAUDE.md`, `CODEX.md` or `HERMES.md` does not link the policy. |
| `manuscript-change-unauthorized` | An agent commit changed a manuscript without `LaclauGPT-Task: proofreading\|translation\|references\|editorial-comment`. |
| `manuscript-change-without-authorizer` | The same commit has no `Authorized-By:` trailer naming the human who asked. |
| `collaborative-note-missing` | A Markdown file an agent touched in the reviewed range carries no collaborative-assemblage note. |
| `agent-commit-author`, `agent-commit-committer` | An agent commit is not authored **and** committed by `LaclauGPT <tomi.toivio@helsinki.fi>`. |
| `agent-alias-identity` | A commit identity reads like a model or tool name instead of `LaclauGPT`. |

`scripts/verify_editing_policy_test.py` exercises every rule twice — clean fixture and defect — in a
throwaway git repository, 15 cases, dependency-free. A guard that is only ever run against the real
history cannot prove it rejects anything.

**What the guard cannot do.** It cannot tell a proof-reading edit from a rewrite inside a manuscript; it
enforces that the task was *declared* and a human *named*, and leaves the judgement to the reviewer. It
does not inspect issues, reviews or comments (GitHub has no commit hook for prose), so the message
signature remains verified by reading. Range mode judges only files the range touched, so adoption did not
require rewriting untouched documents.

**Deliberate scope of the note check.** The collaborative note is required where an agent edited a file in
the reviewed range. On 9 December 2026 the 22 Markdown files already edited during this rollout were given
the note in one pass; no untouched document was rewritten.

## Exceptions and open work

- **LaclauGPT #248** is merged with a human author/committer. The policy cannot be made retroactively true; a history rewrite would be required, and that is the owner's decision.
- **LaclauGPT `66f9955`** (the manuscript authorship statements, part of this rollout) changed all four
  manuscripts in an agent commit with no task trailer. It predates the guard and was authorized by #247
  itself, so it is recorded as a pre-rule exception rather than repaired by rewriting history.
- **Multimodal #457** is conflicting and carries unrelated test/documentation changes. It must be rebased
  or replaced with a policy-only commit before review.
- **Data-Collection #710** has failing lint and tests. **Data-Visualization #450** has failing Python test
  matrices. Neither failure is excused by the policy change; diagnose before merge.
- **Private repositories** are tracked in the private inventory and a private coverage record. Their rollout is not publicly detailed.
- **Source registry, matched pilot, versioned research skill and global-collection verification** remain
  open research tasks. They are not satisfied by this instruction rollout.
- The policy is **not** authorization to restart paused collection or to create new schedules.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
