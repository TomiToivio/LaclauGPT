# Agent skills and daily jobs

Umbrella inventory for [issue #171](https://github.com/TomiToivio/LaclauGPT/issues/171).
Status: **partial, 2026-12-07** — canonical skills are registered and four daily
jobs are installed on the agent host; first scheduled runs and the legacy-skill
audit are still pending. Host paths, job identifiers and credentials stay in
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

**Follow-up:** once #172, #754 and #426 are merged, replace the three full copies
with pointer entry points (same pattern as Collection) so the profile cannot
drift from `main`.

## Legacy skills and aliases

| Repository | Skill | Disposition |
|---|---|---|
| LaclauGPT | `laclaugpt-daily-report` | Thin alias → `laclaugpt/SKILL.md` + `references/daily-report.md` (#172) |
| LaclauGPT | `cross-module-contracts` | Retained: referred to by the canonical skills as the contract verifier |
| LaclauGPT | `hermes-operations`, `hermes-cron`, `hermes-ai26-operations` | Retained specialized operational guidance; audit pending |
| Data-Collection | `cyborg-anthropologist` | Compatibility alias → canonical Collection skill |
| Data-Analysis | `ai26-agent-transport`, `multimodal-social-semiotics` | Retained specialized skills; audit pending |
| Data-Analysis | `ai26-discourse-analyst`, `discourse-analyst` | Legacy scientific skills; audit pending |
| Data-Visualization | `ai26-research-assistant` | Legacy; audit pending |

Nothing was deleted. Skills marked "audit pending" may still duplicate parts of
the canonical skills; each needs a merge-or-alias decision before removal.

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
- Deployment smoke runs were fired for the Analysis and Visualization jobs to
  prove skill loading; their one-line outcomes are reported on #171.
- First scheduled runs: umbrella 2026-12-07 18:00; module jobs 2026-12-08
  07:40 / 08:10 / 08:20 EET.
- Overlap prevention: each job has its own session and schedule; the Collection
  job keeps its existing run-ledger lock.

## Known limits

- No host-side change was made on Laskin; these jobs run on the NooPunk host only.
- First scheduled runs have not happened yet, so failure handling and real
  delivery are unverified until then.
- The legacy-skill audit is incomplete; see the table above.
