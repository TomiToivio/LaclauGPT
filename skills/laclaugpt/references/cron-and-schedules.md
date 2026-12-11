<!-- Reference document for the canonical `laclaugpt` skill (issue #171).
     Read it when the task needs user-approved recurring cron/systemd/Slurm/agent jobs and their narrow standing authority.
     It was `skills/hermes-cron/SKILL.md`, which carried no YAML frontmatter and therefore
     could not be registered as a skill: nothing could load it. The content is unchanged. -->

**Publication policy (2026-12-08, #210):** Four distinct Tomi-owned manuscripts are listed in [the publication plan](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/PUBLICATION_PLAN.md). Only the AI26 project plan is due 31 December 2026; the other three deadlines are TBD. These manuscripts are not numbered publication phases or software milestones. Archived phase-labelled material remains historical. Software evolves continuously within the existing core and optional Stage 3 boundaries.

**TOMI-LOCKED manuscripts:** All four drafts in the [publication plan](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/PUBLICATION_PLAN.md) are read-only for agents on every branch. Tomi alone writes them. Submit evidence-backed proposals separately in `research/drafts/`; never merge proposals into manuscripts without explicit authorization.

# Hermes cron and scheduled-operations skill

Use this skill only for a user-approved scheduled Hermes run. It defines how cron/systemd/Slurm/agent schedules translate into authority and safe execution.

## Principle

A schedule is a narrow standing instruction, not general autonomy. Perform only the named tasks, against the named repositories/installations, with the named mutation permissions.

## Required private schedule fields

Keep real schedules and host details outside public repositories, preferably under `$LACLAUGPT_PRIVATE_ROOT/hermes/`. Each scheduled task should record:

- `name`;
- `cadence` and timezone;
- `task` / exact allowed actions;
- repositories/installations in scope;
- `allow_public_writes`;
- `allow_issue_work`;
- `allow_restart`;
- `allow_repair`;
- output/report destination;
- timeout;
- lock name/path to prevent overlapping mutation runs.

Do not infer a permission that is absent or false.

### LaclauGPT umbrella daily job (#177)

The single umbrella job `laclaugpt-daily` runs daily at 18:00 Europe/Helsinki on
NooPunk. It loads `laclaugpt`, reads #177 and #149, writes the public
`docs/reports/YYYY-MM-DD.md` without overwriting module sections, keeps private
diagnostics under the private root, and sends the public-safe summary to Telegram and
`tomi.toivio@helsinki.fi`.

- One umbrella job only. The component Collection, Analysis and Visualization jobs
  are separate and remain.
- Use a run ID and a non-overlapping execution window; a second umbrella report for the
  same date is a failure, not redundancy.
- A manual run and the first scheduled run must both be verified, including report
  commit, Telegram delivery and email delivery.
- If a channel is unavailable, report the exact failed channel and leave the other
  channel working; never claim both succeeded. Do not create a replacement job as a
  workaround.

## Standard jobs

### Repository watch

Read the four public repositories, recent commits, open issues/PRs, CI and review state. If `allow_issue_work` is false, stop at diagnosis/reporting. If true, work only on concrete in-scope issues and use the owning repository's agent instructions/tests.

### Installation watch

Run `python tools/hermes/private_root.py check`, then use `tools/hermes/installation_health.py <name>` for check-only operation. Use `--repair` only when both the schedule and private installation manifest authorize repair/restart. Validate after any mutation.

### Daily report

Load `skills/laclaugpt/SKILL.md` and follow `skills/laclaugpt/references/daily-report.md` directly. `skills/laclaugpt-daily-report/SKILL.md` is a compatibility alias only and must not be used to register another job. The schedule authorizes updating the day's public report and explicitly allowed public source-summary files, nothing broader.

## Concurrency and failure

Use an OS-level lock or scheduler mechanism so the same scheduled mutating job cannot overlap itself. On timeout, unclear authority, dirty working tree before a destructive operation, unsafe private-root state, or failed validation, stop and leave diagnostics private. Do not compensate for a failed command with increasingly broad repairs.

## Cron environment

Cron often has a minimal environment. Explicitly set required `PATH`, project virtualenv/tool paths, `LACLAUGPT_PRIVATE_ROOT`, and other non-secret selectors through protected private configuration. Never publish a real crontab containing usernames, host paths, tokens, private endpoints or environment secrets.

## Public reporting

Scheduled diagnostics are private by default. Publish only sanitized, research-safe conclusions explicitly required by the job, such as the daily report or a user-authorized GitHub issue/comment.