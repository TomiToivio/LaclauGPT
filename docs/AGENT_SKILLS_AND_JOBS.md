# Agent skills and daily jobs

Umbrella inventory for [issue #171](https://github.com/TomiToivio/LaclauGPT/issues/171).
Status: **verified, 2026-12-07 (third pass)** — canonical skills are registered, four
daily jobs are installed on the agent host and each loads its repository skill by name,
the umbrella skill tree is consolidated (one canonical skill, one justified verifier
skill, one alias, four reference documents), the three module clones the jobs execute
were fast-forwarded to `main`, and the runtime evidence below was measured from the
scheduler rather than assumed. Remaining follow-up (first *scheduled* fire of the three
module jobs) is tracked separately; see **Known limits**.
Host paths, job identifiers and credentials stay in private runtime storage, not in
this repository.

## Canonical skills

| Repository | Canonical skill | Daily job | Schedule (EET) |
|---|---|---|---|
| LaclauGPT | `skills/laclaugpt/SKILL.md` | `laclaugpt-daily` | 18:00 |
| LaclauGPT-Data-Collection | `skills/laclaugpt-data-collection/SKILL.md` | `noopunk-daily-collection` | 07:40 |
| LaclauGPT-Data-Analysis | `skills/laclaugpt-data-analysis/SKILL.md` | `laclaugpt-analysis-daily` | 08:10 |
| LaclauGPT-Data-Visualization | `skills/laclaugpt-data-visualization/SKILL.md` | `laclaugpt-data-visualization` | 02:00 |

All four run on the same NooPunk agent host (Europe/Helsinki) under the existing
Hermes scheduler. Each job loads its repository skill, reads that repository's
`AGENTS.md`, and works inside the repository checkout; the skill binding is set on the
job itself (`laclaugpt`, `laclaugpt-data-collection`, `laclaugpt-data-analysis`,
`laclaugpt-data-visualization`), so a run cannot start without the canonical skill in
context. The Collection job is named after the repository it serves rather than after
the skill; that name is the deployed one and is the single Collection entry point
(#629, `noopunk-daily-collection` at 07:40 with maintenance then ethnography).
Continuous collectors, systemd services, CI and script-only infrastructure monitors are
separate from these jobs.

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

## Legacy job disposition

Skills were audited above; this is the schedule side. Two hosts have run LaclauGPT agent
jobs — NooPunk, which hosts the four canonical jobs, and Laskin, which carries an older
profile.

| Host | Entry | State | Disposition |
|---|---|---|---|
| NooPunk | `LaclauGPT Data Analysis Daily` (22:00) | disabled | Legacy duplicate of `laclaugpt-analysis-daily`, and it carried the wrong skill binding (collection, not analysis). Retired; kept disabled as a rollback reference. |
| Laskin | `laclaugpt-data-analysis-2x` (13:00, 21:00) | enabled in config, inert | Processing worker that runs the AI-edition pipeline, not an agent report job. Kept: the pipeline work has to be migrated before this entry can go. |
| Laskin | `LaclauGPT AI26 Daily R&D Agent` (22:00) | **removed 2026-12-08** | Duplicate of the umbrella job's scientific/news scope. Deleted from the profile after a backup; it cannot be resurrected by a scheduler start. |
| Laskin | `LaclauGPT AI26 collection + research daily report` (16:00) | **removed 2026-12-08** (last status `error`, streak 2) | Duplicate of Collection + umbrella scope; superseded. Deleted after the same backup. |
| Laskin | `LaclauGPT daily technical maintenance` (06:00) | enabled in config, inert | Justified operational exception: host maintenance and report index, not a per-repository scientific job. |
| Laskin | `laclaugpt-pipeline-healthcheck` (every 6 h) | enabled in config, inert | Justified operational exception: script-only monitoring, which #171 keeps distinct from daily agent work. |
| Laskin | `LaclauGPT media pass` (every 10 min) | enabled in config, inert | Continuous worker that archives video and thumbnails. Distinct from daily agent jobs — that is the category #171 says not to disturb. |
| Laskin | `laclaugpt-deep-research`, `laclaugpt-scientific-literature`, `laclaugpt-data-collection` | disabled, inert | Retired before this pass. The Collection entry must stay disabled: `noopunk-daily-collection` is the single Collection job, and re-enabling this one would create the second job #629 exists to prevent. |

**Why the Laskin entries are inert, and what was retired.** They live in the `tomi`
profile on Laskin, which has no `hermes` binary on `PATH` and no Hermes scheduler process
running for that user — the Hermes processes on the host belong to a different profile —
and their last recorded runs are 2026-12-06. They therefore cannot execute, cannot deliver
a second report and cannot collide with a NooPunk run.

On 2026-12-08 the two duplicate AI26 report entries were removed from that profile after
writing `~/.hermes/cron/jobs.json.bak-20261208T0037`; the profile went from 16 jobs to 14
and the remaining file parses. Everything else was left alone deliberately: the pipeline
worker is capability that has to be migrated before it can go, the two operational
exceptions are what #171 permits, the media-pass worker is a continuous archiver, and the
three disabled entries are inert pointers to decisions already made. Removing the two
duplicates is the part that prevents a duplicated report if that scheduler is ever started;
deleting dormant capability on an untested profile would not have.

## Verification (measured 2026-12-07, ~22:20 EET)

Skill side, checked through the GitHub contents API rather than a local checkout:

- The four canonical skills exist on each repository's `main` with YAML frontmatter —
  `laclaugpt`, `laclaugpt-data-collection`, `laclaugpt-data-analysis`,
  `laclaugpt-data-visualization`.
- Umbrella `skills/` holds `laclaugpt` (canonical), `cross-module-contracts` (justified
  verifier) and `laclaugpt-daily-report` (10-line alias); the three former `hermes-*`
  skills are reference documents.
- Every module alias is 434–813 bytes: frontmatter, one pointer to the canonical skill,
  one line forbidding an extra daily job. No duplicated guidance, so no second job can
  be inferred from them.
- No public file instructs an agent to create a second daily job; the remaining
  occurrences of the old paths are prohibitions or pointers into the private repository.

Job side, read from the scheduler's own job and execution records on the agent host:

- Four enabled jobs, one per repository, each with its canonical skill bound on the job
  itself, so a run starts with the skill in context by construction rather than by
  prompt convention.
- `laclaugpt-daily`: the **scheduled** fire at 18:00 EET on 2026-12-07 started on its
  scheduled instant, completed at 18:06 and was delivered to Telegram. That is the
  end-to-end proof for the umbrella job.
- `laclaugpt-analysis-daily` and `laclaugpt-data-visualization`: completed and delivered
  runs on 2026-12-07, including the full manual audits reported on #171.
  `noopunk-daily-collection`: two completed and delivered runs on 2026-12-07 covering
  maintenance, then ethnography.
- Failure accounting: `failure_streak` is 0 on all four. The scheduler records
  per-execution status, start and finish, delivery outcome and error, and takes a
  `fire_claim` per job so two runs of one job cannot overlap. The Collection job
  additionally holds its own run-ledger lock (exit codes 10/11/12, never steal a lock).
- CI on `main` is green in all four repositories.

## Known limits

- The three module jobs have proven executions and delivery, but their first
  *scheduled* fires (02:00 Visualization, 07:40 Collection, 08:10 Analysis EET) fall
  after this pass. The umbrella job reads #171 and reports anything that fails to fire,
  so the check does not depend on someone remembering.
- Laskin's remaining LaclauGPT entries are inert and stay in place by design (pipeline worker,
  two operational exceptions, one continuous archiver, three disabled pointers); the two
  duplicate report entries were removed on 2026-12-08. See *Legacy job disposition*.
- After both research-assistant migration PRs merge, confirm that remaining alias
  callers resolve the umbrella reference and that no duplicate job exists.
- Keep the Collection #629 independent scientific/technical execution guarantees until an
  operator verifies equivalent failure isolation or Tomi approves the split explicitly.

## Host acceptance checklist (authorized NooPunk operator)

- [x] Reviewed `main` revision per job: all four jobs read the repository skill bound on
  the job, and the module clones were fast-forwarded to `main` in the second pass. Rollback
  copies stay in private runtime storage.
- [x] Scheduler timezone (Europe/Helsinki), working directory per repository, private logs,
  per-execution status and error, `fire_claim` overlap guard and delivery outcome confirmed
  from the scheduler's own records. Sensitive operational details stay private.
- [x] A run per job with its delivery outcome: umbrella **scheduled** fire 2026-12-07 18:00 →
  completed 18:06, delivered; Analysis, Visualization and Collection completed and delivered
  the same day. Failure handling: `failure_streak` 0; the retired Analysis job is the only
  entry with a recorded error streak, and it is disabled.
- [ ] Collection #629 reconciliation: the single deployed entry point
  (`noopunk-daily-collection`) matches it, but the skill text still describes two jobs until
  PR #655 merges. Merge #655, then delete #629's split from the skill.
- [x] Legacy aliases: all remain thin pointers with the canonical skill as the only source of
  guidance; the duplicate NooPunk Analysis job is disabled; Laskin's inert entries have a
  documented removal plan. Continuous workers, CI and script-only monitors untouched.
- [x] Residual verification moved to a follow-up issue (first *scheduled* fires of the three
  module jobs, and Laskin cleanup when that profile is next used), so this issue can close.
