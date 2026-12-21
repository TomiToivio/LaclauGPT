---
document: docs/architecture/ENTRY_POINT_INVENTORY.md
status: inventory — PLAN ONLY, no implementation authorised
scope: LaclauGPT (hub), LaclauGPT-Data-Collection, LaclauGPT-Data-Analysis, LaclauGPT-Data-Visualization
owner: Tomi Toivio
accessed: 2026-12-21
related: docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md, docs/architecture/THIN_SLICE_DESIGNS.md, docs/CANONICAL_DATA_CONTRACT.md, docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md, docs/DISTRIBUTED_PROJECT_STORAGE.md, docs/STORAGE_BACKEND_CONTRACT.md
---

# Entry-point inventory: how LaclauGPT is actually started

> **Plan only.** This is a documentation inventory. It authorises no implementation, changes no
> scheduler, touches no host, and is not a runbook. Everything below describes files that exist in the
> four public repositories at the revisions named in §1.1.

## 1. Why this page exists

The plugin architecture says LaclauGPT is three independently deployed modules plus a contract layer
(`docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md` §§1, 8). That sentence tells a reader what the
boundaries are; it does not tell them what to type. Today the answer is spread over four repositories,
three invocation idioms (CLI, cron, `sbatch`) and two service idioms (Streamlit under systemd, Firefox
extension against a loopback HTTP server), and the same conceptual action — "run one bounded collection
cycle" — has a different name in each. The three thin-slice designs in
`docs/architecture/THIN_SLICE_DESIGNS.md` start from this page: a headless worker (design A) can only be
"usable identically by direct CLI, bounded cron and `sbatch`" if the inventory of what each idiom
currently does is written down first.

### 1.1 Method, and what this page does not claim

| Item | Value |
|---|---|
| Hub revision read | `origin/main` `f810fc1` (worktree `/tmp/wt-hub-310`) |
| Collection revision read | local clone `main` `9560ebe` |
| Analysis revision read | local clone `main` `e330d81` |
| Visualization revision read | local clone `main` `8117004` |
| Invocation evidence | `pyproject.toml` `[project.scripts]`, `crontab` lines inside `scripts/install_cron_*.sh` / `scripts/install_ai26_laskin_cron.sh`, `#SBATCH` headers and submit wrappers under `scripts/roihu/`, systemd unit templates under `deploy/`, `.github/workflows/ci.yml` |

This page is a **repository-architecture inventory**. It cites repository files only. It does **not**
claim that any of these entry points is currently installed, scheduled, enabled, healthy or running on
any host; it does not claim a cron block is present in any `crontab`; it does not claim a Slurm job is
queued; it does not claim a service is answering on any port. Those are live-host facts and they belong
in private runtime evidence, not in a public inventory (`docs/PUBLIC_PRIVATE_BOUNDARY.md`,
`docs/ARTIFACT_LOCATIONS.md` golden rule 2). No entry point was executed for this document.

### 1.2 Invocation classes used below

| Class | Meaning | Grounded in |
|---|---|---|
| **CLI (installed)** | A `console_scripts` console command installed by `pip install -e .` | the module's `pyproject.toml` `[project.scripts]` |
| **CLI (script)** | `python3 scripts/<name>.py` / `bash scripts/<name>.sh` in a checkout | the file's own docstring or usage block |
| **cron** | A shell wrapper written into a marker-managed `crontab` block by an installer script | the `install_cron_*` / `install_ai26_laskin_cron.sh` line that installs it |
| **Slurm** | `sbatch` template plus a submit wrapper for CSC Roihu | `#SBATCH` headers, `scripts/roihu/roihu_submit_ai26_all.sh` |
| **service** | Long-running process a supervisor keeps alive | `deploy/*.service.example`, `deploy/laskin/ai26-dashboard.service` |
| **browser** | Loaded by Firefox, calls a loopback backend | `browser/firefox/manifest.json` |
| **CI** | Run by `.github/workflows/ci.yml` on push/PR | the workflow's invocation lines |

---

## 2. Hub — `TomiToivio/LaclauGPT`

The hub owns contracts, verifiers and repository plumbing. It deliberately owns **no** runtime: §12 of
`docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md` forbids absorbing collectors, analysis
implementations or dashboard runtime. Every hub entry point is therefore either a gate or a
documentation/plumbing job.

### 2.1 Contract gates (CI)

All of the following are dependency-light offline scripts run by `.github/workflows/ci.yml`. They are
the only hub entry points whose output can block a merge.

