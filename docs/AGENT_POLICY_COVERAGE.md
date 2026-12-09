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
| `LaclauGPT` | `AGENTS.md`, `HERMES.md`, `CLAUDE.md`, `CODEX.md`; umbrella skill | #248 | Open. Adds the operational pointer and versioned reference. `integrity` is red on the pre-existing `docs/reports/2026-12-09.md` port citation; not a policy failure. |
| `LaclauGPT-Data-Collection` | `AGENTS.md`; `HERMES.md`, `CLAUDE.md`, `CODEX.md` defer to it | #710 | Open. `lint Python tree` and `tests` fail; not mergeable as green until those failures are explained or fixed. |
| `LaclauGPT-Data-Analysis` | `AGENTS.md`, `skills/laclaugpt-data-analysis/SKILL.md`; other instruction files defer to `AGENTS.md` | #818 | Open. Checks were still running when this record was written. |
| `LaclauGPT-Data-Visualization` | `AGENTS.md`; other instruction files defer to it | #450 | Open. Checks were still running when this record was written. |
| `LaclauGPT-Multimodal-Analysis` | `AGENTS.md` | #457 | Open but conflicting. The branch also changes `docs/REPO_MAP.md` and `tests/test_issue188_roihu_harness.py`, which are outside the policy scope; do not merge as-is. |
| `LaclauGPT-TikTok-Scraper` | `AGENTS.md` | #34 | Open. Repository is marked unmaintained, but the policy applies to any agent that touches it. |

## Attribution checks

| Check | Evidence | State |
|---|---|---|
| Public message signature | This record's PR bodies and the rollout PR bodies end with a standalone `LaclauGPT` line. | Checked in the rollout PRs. |
| Git author and committer | Policy commits on the rollout branches show `LaclauGPT <tomi.toivio@helsinki.fi>` for both fields. | Verified on the Data-Collection branch; the other rollout PR bodies also claim it, and each needs the same `git show --format=fuller` check before merge. |
| Markdown signature | The canonical policy, this record and each rollout block end with `LaclauGPT`. | Present. |
| Human responsibility | The canonical policy records proposed interpretation, evidence, uncertainty and the separate researcher decision. | Present. |

## Exceptions and open work

- **Multimodal #457** is conflicting and carries unrelated test/documentation changes. It must be rebased
  or replaced with a policy-only commit before review.
- **Data-Collection #710** has failing lint and tests. The failure must be diagnosed; it is not excused by
  the policy change.
- **Private repositories** are tracked in the private inventory. Their rollout is not publicly detailed.
- **Source registry, matched pilot, versioned research skill and global-collection verification** remain
  open research tasks. They are not satisfied by this instruction rollout.
- The policy is **not** authorization to restart paused collection or to create new schedules.

LaclauGPT
