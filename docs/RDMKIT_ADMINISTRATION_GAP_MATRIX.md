---
document: docs/RDMKIT_ADMINISTRATION_GAP_MATRIX.md
status: research assessment — no implementation
issue: "#267"
sources:
  - https://rdmkit.elixir-europe.org/data_life_cycle
  - https://rdmkit.elixir-europe.org/planning
accessed: 2026-12-09
owner: Tomi Toivio
related: "docs/RDMKIT_LIFECYCLE_ASSESSMENT.md, docs/DATA_LIFECYCLE.md, docs/ACDT_RESEARCH_STEWARDSHIP.md, #240, #244, #247, #259"
---

# Administration and deployment parity against the RDMkit lifecycle

Assessment for #267. The question is not what the lifecycle requires — that is already answered in
`docs/RDMKIT_LIFECYCLE_ASSESSMENT.md` and `docs/DATA_LIFECYCLE.md` — but **which administrative
capabilities the current installation actually has, who may exercise them, and what a lifecycle workflow
test would have to prove.** This document is a gap matrix and a permissions matrix, not a redesign.

Read of the two RDMkit pages on 9 December 2026. **Stage names verified verbatim**: *Plan, Collect,
Process, Analyse, Preserve, Share, Reuse* (seven stages). **Roles verified verbatim**: *Data Steward,
Policy maker, Principal Investigator (PI), Researcher, Research Software Engineer, Trainer*. The task list
under "Your tasks" is 26 items (Compliance monitoring, Costs of data management, Creating a data-flow
diagram, Data analysis, Data brokering, Data deletion, Data discoverability, Data interlinking, Data
management coordination, Data management plan, Data organisation, Data security, Data sensitivity, Data
provenance, Data publication, Data quality, Data storage, Data transfer, Documentation and metadata,
Ethical aspects, Existing data, GDPR compliance, Identifiers, Licensing, Machine actionability, Tool
assembly).

RDMkit is life-sciences guidance, not a compliance standard. Adapting it is not a claim of compliance.

## 1. Where our lifecycle documentation already stands

`docs/DATA_LIFECYCLE.md` maps the seven stages and adds two of its own — **REVIEW / ADJUDICATE** between
Analyse and Preserve, and **DELETE / DISPOSE** after Reuse. Both additions are legitimate for social-data
work and both are *documented only*: nothing enforces them, and there is no administrative surface that
would tell an operator whether a project has been through them.

`docs/ACDT_RESEARCH_STEWARDSHIP.md` already assigns a role per stage (Research lead and steward, Collection
operator, Researcher and Analysis, Steward, Steward and accountable release authority). That table is the
right skeleton for §3 below; what it lacks is the mapping from role to *permission*.

## 2. Administrative capability gap matrix

Columns: **Docs** = written policy exists; **CLI** = a command exists; **UI** = a dashboard surface exists;
**Test** = an automated check exists. Evidence paths are in the last column.