| Path | What it does | Invocation | Contract it serves |
|---|---|---|---|
| `scripts/verify_editing_policy.py` | Two editing regimes plus agent attribution; static mode and `--range BASE..HEAD` mode | CI + CLI (human) | `docs/HUMAN_IN_THE_LOOP.md`, `docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md` |
| `scripts/verify_editing_policy_test.py` | Tests the guard itself fails when it should | CI | same |
| `scripts/verify_artifact_locations.py` | One canonical location per artifact family; nothing data-like tracked | CI | `docs/ARTIFACT_LOCATIONS.md` |
| `scripts/verify_cross_module_fixture.py` | Shared cross-module canonical fixture regression | CI | `docs/CANONICAL_DATA_CONTRACT.md` |
| `scripts/verify_ai26_arena_contract.py` | Arena contract over `schemas/ai26_arena_v1.json` and `fixtures/cross_module/` | CI | `docs/AI26_ARENA_CONTRACT.md` |
| `scripts/verify_codebooks.py` | Public codebook structure against format version 1 | CI | `schemas/codebook.v1.schema.json` |
| `scripts/verify_schema_examples.py` | The public example index is true and one record still traces | CI | `docs/SCHEMA_EXAMPLES.md` |
| `scripts/verify_mongodb_source_validator.py` | A module's exported BSON validator against the canonical contract | CLI (needs an export) | `docs/MONGODB_SOURCE_RECORD_CONTRACT.md` |
| `scripts/verify_two_machine_policy.py` | The AI26 two-machine (Laskin + NooPunk) policy | CI | `docs/AI26_EXECUTION_ARCHITECTURE.md` |
| `scripts/verify_stratification_88.py` | The §4.2 sparse-cell rule | CI | `docs/AI26_STRATIFICATION_88.md` |
| `scripts/verify_reported_ports.py` | A daily report may not cite an undeclared port | CI | `docs/AGENT_SKILLS_AND_JOBS.md`-adjacent reporting rule |
| `scripts/verify_ontology_layers.py` | Three-layer ontology contract | CI | `docs/ontology/` layers |
| `scripts/verify_ontology_glossary.py` | Glossary and term registry agree | CI | `docs/ontology/terms.yaml` + `docs/GLOSSARY.md` |
| `scripts/verify_ontology_crosswalk.py` | Crosswalk against the RDF application profile | CI | `docs/ONTOLOGY_CROSSWALK.md`, `docs/RDF_APPLICATION_PROFILE.md` |
| `scripts/verify_ontology_theory.py` | The auditable parts of the theory note | CI | `docs/ontology/THEORY.md` |
| `scripts/verify_ontology_quotes.py` | Every quotation against extracted book texts | CLI (private books; cannot run in CI by design) | `docs/ontology/` |

### 2.2 Plumbing and reporting

| Path | What it does | Invocation | Contract it serves |
|---|---|---|---|
| `scripts/bootstrap-modules.sh` | Clones the three module repositories beside the hub; refuses to overwrite a non-Git path | CLI | `docs/REPOSITORY_ROLES.md` |
| `scripts/install-modules.sh` | `pip install -e` each module clone | CLI | — |
| `scripts/update-modules.sh` | `git pull --ff-only` each module clone | CLI | — |
| `scripts/sync_shared_description.py` | Keeps the one canonical project description identical across READMEs | CI + CLI | `docs/PROJECT_DESCRIPTION.md` |
| `scripts/report_ontology_coverage.py` | Where each registered term is actually carried | CLI | `docs/ontology/` |
| `scripts/ai26_checkout_watchdog.py` | Read-only production checkout alarm | CLI (operator) | `docs/AI26_CHECKOUT_WATCHDOG.md` |
| `scripts/ai26_stage_watchdog.py` (+ `_test.py`) | Checkout, freshness and operator alert; never fetches, resets, deploys or writes | CLI (operator) | `docs/AI26_STAGE_WATCHDOG.md` |
| `scripts/daily_technical_section.py` | Deterministic technical-maintenance section of the daily report; the 06:00 agent job that used to write it is retired in favour of this read-only script | CLI, called by the daily reporting job | `docs/AGENT_SKILLS_AND_JOBS.md` |
| `scripts/december_release_status.py` | December release status from the issue's own checkbox state | CLI | `docs/PUBLICATION_PLAN.md` |

**Hub gap for design A/C:** none of these is a worker. The hub has no process that claims work, holds a
lease or writes a result, which is why the headless-worker design has to be specified in Analysis (where
`laclaugpt-analysis-worker` already exists) rather than invented here.

---

## 3. Collection — `TomiToivio/LaclauGPT-Data-Collection`

Collection has the widest entry-point surface: a loopback capture server, a Firefox extension, twelve
installed console commands, hourly and half-hourly cron wrappers, and roughly forty operator scripts.

