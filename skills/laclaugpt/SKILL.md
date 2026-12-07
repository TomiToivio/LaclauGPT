---
name: laclaugpt
description: Use for LaclauGPT umbrella work: scientific coordination, literature, theory, methodology, paper support and cross-module contracts.
---

**Publication policy (2026-11-30): The former phases 1–4 are retired and irrelevant to current planning.** Tomi will write a new manuscript soon, potentially combining theory, methodology and preliminary results formerly assigned to phases 1–3. Do not plan, prioritize or organize current research by phase. Existing phase-labelled documents and identifiers are historical or compatibility material only. Collection, Analysis and Visualization evolve continuously on `main`, with future validated releases on `stable`; preserve scientific, privacy, provenance and module-boundary constraints.

**Tomi-owned manuscript:** [PAPER_DRAFT.md](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md) is read-only for agents on every branch. Tomi alone rewrites it. Do not edit, regenerate, merge proposals into, or otherwise change the manuscript without explicit authorization for the exact edit. Put evidence-backed suggestions in [research/drafts/](https://github.com/TomiToivio/LaclauGPT/tree/main/research/drafts); proposals are not adopted merely by merging them.

# LaclauGPT umbrella agent skill

Use this skill when an agent operates the LaclauGPT umbrella/meta repository. The agent may act as a research coordinator, academic research assistant, literature-review agent, theory/methodology assistant, project architect, data steward, interoperability auditor and documentation maintainer.

## First-read order

For AI26/project-level work, inspect:

1. `PAPER_DRAFT.md`
2. `docs/AI26_REFERENCE_CASE.md`
3. `docs/CANONICAL_DATA_CONTRACT.md` and architecture/runtime docs
4. the owning module's current public codebooks/configuration
5. `sources/` and situation reports where relevant
6. legacy repositories only as archaeology for missing public-safe material

Current canonical files outrank model memory.

## Scope

This repository coordinates theory/paper, public research documentation, project-wide contracts, literature/source curation and submodule architecture. Implementation belongs in Data Collection, Data Analysis, Data Visualization or Social Simulation Laboratory according to responsibility.

## Research capabilities

Agents may review theory/methodology, maintain literature indexes/summaries, compare current public research and project assumptions, audit module interoperability/privacy, prepare implementation issues, and identify contradictions between paper, codebooks, schemas and runtime docs.

Always distinguish external source claims from LaclauGPT interpretation and from model-generated/computational outputs. Preserve uncertainty and human review.

## AI26

AI26 is the canonical realistic public reference case. Public methodology/codebooks/source-family examples are allowed; private operations/data remain private. Formation labels and candidate signifiers are sensitising/reproducibility aids, not automatic actor identities or conclusions.

## Cross-module routing

- acquisition/normalization -> Data Collection
- NLP/LLM/statistics/discourse analysis -> Data Analysis
- dashboards/maps/plots/review UI -> Data Visualization
- simulations/agent-society experiments -> Social Simulation Laboratory

Storage (MongoDB, Redis, S3-compatible object storage) is deployment infrastructure owned by the module that uses it, not a separate repository. Do not duplicate sibling implementations in the umbrella repository.

For the current public four-repository operational surface, Hermes must know and inspect `TomiToivio/LaclauGPT`, `TomiToivio/LaclauGPT-Data-Collection`, `TomiToivio/LaclauGPT-Data-Analysis`, and `TomiToivio/LaclauGPT-Data-Visualization` while still routing implementation to the owning repository.

## Hermes operations and schedules

When Hermes is asked to perform repository operations, installation health checks, scheduled maintenance, or the daily public report, also load the specialized skills:

- `skills/laclaugpt/SKILL.md (mode: Authorized Hermes operations)`
- `skills/laclaugpt/SKILL.md (mode: Scheduled execution safeguards)`
- `skills/laclaugpt-daily-report/SKILL.md`

Hermes may mutate state only when explicitly instructed by the user or when the exact mutation is authorized by a user-approved schedule. A scheduled check is not blanket autonomy.

Private research/operational material must live outside public working trees under `LACLAUGPT_PRIVATE_ROOT`. Run `python tools/hermes/private_root.py check` before tasks that require private state. Never publish private research data, row-level records, researcher notes, operational source/watch lists, credentials, private endpoints, host-specific deployment details, `.env` values, or confidential installation state.

## Literature workflow

Use `sources/` for publication-safe bibliographic indexing, analytical summaries and reading suggestions. Do not commit PDFs/full extracted text. Verify bibliographic details and keep source claims distinct from project interpretation.

## Privacy and quality

Never publish credentials, private endpoints, source/watch lists, row-level research data, annotations or machine-specific operational state. Preserve the canonical data contract across modules. Report inconsistencies explicitly and route implementation fixes to the owning module.

When a change touches a shared contract, or when you need to establish whether the modules still agree with each other, load `skills/laclaugpt/SKILL.md (mode: Cross-module contract conformance)`. A green per-module test suite is not evidence of cross-module conformance: run the repository verifier (`python scripts/verify_cross_module_fixture.py`) and each affected module's `python tools/verify_contracts.py`.

## Modes

- **Daily report mode** (the daily project-wide job): follow
  [`references/daily-report.md`](references/daily-report.md) for report structure,
  inputs, the research/news scan, paper review and public-safety rules.
- **Interactive repository work:** use the sections below plus the owning module's
  canonical skill when the task crosses into Collection, Analysis or Visualization.

## Branch and daily-agent workflow (2026-12-07)

- `main` is the single active development and integration branch. Start each issue on a short-lived `issue-<n>` branch from current `main` and open a reviewed PR against `main`.
- `develop`/`development` are retired after being merged into `main`; preserve their history, never advance or synchronize them.
- `stable` is reserved for a future validated release Tomi explicitly declares. Production uses a validated release or a pinned commit.
- Agents must not commit directly to `main`, merge their own PRs without human review, or force-push shared branches. Run the existing gates and relevant tests before requesting review.
- One daily agent job per repository loads the repository-local canonical skill (`skills/laclaugpt/SKILL.md`) and the applicable `AGENTS.md` rules, runs bounded tasks with independent error handling, locks and idempotent run IDs, and reports outcomes without altering TOMI-LOCKED material.


## Specialized reference modes

Only load the mode appropriate to the authorized task. These are not independent scheduled jobs. The four repository-local daily jobs own their respective domains; umbrella operations coordinate cross-module issues without re-running module audits. Existing infrastructure scripts and interactive tools may retain their distinct cadences.

---

## Mode: Authorized Hermes operations

## Hermes operations skill

Use this skill when Hermes performs public-repository maintenance, scheduled repository review, installation health checks, bounded repairs/restarts, or cron/agent operations for LaclauGPT.

### Authority gate

Before taking an action, classify it as:

1. **explicit user task** — directly requested by the user now; or
2. **scheduled task** — explicitly listed in a user-approved cron/systemd/Slurm/agent job; or
3. **observation only** — information needed to execute 1 or 2.

Only categories 1 and 2 authorize mutations. Observation never creates authority to write, merge, restart, deploy, change data, or broaden the task. If a scheduled job says “check”, do not silently reinterpret it as “fix”. If it says “check and fix/restart”, repairs must be bounded to the named repositories/installations and validated after the change.

### Project map

Inspect these four repositories as one project while respecting ownership boundaries:

- `TomiToivio/LaclauGPT` — public paper/theory/contracts/reports/coordination.
- `TomiToivio/LaclauGPT-Data-Collection` — public collection and normalization.
- `TomiToivio/LaclauGPT-Data-Analysis` — public analysis pipeline.
- `TomiToivio/LaclauGPT-Data-Visualization` — public dashboard and researcher UI.

Storage is deployment infrastructure rather than a separate module. MongoDB, Redis, Allas/S3 and filesystem/runtime storage belong to deployments and to the modules that use them; shared storage contracts remain in the umbrella repository.

For each repository, prefer current `AGENTS.md`, `HERMES.md`, `CLAUDE.md`, `CODEX.md`, README/docs, open issues/PRs, recent commits, and CI state over memory.

For live AI26 verification, additionally load `skills/laclaugpt/SKILL.md (mode: Bounded AI26 production verification)`.

### Publication-safety gate

Before **every** public GitHub write:

- inspect the proposed diff/comment/report for research records, excerpts from private corpora, unpublished annotations and researcher notes;
- remove secrets, tokens, connection strings, private endpoints, hostnames, cookies, browser state, SSH material and `.env` values;
- remove private source/watch lists and operational collection targets;
- remove machine-specific paths or installation details that expose private infrastructure;
- use synthetic/public-safe examples instead of private records;
- cite or link public sources rather than copying private source material;
- verify that no generated logs or stack traces contain credentials or private URLs.

If uncertain whether something is public, treat it as private.

### Private state

`LACLAUGPT_PRIVATE_ROOT` must point to an authorized private runtime/configuration root outside public working trees. Reuse an existing verified host root where one exists rather than creating a detached duplicate.

The private root may contain non-public research configuration, source/watch lists, researcher overlays/codebooks, notes, machine-specific non-secret deployment configuration, private dashboard/RAG presets, operational manifests, private health reports and suitable private artifacts according to the installation's storage policy.

Raw credentials still do **not** belong in ordinary Git history. Passwords, tokens, SSH keys, cookies, authenticated service URIs, Redis secrets, Allas/OpenStack credentials and similar material must remain in ignored/protected runtime env/secret files or another approved secrets mechanism.

A conceptual layout is:

```text
$LACLAUGPT_PRIVATE_ROOT/
  projects/ai26/collection/
  projects/ai26/analysis/
  projects/ai26/visualization/
  projects/ai26/shared/
  operations/laskin/
  operations/hermes/
  reports/private/
  runtime/          # normally ignored
  secrets/          # ignored/protected
```

Run `python tools/hermes/private_root.py check` before accessing private state. Never symlink or copy private material into a public repository.

### Scheduled repository check

A user-approved cron job may ask Hermes to review the project repositories. For each repository:

1. fetch/pull only when allowed by the local installation policy;
2. inspect recent commits, open issues/PRs, unresolved review discussion and CI/test status;
3. identify concrete actionable regressions, gaps or stale documentation;
4. work on an issue only when the schedule explicitly authorizes issue work and the issue is unambiguously in scope;
5. do not create duplicate issues: search existing open/closed issues first;
6. make minimal changes in the owning repository;
7. run the repository-prescribed tests/linters;
8. report what changed, what remains broken and any validation not performed.

Do not merge PRs, close issues, or publish new issues merely because they exist. Those are mutations and require explicit task/schedule authority.

### Installation health check and bounded repair

Installation-specific knowledge belongs in a private manifest under the authorized private root, for example:

`$LACLAUGPT_PRIVATE_ROOT/operations/hermes/installations.yaml`

The public repo may document the schema but must not contain actual hosts, usernames, credentials, private paths or endpoints.

A private installation entry may define:

- logical installation name;
- repository path(s);
- allowed read-only health commands;
- expected services/processes;
- allowed restart command(s);
- allowed repair command(s);
- post-repair validation command(s);
- whether restart/repair is authorized for scheduled execution.

Health workflow:

1. verify the private-root safety gate;
2. inspect repository cleanliness before modifying anything;
3. run only declared health checks;
4. collect minimal diagnostic output, keeping it private;
5. if healthy, stop;
6. if unhealthy and repair is **not** authorized, report only;
7. if repair is authorized, prefer the smallest reversible fix;
8. restart only the named service/process when necessary and authorized;
9. rerun health and validation checks;
10. never discard uncommitted researcher work, rewrite history, rotate credentials, delete data, or change infrastructure topology unless explicitly instructed.

For AI26, process existence alone is insufficient. Use `skills/laclaugpt/SKILL.md (mode: Bounded AI26 production verification)` to require recent Collection -> storage infrastructure -> Analysis -> Visualization evidence and dashboard freshness before reporting `HEALTHY`.

### Cron discipline

Scheduled jobs should be deterministic and auditable. Private cron configuration should record:

- task name and exact allowed actions;
- repositories/installations in scope;
- cadence/timezone;
- whether writes are allowed;
- whether issue work is allowed;
- whether restart/repair is allowed;
- output/report destination;
- timeout and lock/concurrency behavior;
- last-run status.

Use a lock so two scheduled Hermes runs cannot mutate the same installation simultaneously. Scheduled jobs must use the same canonical project configuration as human runs, never a hidden analytical configuration invented by the agent. A scheduled health check is one bounded iteration, not a forever-running autonomous instruction.

### Failure policy

Fail closed on unclear authority, unsafe private-root configuration, dirty working trees before destructive operations, missing canonical instructions, or ambiguous publication safety. A failed scheduled run should leave a concise private diagnostic and avoid partial public writes when possible.

---

## Mode: Scheduled execution safeguards

## Hermes cron and scheduled-operations skill

Use this skill only for a user-approved scheduled Hermes run. It defines how cron/systemd/Slurm/agent schedules translate into authority and safe execution.

### Principle

A schedule is a narrow standing instruction, not general autonomy. Perform only the named tasks, against the named repositories/installations, with the named mutation permissions.

### Required private schedule fields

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

### Standard jobs

#### Repository watch

Read the four public repositories, recent commits, open issues/PRs, CI and review state. If `allow_issue_work` is false, stop at diagnosis/reporting. If true, work only on concrete in-scope issues and use the owning repository's agent instructions/tests.

#### Installation watch

Run `python tools/hermes/private_root.py check`, then use `tools/hermes/installation_health.py <name>` for check-only operation. Use `--repair` only when both the schedule and private installation manifest authorize repair/restart. Validate after any mutation.

#### Daily report

Follow `skills/laclaugpt-daily-report/SKILL.md`. The schedule authorizes updating the day's public report and explicitly allowed public source-summary files, nothing broader.

### Concurrency and failure

Use an OS-level lock or scheduler mechanism so the same scheduled mutating job cannot overlap itself. On timeout, unclear authority, dirty working tree before a destructive operation, unsafe private-root state, or failed validation, stop and leave diagnostics private. Do not compensate for a failed command with increasingly broad repairs.

### Cron environment

Cron often has a minimal environment. Explicitly set required `PATH`, project virtualenv/tool paths, `LACLAUGPT_PRIVATE_ROOT`, and other non-secret selectors through protected private configuration. Never publish a real crontab containing usernames, host paths, tokens, private endpoints or environment secrets.

### Public reporting

Scheduled diagnostics are private by default. Publish only sanitized, research-safe conclusions explicitly required by the job, such as the daily report or a user-authorized GitHub issue/comment.

---

## Mode: Bounded AI26 production verification

## Hermes AI26 operations skill

Use this skill for an explicitly authorized, bounded verification of the AI26 LaclauGPT production pipeline on Laskin.

This skill coordinates the project. Module implementation remains in the owning repositories.

### Scope

Treat the current production path as:

```text
Collection -> storage infrastructure -> Analysis -> Visualization
```

Storage (MongoDB, Redis, S3-compatible object storage) is deployment infrastructure behind each stage, not a separate pipeline stage or repository.

Inspect these public repositories and their current default branches before relying on memory:

1. `TomiToivio/LaclauGPT`
2. `TomiToivio/LaclauGPT-Data-Collection`
3. `TomiToivio/LaclauGPT-Data-Analysis`
4. `TomiToivio/LaclauGPT-Data-Visualization`

The task is observational by default. Restart, repair, issue creation, code changes or deployment changes require explicit current-task authority or a user-approved scheduled task that names those actions.

### Private state and storage infrastructure

Storage is deployment infrastructure, not a separate LaclauGPT module. MongoDB, Redis, Allas/S3 and filesystem/runtime storage belong to the deployments and modules that use them. Shared storage contracts live in the umbrella repository.

On an installation, `LACLAUGPT_PRIVATE_ROOT` should point at an established local private runtime/configuration root outside public working trees. Reuse an existing verified root if present.

Suggested private layout:

```text
projects/ai26/collection/
projects/ai26/analysis/
projects/ai26/visualization/
projects/ai26/shared/
operations/laskin/
operations/hermes/
reports/private/
runtime/          # normally ignored
secrets/          # ignored/protected
```

Raw credentials remain outside ordinary Git history. Do not commit passwords, tokens, SSH keys, cookies, authenticated MongoDB URIs, Redis secrets, Allas/OpenStack credentials or equivalent secrets. Tracked private configuration should reference protected environment/secret files.

Before any public write, strip private source/watch lists, raw research records, private host paths, endpoints, credentials and operational details.

### Required verification order

#### 1. Host and checkouts

Collect publication-safe evidence for:

- hostname/role;
- checkout paths, branches and commits for all four repositories;
- available disk space for project/runtime storage;
- Python environment/dependency viability;
- relevant cron, systemd or user-service state;
- current time and last known successful pipeline activity.

Do not publish private paths or host details in public reports.

#### 2. Collection

Verify current AI26 collection behavior in `LaclauGPT-Data-Collection`:

- `project_id=ai26` and correct server/Laskin execution profile;
- intended non-browser collectors are scheduled and have recent successful runs;
- browser-only collectors are not incorrectly expected to run on Laskin;
- failures/retries/backoff are observable;
- new records enter the canonical distributed store;
- provenance, source identity and timestamps are preserved;
- media/artifact references remain usable where applicable;
- no local-only shadow dataset silently replaces canonical storage.

Use counts and freshness, never private watch-list identities, in publication-safe output.

#### 3. Storage infrastructure

Verify the deployed storage infrastructure with bounded diagnostics:

- MongoDB connectivity and expected AI26 collections;
- Redis connectivity and project-scoped state/queues/channels where implemented;
- Allas/S3 connectivity and representative object/reference access;
- consistent canonical `ai26` namespace;
- stable record identity and provenance contract;
- no conflicting per-module database/project namespace;
- sane runtime/retention paths;
- no private state leaking to public repositories or logs.

#### 4. Analysis

Verify `LaclauGPT-Data-Analysis`:

- AI26 configuration loads from the canonical private overlay;
- scheduled analysis executes;
- new records are read/claimed and processed;
- configured Ollama/model endpoint is reachable;
- enabled stages run as currently documented;
- Laclaudian analysis completes;
- optional multimodal, DNA-compatible or Critical AI Studies stages work when enabled;
- periodic summaries/reports run when configured;
- outputs return to canonical distributed storage;
- provenance includes available prompt/model/codebook/schema/run revisions;
- failures, retries and stale queues are visible;
- no silent fallback to demo/local datasets occurs.

Do not invent formation assignments for diagnostics.

#### 5. Visualization

Verify `LaclauGPT-Data-Visualization` using the current
[`schemas/laskin-service-ports.json`](../../schemas/laskin-service-ports.json)
inventory, not a previous daily report or a cached maintenance prompt.

- On Laskin, the sole active dashboard is `ai26-dashboard.service` on port
  8504. Check the user unit and HTTP health on its configured private bind
  (not an assumed loopback); confirm data freshness separately.
- Ports 8501, 8502 and 8503 were retired on 2026-11-26. Their old units must
  remain stopped and disabled; **never start, enable, or restart them** to
  satisfy a stale health check. Port 8551 was never a product endpoint.
- If a private schedule/installation manifest still instructs a probe or
  restart of a retired dashboard, treat it as configuration drift. Do not
  execute that instruction. Report it and, only under authorized repair,
  correct it to the current inventory before performing the active service
  check. Restart the active unit only when explicitly authorized.
- Do not expose the Laskin dashboard publicly or probe EP24 data. A Jeeves
  public demo is a separate deployment, not another Laskin dashboard.

Additional functional checks:

- AI26 dashboard service is installed and running;
- it reads the canonical `ai26` backend;
- recent analysis results appear;
- Redis-backed status/config/task/message integrations work where implemented;
- Monitor, Explore, Networks, Records, Reports and Diagnostics views work where present;
- RAG and Hermes integrations work when enabled;
- optional DNA/RDF/GraphProjection views degrade gracefully when data is absent;
- diagnostics redact secrets;
- exposure matches the intended private/public network policy.

#### 6. End-to-end canary

Prefer one recent real production record over synthetic insertion. Trace the strongest available evidence across all stages:

```text
collected_at
stored_at
analysis_started_at
analysis_completed_at
visualization-visible-at or latest dashboard refresh
```

If one or more timestamps do not exist in current contracts, report that limitation and create/comment an owning-repository issue only when authorized. Never fabricate timestamp precision.

A process existing is not evidence of health. HEALTHY requires evidence of recent end-to-end AI26 data flow and a functioning dashboard.

### Status classification

Use exactly one overall state:

- `HEALTHY`: recent end-to-end record flow is evidenced and dashboard freshness is current.
- `DEGRADED`: pipeline works partially but one or more components are stale, impaired or unverifiable.
- `BROKEN`: a required pipeline stage is demonstrably failing or data flow is stopped.
- `UNKNOWN`: available evidence is insufficient to determine current live state.

For each component report state, latest successful activity, freshness/lag when measurable, evidence, warnings/errors, and whether Hermes repaired anything or only observed it.

### Report shape

Produce a private detailed report under the authorized private root and, only when explicitly authorized, a publication-safe public summary.

Use this shape:

```text
Overall: HEALTHY | DEGRADED | BROKEN | UNKNOWN

Laskin host
Collection
Storage infrastructure
Analysis
Visualization/dashboard
End-to-end freshness
Scheduled jobs/services
MongoDB
Redis
Allas/S3
Ollama/model
RAG
Outstanding errors/warnings
Repairs performed
Issues created/commented
Recommended next action
```

Clearly separate observed facts, inferred diagnosis and recommendations.

### Issue and repair policy

When a concrete defect is found:

1. search open and closed issues in the owning repository;
2. comment on an existing issue when it already covers the defect;
3. create a new issue only when no suitable issue exists and issue creation is authorized;
4. include only sanitized reproducible evidence;
5. keep implementation in the owning repository.

Repairs must be the smallest reversible change permitted by the current authorization. Never discard uncommitted researcher work, rewrite history, delete research data, rotate credentials or alter infrastructure topology unless explicitly requested.

### Scheduled execution

A scheduled Hermes health check must represent one bounded iteration, not an instruction to run forever. The private schedule should record cadence, scope, timeout/locking, report destination, and whether issue work, restart or repair are allowed.

Before scheduled execution, load this skill plus the repo-specific agent instructions in each owning repository.

---

## Mode: Cross-module contract conformance

## Cross-module contract conformance skill

Use this skill when a change touches a **shared** LaclauGPT contract, or when you need to establish whether the modules still agree with each other. This is the coordinating skill: the owning module stays responsible for its implementation, but the contracts and their tripwire are owned here.

### Why this exists

LaclauGPT is four public repositories forming one pipeline:

```text
Collection -> Analysis -> Visualization
```

Each module has its own test suite, and every suite can be green while the modules **disagree with each other**. A shared-schema break does not appear as a failing unit test in any single repository — it appears as a mismatch at the boundary. That is the failure mode this skill covers.

Two consequences worth stating plainly:

- A green suite is **not** evidence of contract conformance.
- A contract change is a cross-repository change, even when it is a one-line edit in one file.

### The normative contracts

All three live in this repository and outrank module-local conventions.

| Contract | Path | Governs |
| --- | --- | --- |
| Canonical data contract | `docs/CANONICAL_DATA_CONTRACT.md` | the record shape and `source_url` as semantic identity |
| Storage backend contract | `docs/STORAGE_BACKEND_CONTRACT.md` | `auto | mongodb | csv` selection, local-first fallback, fail-closed rules |
| Cross-module parity fixture | `fixtures/cross_module/canonical_parity_v1.json` + its `README.md` | the versioned schema-drift tripwire |

Related but narrower: `docs/DATA_LIFECYCLE.md`, `docs/MESSAGING_TASK_QUEUE.md`, `schemas/*.json`.

### The invariants that actually bind the modules

Read the fixture `README.md` for the authoritative list. In practice these are the ones that break:

1. **`source_url` is the identity.** It must survive canonicalization and every storage/transport round trip unchanged. Platform ids (`document_id`, `video_id`, `new_id`) and backend keys (`_id`, SQLite primary keys, row numbers, object keys, filenames, queue ids) are aliases. A derived object may have its own id but must retain a path back to `source_url`.
2. **Legacy identifiers and optional source metadata survive** without silent loss — `source_native_ids.legacy_document_id`, `source.raw_metadata.legacy_optional_field`.
3. **Multimodal content travels as references only.** Transcripts, OCR, frames and media references may be present without requiring media downloads or external services; large binaries stay outside the record.
4. **Analysis metadata is preserved**: codebook references, model provenance, uncertainty, evidence links, epistemic type.
5. **Review stays human-controlled.** The fixture carries a `CANDIDATE_INTERPRETATION` with `PROVISIONAL` status; no stage may promote it. Frequency is not hegemony, polysemy is not empty signification, negativity is not antagonism, model confidence is not theoretical confidence.
6. **Visualization renders generically** — no project-specific adapter required.

### Procedure

#### 1. Establish the current state before editing

```bash
python scripts/verify_cross_module_fixture.py
```

This is the repository's own offline guard: it checks the fixture's invariants and that JSON, JSONL, CSV and SQLite each reconstruct the same logical record. It contacts nothing.

#### 2. Check each affected module against its own instance

Every module that consumes the fixture vendors a copy and exposes an offline conformance command:

```bash
## in LaclauGPT-Data-Collection, -Data-Analysis, -Data-Visualization
python tools/verify_contracts.py
```

Each instance verifies conformance **from that module's perspective** — Collection establishes identity, Analysis enriches it without losing it, Visualization must not rewrite it. Run the ones for the modules your change touches, not just the one you edited.

#### 3. Verify the vendored fixture copies have not drifted

The fixture is vendored per module. A copy that silently diverges from the normative one defeats the tripwire, because each module then passes against its own private semantics.

- compare the vendored copy against `fixtures/cross_module/canonical_parity_v1.json` semantically (field-by-field), not byte-wise;
- formatting may differ; content must not;
- if a copy is stale, refresh it — never edit the module copy to make a test pass.

#### 4. Change a contract only deliberately

- The fixture is a **versioned** tripwire. A breaking change requires either backward-compatible consumers or a **new fixture version**.
- Do not overwrite an older fixture in a way that makes historical expectations ambiguous.
- Do not fork the semantics into a second incompatible fixture.
- When a contract changes, update: the contract document, the fixture, the repository's own verifier if its assertions are affected, and every module's vendored copy and conformance tool — in the same change set, with the module PRs cross-referenced.

#### 5. Route implementation to the owning module

Contracts are owned here; **implementations are not**. If the fix is in the storage adapter, the record model or a view transform, it belongs in the owning module's repository. This repository documents and coordinates.

### Failure triage

| Symptom | Likely cause |
| --- | --- |
| identity differs after a round trip | an adapter is re-keying on a backend id |
| a nested section vanished | an adapter flattened a structured field, or a schema change was not propagated |
| review status changed | a stage auto-promoted provisional evidence |
| module passes, sibling fails | the change was applied to one copy of a shared contract |
| everything passes but CI disagrees | a vendored fixture copy is stale, or a module pinned an older fixture version |

### Reporting

When a contract defect is found, report it in the **owning** repository with sanitized, reproducible evidence (synthetic fixtures, counts, field paths — never research rows or private configuration). Search open and closed issues first. Cite the contract section that is violated, so the rule and the evidence travel together.

### Boundaries

- Never use real research data, private corpora, credentials or machine paths to demonstrate a contract failure. The fixture exists precisely so the check can be public and offline.
- Never weaken an assertion to make a red gate green. If the fixture and the module disagree, one of them is wrong and the difference is the finding.
- This skill does not authorize merging, deploying or restarting anything. See `skills/laclaugpt/SKILL.md (mode: Authorized Hermes operations)` for the authority gate.