| Capability | Stage | Docs | CLI | UI | Test | Evidence / gap |
|---|---|---|---|---|---|---|
| DMP per project (purpose, sampling, lawful basis, roles, storage, retention) | Plan | partial | no | no | no | `ACDT_RESEARCH_STEWARDSHIP.md` names the fields; no machine-readable DMP object, no template, no per-project record |
| Project configuration (name, scope, source inventory, owners) | Plan | yes | yes | partial | partial | `LaclauGPT-Data-Collection/src/laclaugpt_data_collection/config_cli.py`, `config.py`; dashboard reads config but does not edit it |
| Source / session controls (what may be collected, when) | Collect | yes | yes | partial | partial | `capture_server.py` `/status`, `/tour`; `ai26_source_frame.py`; no session object (see #264) |
| Collection provenance manifest | Collect | yes | yes | no | yes | `capture_payload()`, canonical `provenance`; `scripts/verify_mongodb_source_contract.py` |
| Worker / job health | Collect, Analyse | yes | yes | partial | yes | `ai26_stage_watchdog.py`, `scripts/ai26_stage_watchdog.py`, `scripts/december_release_status.py`, `deploy/*.service.example` |
| Data quality checks (counts, schema, contract) | Process | yes | yes | no | yes | `tools/ai26_output_audit.py`, `tools/ai26_corpus_diagnostics.py`, `tools/verify_contracts.py`, `corpus_audit.py` |
| Versioned review / editing | Analyse | yes | partial | partial | partial | `ValidationStatus`, `HumanReview`, `tools/ai26_review_delta.py`, `tools/ai26_review_export_audit.py`; no adjudication workflow |
| Codebook provenance and locking | Analyse | yes | yes | no | yes | `codebooks.py` (`entries_fingerprint`, `codebook_layer_snapshot`), `scripts/verify_codebooks.py` |
| Backup and restore | Preserve | yes | yes | no | partial | `LaclauGPT-Private/scripts/run_backup.sh`, `backup/laclaugpt_backup.py`, `docs/issue-91-backup-runbook.md`; restore drilled manually |
| Retention and deletion | Preserve, Delete | yes | no | no | no | `DATA_LIFECYCLE.md` §9 describes the workflow; no retention field, no expiry sweep, no deletion record |
| Controlled publication / public snapshot | Share | yes | partial | partial | yes | `DATA_PUBLICATION_POLICY.md`, `surface_policy.py`, `admin_profile.py`, `deploy/laclaugpt-visualization-public-demo.service.example` |
| Reuse metadata (version, citation, licence) | Reuse | yes | partial | no | partial | `CITATION.cff`, `README`, schema versions; no export manifest |
| Role mapping and permissions | cross-cutting | partial | no | no | no | **this document** (§3) is the first explicit matrix |
| CLI/UI parity | cross-cutting | partial | — | — | no | no test asserts that a CLI action and its UI equivalent produce the same state |

Nothing in this table is a new feature request by itself: most rows already have an owner issue
(#240 operational sprint, #244 stewardship, #247 research practice, #259 external tools, #160/#163
ontology increment, Data-Analysis #833 political-science strategy). The point of the matrix is that
**permissions and retention are the two rows with no implementation at all**, and that **parity is asserted
nowhere**.

## 3. Permissions matrix

Four personas, deny-by-default, with the rule that a public surface is a *separate deployment*, not a mode
of the private one.

| Asset | Public snapshot | Researcher | Reviewer / editor | Admin |
|---|---|---|---|---|
| Canonical records (raw) | ✗ | ✓ read own project | ✓ read | ✓ read |
| Media / attachments | ✗ (only pre-approved derivatives) | ✓ | ✓ | ✓ |
| Exports | ✗ | ✓ own project | ✓ | ✓ |
| Codebooks | ✓ (published versions only) | ✓ read | ✓ edit via review | ✓ write, lock |
| Annotation / review state | ✗ | ✓ own proposals | ✓ accept / reject / adjudicate | ✓ |
| Project configuration | ✗ | ✓ read | ✓ read | ✓ write |
| Source inventory / allowlists | ✗ | ✗ | ✗ | ✓ write |
| Job and worker control | ✗ | ✗ | ✗ (status only) | ✓ |
| Backups / restore points | ✗ | ✗ | ✗ | ✓ |
| Audit log | ✗ | ✗ | ✓ own actions | ✓ all |
| Retention / deletion | ✗ | ✗ | ✗ | ✓ |

Two rules make this enforceable rather than aspirational:

1. **The public snapshot is a different process with a different settings file and read-only credentials**
   (or a materialised export). It must not be the private app with a flag flipped; that is the failure mode
   `surface_policy.py` and `admin_profile.py` exist to prevent, and the tests must prove it from outside.
2. **Every privileged action is recorded with actor, target, before/after and time.** Without that, the
   reviewer column is a claim, not a control.

## 4. Non-Docker deployment parity

Existing native mechanisms, all verified in the repositories:

| Concern | Mechanism | Evidence |
|---|---|---|
| Process supervision | systemd user/service units per deployment profile | `LaclauGPT-Data-Visualization/deploy/*.service.example` (ai26 demo, public demo, ep24 researcher, merge lab, laskin, pouta) |
| Scheduled jobs | cron and systemd timers | `deploy/laskin-served-drift.timer.example`, `LaclauGPT-Private/scripts/install_backup_cron.sh` |
| Batch analysis | Slurm on CSC hosts | collection/analysis runners referenced in `docs/DEPLOYMENT_PROFILES.md` |
| Environment | per-host venv, pinned lockfiles | `deploy/ai26-demo-linux-py312.lock`, `ai26-demo-pyproject.sha256` |
| Preflight / drift detection | scripts that assert the served state matches the checkout | `deploy/preflight-*.py|sh`, `deploy/served_state.py`, `deploy/report-served-state.py` |
| Reverse proxy / TLS | host-level (nginx/Caddy), not in the repos | not documented in-repo — **gap** |

Parity between CLI and UI must be achieved the way ACDT#1 requires: both call the same service functions,
never a separate code path. The concrete test is behavioural, not architectural: perform the action through
the CLI, then assert the state change through the UI's read model (and the reverse), on synthetic fixtures.

## 5. Prioritised small enhancements

Ordered by (defensible now) × (small):

| # | Enhancement | Why now | Size |
|---|---|---|---|
| 1 | Retention/expiry fields on projects and datasets (`retain_until`, `deletion_reason`, `deleted_at`) plus a documented sweep | the only lifecycle stage with no implementation; a data-protection commitment already in `DATA_LIFECYCLE.md` | S |
| 2 | Permissions matrix as an executable test (negative access tests first) | proves the public/private split instead of asserting it | S |
| 3 | Project DMP record (Markdown + YAML front matter, validated) generated from a template, stored with the project | Plan stage currently lives in a document nobody fills in | S |
| 4 | Audit log for privileged actions (append-only, project-scoped) | prerequisite for every reviewer/admin claim | M |
| 5 | CLI/UI parity test harness (one action, two interfaces) | protects future work from drifting into two code paths | M |
| 6 | Export manifest (schema version, record counts, hashes, licence, citation) on every export | Reuse stage; also fixes a real reproducibility gap | S |

Items 1, 2 and 6 do not touch the locked scientific cores and do not require new services. Item 4 needs a
storage decision (Mongo collection vs append-only file per project) and therefore needs Tomi's approval.

## 6. Lifecycle workflow test plan

Synthetic fixture project (`dmp-test`), no restricted data:

| Test | Method | Assertion |
|---|---|---|
| Plan → Collect | create project with DMP; start a capture session | session refuses to start without an approved DMP record |
| Collect → Process | ingest 100 synthetic records; run a processing action | provenance and transformation versions recorded |
| Process → Analyse | run a strategy dry-run | no write; result envelope `PROVISIONAL` |
| Analyse → Review | accept 10 proposals, reject 2 | state changes recorded with reviewer identity and timestamp |
| Review → Preserve | create export; run backup dry-run | export manifest produced; backup includes it |
| Preserve → Share | publish a snapshot | only approved fields appear; no private endpoints reachable |
| Share → Reuse | import own export into a fresh project | identical counts and hashes; citation block present |
| Retention | set `retain_until` in the past | sweep reports the project, does not silently delete; deletion requires explicit confirm and writes a record |
| **Negative access** | request every private asset as the public snapshot | 403/404 for records, media, exports, config, jobs, backups, audit |
| **Negative role** | researcher attempts admin action (allowlist edit, job control) | refused, attempt logged |
| **Parity** | same action via CLI and UI | identical resulting state and identical audit entries |

The negative assertions carry more weight than the positive ones: a lifecycle workflow that works while
leaking is worse than one that fails loudly.

## 7. What must not happen

- This is not permission to expand #240 into a redesign; every item above is small, independently
  deployable and reversible.
- No new service (no container runtime, no message broker, no additional database engine) may be introduced
  to satisfy a row in §2.
- The public snapshot must never gain a "hidden but present" route to the private backend. Any proposal that
  connects the two is rejected by default.

## 8. Proposed incremental tickets

| # | Ticket | Size | Blocked by |
|---|---|---|---|
| A | Retention fields + documented sweep (no automatic deletion) | S | — |
| B | Negative access test suite for the public demo surface | S | — |
| C | Project DMP template + validator + storage location | S | — |
| D | Audit log for privileged actions (decision on storage needed) | M | Tomi's approval |
| E | CLI/UI parity harness with one worked action | M | — |
| F | Export manifest on every export | S | — |

## 9. What this document does not claim

- No administrative surface was exercised; every "UI" column entry is a reading of source code
  (`surface_policy.py`, `admin_profile.py`, `page_index.py`) and of the deploy units, not a session against a
  running dashboard.
- RDMkit stage, role and task names are quoted as displayed on 9 December 2026; RDMkit is living
  documentation and the names can change.
- The permissions matrix is a proposal for Tomi to approve, not a description of current enforcement.
---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT. The tickets proposed here are proposals and require
human approval of scope before any implementation.