### 3.1 Installed console commands (`pyproject.toml` `[project.scripts]`)

| Command | Implemented in | What it does | Class | Contract it serves |
|---|---|---|---|---|
| `laclaugpt-collect` | `src/laclaugpt_data_collection/cli.py` | Main collector CLI; subcommands include `doctor`, drift, audit, frame, `plugins`, check, `sync`, `schedule`, `server` | CLI (installed) | `docs/CANONICAL_DATA_CONTRACT.md`; `schedule` renders cron/systemd examples without installing them |
| `laclaugpt-config` | `config_cli.py` | Study/source configuration inspection and validation | CLI | study YAML schema; `docs/CANONICAL_DATA_CONTRACT.md` |
| `laclaugpt-redis-config` | `redis_config_cli.py` | Redis namespace/control-document configuration | CLI | `docs/DISTRIBUTED_PROJECT_STORAGE.md` |
| `laclaugpt-capture` | `capture_server.py` | Loopback HTTP capture backend for the Firefox extension (`/capture`, `/ping`, `/tour`, `/status`, `/media-capture`, `/publisher`) | service (+ browser) | `BrowserCapture` in `capture.py`; `docs/CANONICAL_DATA_CONTRACT.md` |
| `laclaugpt-multi-capture` | `multi_capture_server.py` | Multi-collection capture server (several collections behind one port) | service | same capture contract |
| `laclaugpt-media-download` | `media_runner.py` | Bounded media/file worker; deterministic objects under the project prefix, checksums persisted | CLI / cron | `docs/DISTRIBUTED_PROJECT_STORAGE.md` (object plane) |
| `laclaugpt-distributed-media` | `distributed_media_runner.py` | Distributed media worker against the shared plane | CLI / cron | same |
| `laclaugpt-ai26` | `ai26_browser.py` | AI26 browser-path operator command (`check`, `backend`, `media`) | CLI | study config + capture contract |
| `laclaugpt-brazil26` | `brazil26_browser.py` | Brazil26 localhost session command | CLI | study config + capture contract |
| `laclaugpt-handoff` | `handoff_runner.py` | Collection → Analysis handoff envelope builder/runner | CLI | `docs/CANONICAL_DATA_CONTRACT.md` handoff envelope (consumed by Analysis: `LaclauGPT-Data-Analysis/docs/AI26_DISTRIBUTED_WORKER.md`) |
| `laclaugpt-field-report` | `field_report_cli.py` | Digital-ethnography field reports (private by default) | CLI | `docs/DIGITAL_ETHNOGRAPHY_SPLITTING.md` |
| `laclaugpt-server-rss` | `server_runner.py` | Server-side RSS/feed rotation | CLI / cron | `docs/NEWS_FEED_COLLECTION`-family policy; canonical record contract |

### 3.2 cron entry points (installed, marker-managed blocks)

The `crontab` lines below are the strings the installers write. They are quoted to document the
contract between wrapper and installer; **whether a given crontab currently contains them is a private
runtime fact, not a repository fact.**

