# Agent skills and daily jobs

Umbrella inventory for [issue #171](https://github.com/TomiToivio/LaclauGPT/issues/171).
Status: **partial, 2026-12-07** — canonical skills are registered and four daily
jobs are installed on NooPunk; first scheduled runs and the legacy-skill audit
are still pending.

## Canonical skills

| Repository | Canonical skill | Daily job | Job ID | Schedule (EET) |
|---|---|---|---|---|
| LaclauGPT | `skills/laclaugpt/SKILL.md` | `laclaugpt-daily` | `5ea155a6b326` | 18:00 |
| LaclauGPT-Data-Collection | `skills/laclaugpt-data-collection/SKILL.md` | `noopunk-daily-collection` | `39df64587e60` | 07:40 |
| LaclauGPT-Data-Analysis | `skills/laclaugpt-data-analysis/SKILL.md` | `laclaugpt-analysis-daily` | `4cf3780bd2fa` | 08:10 |
| LaclauGPT-Data-Visualization | `skills/laclaugpt-data-visualization/SKILL.md` | `laclaugpt-visualization-daily` | `84e13bb28601` | 08:20 |

All four run on NooPunk (Europe/Helsinki) under the existing Hermes scheduler.
Each job loads its repository skill, reads that repository's `AGENTS.md`, and
works inside the repository checkout. Continuous collectors, systemd services,
CI and script-only infrastructure monitors are separate from these jobs.

## Skill registration (host side)

Hermes loads skills from the profile tree, so each canonical skill is registered
under `~/.hermes/skills/research/<name>/SKILL.md`:

- `laclaugpt` — pointer entry point in preparation; currently a pinned copy of
  the fixed skill plus `references/daily-report.md`.
- `laclaugpt-data-collection` — pointer entry point that names the repository
  skill as authoritative (no duplicated guidance).
- `laclaugpt-data-analysis` — pinned copy of the repository skill from PR #754.
- `laclaugpt-data-visualization` — pinned copy of the repository skill from PR #426.

**Follow-up:** once #172, #754 and #426 are merged, replace the three pinned
copies with pointer entry points (same pattern as Collection) so the profiles
cannot drift from `main`.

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

These are script-only (`no_agent`) monitors and stay separate, as #171 permits
for operational reliability:

- `fleet-health-daily` (`ad2dee57b545`) — 07:30, `fleet_health_daily.py`.
- `fi27-collection-health` (`eed043943cdb`) — 06:15, `fi27_collection_health.sh`.

Unrelated personal jobs (`paper-ledger-sync-107`, `noosfaari-writing-daily-check`,
`paper-interlocutor-noopunk-1600`, `roihu-firecrest-ready`) are unchanged.

## Verification

- `hermes skills list` shows `laclaugpt`, `laclaugpt-data-collection`,
  `laclaugpt-data-analysis` and `laclaugpt-data-visualization` as enabled local skills.
- Job IDs and next-run times above were returned by the scheduler at creation.
- Deployment smoke runs were fired for the Analysis and Visualization jobs to
  prove skill loading; their one-line outcomes are reported on #171.
- First scheduled runs: umbrella 2026-12-07 18:00; module jobs 2026-12-08
  07:40 / 08:10 / 08:20 EET.
- Overlap prevention: each job has its own session and schedule; the Collection
  job keeps its existing run-ledger lock. No two jobs share a workdir at the same time.

## Known limits

- No host-side change was made on Laskin; these jobs run on NooPunk only.
- First scheduled runs have not happened yet, so failure handling and real
  delivery are unverified until then.
- The legacy-skill audit is incomplete; see the table above.
