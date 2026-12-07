# Agent skills and daily jobs

Umbrella inventory for [issue #171](https://github.com/TomiToivio/LaclauGPT/issues/171).
Status: **partial, 2026-12-07** — canonical skills are registered and four daily
jobs are installed on the agent host; manual Analysis and Visualization runs succeeded according to host-agent reports; first scheduled runs and host registration migration remain pending. Host paths, job identifiers and credentials stay in
private runtime storage, not in this repository.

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
in the profile's skill directory:

- `laclaugpt` — canonical skill plus its `references/daily-report.md`.
- `laclaugpt-data-collection` — pointer entry point that names the repository
  skill as authoritative (no duplicated guidance).
- `laclaugpt-data-analysis` — registered from the repository skill in PR #754.
- `laclaugpt-data-visualization` — registered from the repository skill in PR #426.

**Follow-up:** umbrella #172 and Analysis #754 are merged; Visualization #426 and Collection #649 await review as of this audit. Have the authorized NooPunk operator replace the full copies with validated repository-local pointer entry points after the corresponding PRs merge. Read the actual checked-out revision, never silently pull or deploy unreviewed changes. Verify pointer resolution from the actual Hermes runtime, including legacy callers, before retiring copies.

## Legacy skills and aliases

| Repository | Skill | Disposition |
|---|---|---|
| LaclauGPT | `laclaugpt-daily-report` | Thin alias → `laclaugpt/SKILL.md` + `references/daily-report.md` (#172) |
| LaclauGPT | `cross-module-contracts` | Compatibility alias → canonical cross-module contract conformance mode (this PR) |
| LaclauGPT | `hermes-operations`, `hermes-cron`, `hermes-ai26-operations` | Compatibility aliases → canonical authorized operations, scheduled execution, and bounded AI26 verification modes (this PR) |
| Data-Collection | `cyborg-anthropologist` | Compatibility alias → canonical Collection skill |
| Data-Analysis | `ai26-agent-transport`, `multimodal-social-semiotics` | Compatibility aliases → canonical Analysis modes (verified on main) |
| Data-Analysis | `ai26-discourse-analyst`, `discourse-analyst` | Compatibility aliases → canonical Analysis modes (verified on main) |
| Data-Visualization | `ai26-research-assistant` | Compatibility alias → canonical Visualization interactive Cyborg Theorist mode (PR #426) |

Nothing was deleted. Keep alias IDs until code/config callers, registered roles and host pointers have been inventoried and exercised; remove only after no live caller uses an ID, with a reversible operator-approved migration. Do not separately schedule any alias.

## Operational exceptions (not daily agent jobs)

These are script-only monitors and stay separate, as #171 permits for operational
reliability:

- `fleet-health-daily` — 07:30, infrastructure health script.
- `fi27-collection-health` — 06:15, FI27 collection health script.

Unrelated personal jobs (`paper-ledger-sync-107`, `noosfaari-writing-daily-check`,
`paper-interlocutor-noopunk-1600`, `roihu-firecrest-ready`) are unchanged.

## Verification

- The profile lists `laclaugpt`, `laclaugpt-data-collection`,
  `laclaugpt-data-analysis` and `laclaugpt-data-visualization` as enabled local skills.
- Job schedules above were confirmed from the scheduler after creation.
- NooPunk agent reported successful manual end-to-end runs for Analysis and Visualization on #171 (Analysis delivered to Telegram; Visualization completed its audit). These are reported host observations, not independent verification from GitHub.
- First scheduled runs: umbrella 2026-12-07 18:00; module jobs 2026-12-08
  07:40 / 08:10 / 08:20 EET.
- Overlap prevention: each job has its own session and schedule; the Collection
  job keeps its existing run-ledger lock.

## Known limits

- No host-side change was made on Laskin; these jobs run on the NooPunk host only.
- First scheduled runs have not happened yet, so failure handling and real
  delivery are unverified until then.
- Repository-level legacy mapping is complete for the listed skills, but runtime registrations and callers have not been independently verified.


## Collection scheduling exception and migration decision

Collection #629 explicitly requires independently scheduled scientific reporting and technical maintenance, separate locks and bounded budgets. The reported NooPunk scheduler currently lists one Collection agent job, plus separate non-agent health scripts. Do not infer the two required tasks are both executed or independently isolated from that listing. Recommend one daily agent entrypoint with independently bounded tasks, separate locks/ledgers and failure isolation only after Tomi approves replacing the explicitly separate schedules and the operator demonstrates independent retries, reporting and recovery. Until then preserve #629's safety requirements; retain or restore the independently scheduled tasks if one entrypoint cannot satisfy them. No additional job is created by this documentation change.

## Host acceptance checklist (authorized NooPunk operator)

- [ ] Record reviewed main revision and pointer resolution for each job and legacy caller; preserve rollback copy outside public Git.
- [ ] Confirm actual scheduler IDs, timezone, working directory, private logs, locks, timeout and retry ledger; keep operational details private.
- [ ] Demonstrate one manual and one scheduled run per job; verify reports/delivery and independent errors, duplicate prevention, lock contention and timeout recovery. Record redacted outcome and date, not sensitive logs.
- [ ] Reconcile Collection #629 with the proposed single entrypoint; record owner decision and tests before retiring a schedule.
- [ ] Retire duplicated schedules or aliases only after caller migration and operator verification. Continuous workers, CI and script-only monitors are unaffected.
- [ ] Keep #171 open until the host acceptance evidence and all reviewed PRs are complete.