| Wrapper (repo-relative) | Installed by | Documented schedule | What one invocation does |
|---|---|---|---|
| `scripts/run_ai26_localhost_sync.sh` | `scripts/install_cron_ai26.sh` | `10 * * * *` | One bounded localhost → shared-plane sync |
| `scripts/run_ai26_localhost_collect.sh` | `scripts/install_cron_ai26.sh` | `17 * * * *` | One bounded Phase 1 collection cycle (browser-assisted sources excluded) |
| `scripts/run_brazil26_localhost_sync.sh` | `scripts/install_cron_brazil26.sh` | `12 * * * *` | One bounded Brazil26 sync |
| `scripts/run_brazil26_localhost_collect.sh` | `scripts/install_cron_brazil26.sh` | `22 * * * *` | One bounded Brazil26 collection cycle |
| `scripts/run_brazil26_localhost_media.sh` / `run_brazil26_localhost_media_distributed.sh` | `scripts/install_cron_brazil26.sh` (`MEDIA_WRAPPER`) | `*/30 * * * *` | One bounded media batch (local-first or distributed variant) |
| `scripts/run_ai26_laskin_collect.sh` | operator (installed outside the marker-managed blocks) | hourly; the Analysis cron installer documents the stagger as ":10 collect, :30 media" | One bounded non-browser cycle, `flock` overlap protection, shared Mongo/Redis/S3 namespace |
| `scripts/run_ai26_laskin_media.sh` | operator | hourly; ":30 media" per the same stagger comment | One bounded media batch; cron owns the schedule, `flock` prevents overlap |
| `scripts/run_ai26_news_collect.sh` | operator | every two hours (the wrapper's own header; no fixed minute is asserted in the wrapper) | Finnish/Swedish AI news poll with full text and translation, on its own lock so a failing news poll cannot hold the hourly collection lock |
| `scripts/run_ai26_localhost_media.sh` | legacy cron entries | — | Deliberate no-op under the text-first policy (AI26 is text-only) |
| `scripts/run_ai26_tiktok_media.sh` | pilot operator | one minute (recovery) | TikTok multimodal pilot media recovery; separate from normal AI26 |
| `scripts/run_fi27_noopunk_collect.sh` | operator | bounded cycle | FI27 non-browser cycle, `flock`-protected |
| `scripts/run_fi27_eduskunta_collect.sh` | operator | bounded cycle | FI27 Eduskunta quick-search cycle |
| `scripts/run_capture_browser.sh` | operator (supervised) | not scheduled | Supervised Firefox session with the temporary add-on loaded |

Shared shims that are **not** entry points themselves but define what the cron wrappers can assume:
`scripts/ai26_runtime.sh` (cron PATH resolution), `scripts/runtime_config.sh` (untracked private config
resolution and honest diagnosis), `scripts/install_common.sh`, `scripts/install_ai26.sh`,
`scripts/install_brazil26.sh`, `scripts/validate_installation.sh` (post-install checks including
`laclaugpt-collect distributed-check`).

### 3.3 browser entry points

| Path | What it does | Class | Contract it serves |
|---|---|---|---|
| `browser/firefox/manifest.json` | MV2 add-on `laclaugpt-collector@laclaugpt.org`, explicit platform hosts, loopback host permission, persistent background scripts | browser | `docs/EXTENSION_PRIVACY.md` |
| `browser/firefox/capture.js` | Intercepts configured platform API responses and forwards bodies plus minimal provenance | browser | `BrowserCapture`; `docs/CANONICAL_DATA_CONTRACT.md` |
| `browser/firefox/navigation.js` | Fetches `/tour` before each visit and drives the **already open** tab; idle when the backend is unreachable | browser | `/tour` payload from `capture_server.py` |
| `browser/firefox/publisher.js` | Public HTML fetch for configured publisher homepages, posted to `/publisher` | browser | capture contract (publisher rows) |
| `browser/firefox/background.js` | Loopback-only backend helper (`127.0.0.1`/`localhost` enforced, HTTP only) | browser | — |
| `browser/firefox/content.js` | Page-context glue for the capture layer | browser | — |
| `browser/README.md`, `browser/phase1/` | Extension documentation and phase-1 assets | docs | — |

The extension has **no popup, no visible capture state and no session control**: `manifest.json` declares
`browser_action` with `default_title` only, and there is no `default_popup`. That absence is the starting
point of design B in `docs/architecture/THIN_SLICE_DESIGNS.md`.

### 3.4 Operator, audit, backfill and probe scripts (CLI, one shot)

Grouped by purpose; each row is a real file. All are one-shot, and the destructive ones are dry-run by
default (`backfill_*`, `reconcile_*`, `quarantine_*` all say so in their own docstrings).

| Purpose | Paths |
|---|---|
| Handoff / runtime readiness | `scripts/ai26_handoff_preflight.py`, `scripts/ai26_localhost_readiness.py`, `scripts/ai26_config_fingerprint.py`, `scripts/check_ai26_runtime.py`, `scripts/check_ai26_runtime_sync.py` |
| Queue / worker health | `scripts/ai26_worker_status.py`, `scripts/ai26_jobs_smoke.py` (throwaway database, dropped at end) |
| Collection health and freshness | `scripts/audit_ai26_collection_health.py`, `scripts/check_ai26_collection_health.py`, `scripts/check_ai26_capture_freshness.py`, `scripts/audit_ai26_fresh_capture.py` |
| Acceptance audits | `scripts/audit_ai26_issue508.py`, `scripts/audit_ai26_source_frame_474_475.py`, `scripts/audit_evaluation_strata_88.py`, `scripts/report_ai26_legacy_provenance.py` |
| Capture-path proof | `scripts/ai26_capture_path_probe.py`, `scripts/ai26_capture_watch.py` |
| Backfills (dry-run first) | `scripts/backfill_ai26_arena.py`, `backfill_ai26_arena_handoff.py`, `backfill_ai26_issue508.py`, `backfill_ai26_language.py`, `backfill_ai26_papers.py`, `backfill_ai26_publication_time.py`, `backfill_ai26_publication_times.py`, `backfill_ai26_statements.py`, `backfill_ai26_x_arenas.py`, `backfill_ai26_x_details.py`, `backfill_source_created_at_iso.py` |
| Reconciliations | `scripts/reconcile_ai26_handoff_drift.py`, `reconcile_ai26_text_handoffs.py`, `reconcile_ai26_wrong_miri_handoffs.py`, `reconcile_ai26_x_text_handoffs.py`, `scripts/replay_pending_raw_captures.py` (idempotent re-upload of deferred raw captures) |
| Text quality | `scripts/quarantine_implausible_text.py`, `scripts/enrich_rss_bodies.py` |
| Feed / source probes | `scripts/probe_ai26_candidate_feeds.py`, `probe_ai26_parliamentary_sources.py`, `probe_news_integrations.py`, `scripts/build_ai26_parliamentary_config.py`, `deploy_ai26_sources.py`, `deploy_ai26_study_config.py` |
| Other corpora | `scripts/aiid_feed_collect.py`, `aiid_snapshot_ingest.py`, `collect_minet_pages.py`, `collect_news_fi_sv.py`, `scripts/brazil26_consolidate.py`, `brazil26_reconcile_offline.py`, `scripts/brazil26/consolidate.py`, `scripts/archive_ai26_attachments.py` |
| Export | `scripts/export_ai26_dashboard_jsonl.py` (canonical, versioned exporter for the dashboard's per-arena JSONL) |
| Agent surface | `scripts/cyborg_anthropologist.py` (bounded, idempotent CLI for discovery/ingestion/source registration/field reports) |
| Hygiene | `scripts/check_public_tree.py` (CI), `scripts/validate_installation.sh` |
| Study launchers | `scripts/start_ai26_x_capture.sh`, `start_ai26_tiktok_test.sh`, `start_brazil26_localhost.sh`, `run_firefox_study.sh` (loopback pinned) |
| R interop | `scripts/R/import_readtext.R`, `scripts/R/validate_exports.R` |
| Package-level | `merge_study_records.py` + `test_merge_study_records.py` at repository root |

**Collection gap for design C:** consolidation, sync and media upload each have their own wrapper and
their own idempotency story (`replay_pending_raw_captures.py` is the only explicitly re-runnable one).
There is no single command that answers "is the object plane consistent with the record plane, and can I
prove it by restoring?" — which is what design C's backup-by-restore verification is for.

---

## 4. Analysis — `TomiToivio/LaclauGPT-Data-Analysis`

### 4.1 Installed console commands (`pyproject.toml` `[project.scripts]`)

| Command | Implemented in | What it does | Class |
|---|---|---|---|
| `laclaugpt-analysis-worker` | `contextual_entrypoints.py::worker_main` | The bounded distributed worker: claims at most `--max-tasks` tasks, writes canonical results, exits | CLI + cron + Slurm |
| `laclaugpt-reprocess` | `contextual_entrypoints.py::reprocessing_main` | Reprocessing entry point | CLI + Slurm |
| `laclaugpt-phase1-shadow` | `phase1_shadow.py` | Phase 1 shadow run | CLI |
| `laclaugpt-phase1-laskin` | `phase1_laskin.py` | Phase 1 on the Laskin host | CLI |
| `laclaugpt-phase1-laskin-report` | `phase1_laskin_report.py` | Phase 1 reporting | CLI |
| `laclaugpt-phase1-config` | `phase1_config_cli.py` | Phase 1 configuration | CLI |
| `laclaugpt-ep24` | `ep24_reprocessing.py` | EP24 country reprocessing | CLI |
| `laclaugpt-hungary26-roihu` | `hungary26_roihu.py` | Hungary26 Roihu projection | CLI + Slurm |
| `laclaugpt-summarize-period` | `periodic_summary.py` | Period summary | CLI |
| `laclaugpt-cartographer` | `agent_cartographer.py` | Agent cartographer surface | CLI |
| `laclaugpt-preflight` | `preflight.py` | Preflight checks | CLI |
| `laclaugpt-freeze-ai26` | `freeze_run.py` | Writes/refreshes the frozen run manifest (pinned public Git SHA, config/codebook hashes, model) | CLI, called by the cron installer |
| `laclaugpt-analysis` | `pipelines/cli.py` | Main analysis pipeline CLI | CLI |
| `laclaugpt-stage3` | `stage3/cli.py` | Optional Stage 3 plugin CLI | CLI |

### 4.2 cron entry point

| Path | Installed by | Documented schedule | What it does |
|---|---|---|---|
| `scripts/run_ai26_laskin.sh` | `scripts/install_ai26_laskin_cron.sh` (`5 * * * *`, tag `# LaclauGPT AI26 analysis`) | hourly at :05 | Bounded drain: refresh frozen manifest, run one bounded worker cycle under `flock`, exit. Supports `--once`, `--check` |

The installer is itself an entry point with a deployment boundary: it refreshes the frozen run manifest,
executes one cron-equivalent cycle (`--once`) **before** touching `crontab`, installs a single tagged
line, then re-runs `--check` and fails loudly if the installed contract does not preflight.

Wrapper siblings (CLI, operator-driven): `scripts/run_ai26_laskin_analysis.sh` (project-prefixed model
endpoint authority), `scripts/run_ai26_noopunk_analysis.sh` (bounded, user-activated; nothing is always
on), `scripts/ai26_run_next.sh` (delegates all claiming/locking to `run_ai26_laskin.sh`).

### 4.3 Slurm entry points (CSC Roihu)

| Path | What it is | Submitted by | Notes |
|---|---|---|---|
| `scripts/roihu/roihu_submit_ai26_all.sh` | The submit wrapper: preflight, dedupe against already-queued jobs, `sbatch` N bounded workers | CLI (documented `git pull --ff-only` + one command) | `--dry-run`, `--production`, `--tasks`, `--concurrency`, `--partition`, `--account`, `--env-file`, `--force`; refuses non-`roihu-test-*` run IDs by default |
| `scripts/roihu/ai26_worker.sbatch.example` | Public-safe worker template (`gpumedium`, 1 GPU, 8 CPU, 32G) | the wrapper | Requires `LACLAUGPT_RUN_ID`, `LACLAUGPT_PRIVATE_CONFIG_DIR`, Mongo/Redis/S3 vars, `OLLAMA_HOST`; exports `LACLAUGPT_EXECUTION=slurm`; worker id `roihu-slurm-<job>-<array_task>` |
| `scripts/roihu/ai26_shared_worker.sbatch` | Shared-lease worker variant | the wrapper | Demands mode-400/600 env file, `LACLAUGPT_AI26_SHARED_LEASE=1` |
| `scripts/roihu/ai26_full_pipeline.sbatch` | Bounded, test-only full pipeline (`roihu-test-*` run IDs only, `--max-tasks ≤ 25`) | operator | Has a **plan-only dry-run branch** (`AI26_DRY_RUN`/`LACLAUGPT_DRY_RUN`) that prints the plan and starts nothing |
| `scripts/roihu/reprocess_project.sbatch` | Public template for restricted-project reprocessing (12h, 32 CPU, 96G, 1 GH200) | `scripts/roihu/run_reprocessing.sh` | Loads `gcc/14.3.0`, `python-pytorch/2.13`, `ffmpeg`; per-job Ollama port; `trap` cleans up |
| `scripts/roihu/ai26_ep24_models.sbatch` | EP24 model batch | operator | — |
| `scripts/roihu_submit_ai26_all.sh` (repo root of `scripts/`) | Historical shared-lease submission, separate from the isolated test | operator | Explicit operator confirmation |
| `scripts/roihu/preflight_ai26.sh`, `scripts/roihu/install_ai26.sh`, `scripts/roihu/run_reprocessing.sh`, `scripts/roihu/native_video.sh`, `scripts/roihu/native_video.py`, `scripts/roihu/record_provenance.py` | Roihu login-node bootstrap, preflight, and provenance recorder (job ID, host, Git SHA, timings, model, prompt/codebook/config revisions) | CLI on a login node | `docs/RESTRICTED_ROIHU_REPROCESSING.md`, `docs/AI26_ROIHU_FULL_PIPELINE.md`, `docs/AI26_DISTRIBUTED_WORKER.md` |
| `config/examples/roihu_reprocessing.example.yaml` | Public project-binding example for the reprocessing engine | read by the wrapper | `docs/RESTRICTED_ROIHU_REPROCESSING.md` |

### 4.4 Other CLI entry points

| Path | What it does |
|---|---|
| `scripts/analysis_pipeline.py` | Version-aware entrypoint for independently pinned scientific pipelines |
| `scripts/run_stage0.py` | Stage 0 relevance gate CLI: enrich items, record the relevance decision |
| `scripts/run_ai26_step0.py` | Audit AI26 Step 0 with the exact worker classifier; read-only, bounded |
| `scripts/build_ai26_author_days.py` | Materialise AUTHOR/DAY documents from stored posts |
| `scripts/export_ai26_bundle.py` | Export a completed Phase 1 researcher bundle read-only from the canonical store |
| `scripts/backfill_result_supersession.py` | One current row per `source_url`, rest as history; dry-run by default |
| `scripts/compare_ep24_manifests.py` | Compare frozen input and stage status of two independently executed runs; read-only |
| `scripts/doctor.py` | "What can this checkout actually do" — interpreter, package, config, endpoint |
| `scripts/agent_review_worksheet.py` | Build and score a human-review worksheet for agent output |
| `scripts/api_smoke.py` | One video call to the multimodal endpoint, re-runnable |
| `scripts/realtime/analyze_jsonl_incremental.py` | Incremental analysis over append-only canonical JSONL, keyed by `source_url` |
| `scripts/realtime/run_analysis_loop.sh` | Loop wrapper for the above |
| `scripts/ep24/run_country_reprocess.sh`, `run_country_reprocess_v2.sh`, `scripts/hungary26/run_reprocess.sh` | Per-project reprocessing drivers |
| `scripts/r/rdna_interop.R`, `quanteda_interop.R`, `stm_interop.R`, `igraph_interop.R` | R interop bridges preserving the statement table as the stable handoff (`docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md` §6) |

**Analysis gap for design A:** the bounded worker already exists and is the same command under cron and
under `sbatch` — but the three callers each assemble the runtime contract themselves (env file sourcing,
manifest refresh, `flock`, submit-time dedupe) and there is no shared, testable definition of "one
cycle". The dry-run branch in `ai26_full_pipeline.sbatch` is the only place that prints a plan without
acting, and it exists in one template only.

---

## 5. Visualization — `TomiToivio/LaclauGPT-Data-Visualization`

### 5.1 Installed console command

| Command | Implemented in | What it does | Class |
|---|---|---|---|
| `laclaugpt-visualize` | `src/laclaugpt_visualization/cli.py` | Streamlit app launcher (`serve` verb used by the wrappers and units) | CLI + service |

### 5.2 Service entry points

| Path | What it starts | Supervised by |
|---|---|---|
| `scripts/run_ai26_dashboard.sh` | AI26 dashboard with `LACLAUGPT_VIS_PROFILE=server`, Mongo data backend, Redis cache | `deploy/*.service.example` templates |
| `scripts/run_private_dashboard.sh` | Private/local dashboard, loopback `:8501`, headless Streamlit, `exec laclaugpt-visualize` | operator / unit |
| `scripts/serve_live_steps.sh` | FI/PL/PT live steps 1–7 researcher dashboard; data root from `LACLAUGPT_VIS_LIVE_STEPS_DATA` | operator / unit |
| `scripts/ai26-noopunk.sh` | NooPunk node verbs (`status`, `visualization`, bounded batch, local/cloud model) | operator |
| `scripts/ep24/serve_researcher_dashboard.sh`, `run_ep24_dashboard.sh`, `run_reprocessed_demo.sh`, `deploy_ep24_demo.sh` | EP24 dashboards on distinct ports (e.g. `:8502`) | operator / unit |
| `deploy/laclaugpt-visualization.service.example`, `laclaugpt-visualization-laskin-ai26.service.example`, `laclaugpt-visualization-pouta-ep24.service.example`, `laclaugpt-visualization-public-demo.service.example`, `laclaugpt-ep24-*.service.example`, `deploy/laskin/ai26-dashboard.service`, `laskin-served-drift.{service,timer}.example` | systemd unit templates (drift timer included) | systemd |
| `deploy/preflight-*.sh|py`, `deploy/check-laskin-listeners.sh`, `deploy/report-served-state.py`, `deploy/served-drift-report.py`, `deploy/served_state.py` | Deployment-side preflight and served-state reporting | CLI |

### 5.3 Export, audit and verification entry points

| Path | What it does |
|---|---|
| `scripts/export_ai26_demo_bundle.py` | Build the public demo bundle a copied AI26 dashboard runs from (no database, no credentials) |
| `scripts/audit_ai26_demo_bundle.py` | Audit every row the exporter would publish, before a bundle is written |
| `scripts/audit_ai26_demo_snapshot.py` / `verify_ai26_demo_snapshot.py` | Audit/verify a received snapshot before promotion (per-file SHA-256, declared counts, privacy) |
| `scripts/build_ai26_demo_app_release.py`, `install_ai26_demo_runtime.sh`, `update_ai26_demo_release.sh` | Versioned application release + `current` symlink install |
| `scripts/ep24/export_visualization_data.py` | The canonical documented EP24 exporter; `export_demo.py` is a thin adapter over it, `export_streaming.py` the large-frame variant, `export_final_results.py` a CLI wrapper |
| `scripts/ep24/verify_export_manifest.py`, `verify_served_export.py`, `verify_researcher_dashboard.py`, `smoke_ep24_dashboard.py`, `audit_export_baseline.py`, `validate_mongo_refresh.py`, `refresh_ep24_dashboard.py` | Manifest verification, served-export equivalence, real-server smoke test, baseline audit, pre-switch validation |
| `scripts/check_public_tree.py` | CI hygiene gate |
| `scripts/ep24/merge_lab/{lab.py,app.py,import_version.py}` | Offline curation of the EP24 CSV contract and its server-local app |
| `scripts/R/*.R`, `scripts/r/*.R` | Figure production from already-fitted models (`network_figures.R`, `timeline_figures.R`, `dna_network_plot.R`, `stm_topic_plot.R`, `tabular_figure.R`) |
| `scripts/legacy/{pledge,art}/preprocess.py`, `analyse.R`, `parse_analysis.py` | Privacy-safe legacy adapters; `make legacy-test|legacy-pledge|legacy-art` in `Makefile` |
| `frontend/` + `package.json` | Node build for the frontend surface (not a research entry point) |

**Visualization gap for design A/B:** every UI here is a Streamlit process reading an export directory or
a database. Nothing in this repository reconciles a *worker's* result with what the UI would show, and
nothing defines what the UI does while the worker plane is offline — which is exactly the reconciliation
requirement in design A.

---

## 6. Contract map: which entry point serves which contract

This is the table a new entry point should be added to before it is written.

| Contract document | Served (today) by |
|---|---|
| `docs/CANONICAL_DATA_CONTRACT.md` | `laclaugpt-collect`, `laclaugpt-capture`, `browser/firefox/capture.js`, `laclaugpt-handoff`, `scripts/export_ai26_dashboard_jsonl.py`; `verify_cross_module_fixture.py` pins it |
| `docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md` | `scripts/r/*.R` (Analysis and Visualization), `integrations/interoperability.py` callers, `laclaugpt-collect`/`laclaugpt-analysis` import/export paths |
| `docs/STORAGE_BACKEND_CONTRACT.md` | every wrapper that sets `LACLAUGPT_STORAGE_BACKEND`; `laclaugpt-collect doctor`; `scripts/doctor.py` |
| `docs/DISTRIBUTED_PROJECT_STORAGE.md` | `laclaugpt-redis-config`, `laclaugpt-distributed-media`, `ai26_worker.sbatch.example`, `run_ai26_laskin.sh` |
| `docs/MESSAGING_TASK_QUEUE.md` (+ `schemas/messaging-task.schema.json`) | the Redis task envelope used by `laclaugpt-analysis-worker`; `docs/REDIS_TASK_WORKER.md` in Analysis |
| `docs/CODEBOOK_REDIS_CONTRACT.md` | `laclaugpt-redis-config`; `laclaugpt-freeze-ai26` (codebook hash) |
| `docs/AI26_ARENA_CONTRACT.md` (`schemas/ai26_arena_v1.json`) | `backfill_ai26_arena*.py`, `verify_ai26_arena_contract.py` |
| `docs/ARTIFACT_LOCATIONS.md` | `verify_artifact_locations.py`, `check_public_tree.py` (both modules) |
| `docs/EXTENSION_PRIVACY.md` | `browser/firefox/*`, `laclaugpt-capture`, `laclaugpt-multi-capture` |
| `docs/HUMAN_IN_THE_LOOP.md` | `verify_editing_policy.py`; every agent-driven entry point inherits it |

---

## 7. What the inventory shows that the designs act on

1. **The same bounded cycle has three callers and no single definition.** Cron, `sbatch` and an operator
   shell each re-assemble `PROJECT_ID`/`RUN_ID`/private config/`flock`/manifest refresh. Two of the
   three can express "plan only" (`AI26_DRY_RUN`, `LACLAUGPT_DRY_RUN`, and `--dry-run` on the submit
   wrapper); the cron path cannot. → design A.
2. **The browser client has no visible state and no session.** `manifest.json` declares no popup; `/tour`
   is a `GET`; capture is always-on once the add-on is loaded. Nothing can be paused, revoked or
   replayed from the client side. → design B.
3. **Durability is asserted per module, never proven end to end.** Collection has idempotent replay
   (`replay_pending_raw_captures.py`); Analysis has durable idempotency before stream acknowledgement
   (`docs/REDIS_TASK_WORKER.md`); Visualization verifies served exports against manifests
   (`verify_served_export.py`). No entry point restores a backup and then re-verifies it. → design C.
4. **No entry point is documented as "the same command everywhere".** `laclaugpt-analysis-worker` comes
   closest, which is why design A builds on it rather than proposing a new binary.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.

**This inventory is a planning artefact: plan only, no implementation authorised.** Nothing here
authorises a scheduler change, a host change, a service change or a code change.

AI (愛) - Don't Collapse The Wave Function!
