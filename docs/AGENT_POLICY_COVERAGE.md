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

## Exceptions and open work

- **LaclauGPT #248** is merged with a human author/committer. The policy cannot be made retroactively true; a history rewrite would be required, and that is the owner's decision.
- **Multimodal #457** is conflicting and carries unrelated test/documentation changes. It must be rebased
  or replaced with a policy-only commit before review.
- **Data-Collection #710** has failing lint and tests. **Data-Visualization #450** has failing Python test
  matrices. Neither failure is excused by the policy change; diagnose before merge.
- **Private repositories** are tracked in the private inventory and a private coverage record. Their rollout is not publicly detailed.
- **Source registry, matched pilot, versioned research skill and global-collection verification** remain
  open research tasks. They are not satisfied by this instruction rollout.
- The policy is **not** authorization to restart paused collection or to create new schedules.

LaclauGPT
