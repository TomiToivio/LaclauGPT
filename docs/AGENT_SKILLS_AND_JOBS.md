# Agent skills and daily jobs

Umbrella inventory for [issue #171](https://github.com/TomiToivio/LaclauGPT/issues/171).
Status: **partial, 2026-12-07 (second pass)** — canonical skills are registered, four
daily jobs are installed on the agent host, the umbrella skill tree is consolidated
(one canonical skill, one justified verifier skill, one alias, four reference
documents) and the three module clones the jobs execute were fast-forwarded to
`main` so they can no longer load retired wording. First scheduled runs and the two
remaining runtime acceptance checks are still pending.
Host paths, job identifiers and credentials stay in private runtime storage, not in
this repository.

## Canonical skills

| Repository | Canonical skill | Daily job | Schedule (EET) |
|---|---|---|---|
| LaclauGPT | `skills/laclaugpt/SKILL.md` | `laclaugpt-daily` | 18:00 |
| LaclauGPT-Data-Collection | `skills/laclaugpt-data-collection/SKILL.md` | `noopunk-daily-collection` | 07:40 |
| LaclauGPT-Data-Analysis | `skills/laclaugpt-data-analysis/SKILL.md` | `laclaugpt-analysis-daily` | 08:10 |
| LaclauGPT-Data-Visualization | `skills/laclaugpt-data-visualization/SKILL.md` | `laclaugpt-visualization-daily` | 08:20 |

All four run on the same NooPunk agent host (Europe/Helsinki) under the existing
Hermes scheduler. Each job loads its repository skill, reads that repository's
`AGENTS.md`, and works inside the repository checkout. Continuous collectors,
systemd services, CI and script-only infrastructure monitors are separate from
these jobs.

## Skill registration (host side)

Hermes loads skills from the profile tree, so each canonical skill is registered
in the profile's `research/` skill directory. **All four are now pointer entry
points**: a short file with frontmatter that names the repository skill as the only
authoritative source and keeps just the host-portable facts a repository cannot
hold. No profile copy carries a second copy of the guidance, so the profile cannot
drift from `main`.

- `laclaugpt` — pointer → `skills/laclaugpt/SKILL.md` + its `references/`.
- `laclaugpt-data-collection` — pointer (the pattern the others now follow).
- `laclaugpt-data-analysis` — pointer → `skills/laclaugpt-data-analysis/SKILL.md` (#754).
- `laclaugpt-data-visualization` — pointer → `skills/laclaugpt-data-visualization/SKILL.md` (#426).

**Clone state matters as much as registration.** The three module jobs execute
from `~/repos/LaclauGPT-Data-{Collection,Analysis,Visualization}` on the agent host,
so a clone parked behind `main` (or on a topic branch) makes the scheduled run read
retired wording even though the repository is correct. Measured 2026-12-07: Analysis
was on `issue-skills-multimodality` 19 commits behind, Visualization 15 behind and
Collection 2 behind — all three carrying the pre-#754/#426 branch policy. All three
were fast-forwarded to `main`; the job workdirs are now verified current before the
first scheduled runs.

## Legacy skills and aliases

Audit completed 2026-12-07 against each repository's `main`. Three categories, and the
`skills/` tree now matches them: **canonical**, **thin alias**, **reference document**
(not a skill).

| Repository | Skill | Disposition |
|---|---|---|
| LaclauGPT | `laclaugpt` | **Canonical** |
| LaclauGPT | `cross-module-contracts` | **Justified second skill.** Frontmatter added — it had none, so nothing could load it. It stays separate because it verifies shared contracts rather than describing operation, and two sibling repos plus a private conformance note point at it by name. |
| LaclauGPT | `laclaugpt-daily-report` | Thin alias → `references/daily-report.md` (10 lines, no guidance) |
| LaclauGPT | `hermes-operations`, `hermes-cron`, `hermes-ai26-operations` | **Folded into reference documents**: `references/hermes-operations.md`, `references/cron-and-schedules.md`, `references/ai26-operations.md`. All three carried substantial unique guidance (140/55/220 lines) but **no YAML frontmatter**, so they were unregistrable dead weight; content moved verbatim, references rewritten in `HERMES.md`, `docs/HERMES_OPERATIONS.md`, `docs/AI26_EXECUTION_ARCHITECTURE.md` and the canonical skill. |
| Data-Collection | `laclaugpt-data-collection` | **Canonical** |
| Data-Collection | `cyborg-anthropologist` | Thin alias → canonical Collection skill (10 lines) |
| Data-Analysis | `laclaugpt-data-analysis` | **Canonical** |
| Data-Analysis | `ai26-agent-transport`, `ai26-discourse-analyst`, `discourse-analyst`, `multimodal-social-semiotics` | **Already thin aliases** (9–13 lines each): frontmatter, one pointer to the canonical skill plus the mode to follow, and "do not execute an additional daily job for this alias". No duplicated guidance — nothing to merge. |
| Data-Visualization | `laclaugpt-data-visualization` | **Canonical** |
| Data-Visualization | `ai26-research-assistant` | Thin compatibility pointer to the umbrella `references/research-assistant.md`; merge the umbrella change before the Visualization pointer. No separate job. |

Nothing was deleted. The three folded documents are byte-identical below a provenance
header that says where they came from and why they are not skills.

## Operational exceptions (not daily agent jobs)

These are script-only monitors and stay separate, as #171 permits for operational
reliability:

- `fleet-health-daily` — 07:30, infrastructure health script.
- `fi27-collection-health` — 06:15, FI27 collection health script.

Unrelated personal jobs (`paper-ledger-sync-107`, `noosfaari-writing-daily-check`,
`paper-interlocutor-noopunk-1600`, `roihu-firecrest-ready`) are unchanged.

## Verification

- The profile lists `laclaugpt`, `laclaugpt-data-collection`,
  `laclaugpt-data-analysis` and `laclaugpt-data-visualization` as enabled local skills
  (`hermes skills list`, category `research`), and all four entries are now pointers.
- Job schedules above were confirmed from the scheduler after creation.
- Deployment smoke runs were fired for the Analysis and Visualization jobs to
  prove skill loading; their one-line outcomes are reported on #171.
- Umbrella skill tree: `skills/` now holds one canonical skill, one justified verifier
  skill and one 10-line alias; three former skills became reference documents with their
  content unchanged. Verified by `git grep` for the retired paths (zero hits) and by
  counting SKILL.md frontmatter (3 of 3 present; was 3 of 6).
- Job clones: the three module clones were fast-forwarded to `main` and each skill file
  on disk now carries the current branch policy (spot-checked in all three).
- First scheduled runs: umbrella 2026-12-07 18:00; module jobs 2026-12-08
  07:40 / 08:10 / 08:20 EET.
- Overlap prevention: each job has its own session and schedule; the Collection
  job keeps its existing run-ledger lock.

## Known limits

- No host-side change was made on Laskin; these jobs run on the NooPunk host only.
  Laskin *is* reachable from NooPunk over SSH (verified 2026-12-07), so a job that
  reports Laskin-side state as "unverifiable from here" is under-claiming.
- First scheduled runs have not happened yet, so failure handling and real
  delivery are unverified until then.
- After both research-assistant migration PRs merge, confirm remaining alias callers resolve the umbrella reference and no duplicate job exists.
- Operator: remove stale blanket SSH-denied assumptions from the umbrella job prompt. Attempt authorized, bounded, noninteractive read-only Laskin checks; report the actual observation or the specific current failure, rather than assuming permanent inaccessibility. Verify this in the next scheduled report.
- Keep the Collection #629 independent scientific/technical execution guarantees until an operator verifies equivalent failure isolation or Tomi approves the split explicitly.

## Host acceptance checklist (authorized NooPunk operator)

- [ ] Record the reviewed main revision and pointer resolution for each job and remaining legacy caller; preserve a private rollback copy.
- [ ] Confirm scheduler timezone, working directory, private logs, locks, timeout and retry ledger. Keep sensitive operational details private.
- [ ] Record a manual and scheduled run per job, delivery outcomes, independent error handling, duplicate prevention, lock contention and timeout recovery. The Analysis and Visualization manual runs were reported successful on #171; scheduled runs remain pending.
- [ ] Reconcile Collection #629 with the proposed single entrypoint: preserve independently scheduled scientific reporting and technical maintenance until Tomi approves a change and the operator demonstrates independent locks, bounded budgets, retries and recovery.
- [ ] Retire any remaining alias only after caller migration and operator verification; continuous workers, CI and script-only monitors are unaffected.
- [ ] Keep #171 open until host acceptance and all reviewed PRs are complete.
