---
document: docs/architecture/THIN_SLICE_DESIGNS.md
status: design on paper — PLAN ONLY, no implementation authorised
scope: headless worker parity (A), Firefox pairing/field mode (B), distributed data resilience (C)
owner: Tomi Toivio
accessed: 2026-12-21
related: docs/architecture/ENTRY_POINT_INVENTORY.md, docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md, docs/THIRD_PARTY_REUSE.md, docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md, docs/DISTRIBUTED_PROJECT_STORAGE.md, docs/STORAGE_BACKEND_CONTRACT.md, docs/DEPLOYMENT_PROFILES.md
---

# Thin-slice designs

> **Plan only. No implementation is authorised by this document.** These are three designs on paper for
> the early thin slice of the platform roadmap. They name components, contracts and tests so that a later
> decision has something concrete to accept or reject. They do not create a branch plan, do not authorise
> code, and do not change any running system. Every size estimate is a guess by the author of the design,
> not a measurement.

## 0. Why these three, and what "thin slice" means here

`docs/architecture/ENTRY_POINT_INVENTORY.md` shows three structural facts about the current system:

1. The same bounded unit of work is started by three different callers (a cron wrapper, an `sbatch`
   template, an operator shell) that each re-assemble the run contract themselves.
2. The browser client has no visible state, no session and no way to be paused or revoked, while the
   collection backend is loopback-only by contract.
3. Durability is asserted per module (idempotent replay, durable-before-ack, manifest-verified exports) but
   nothing proves the whole chain can be restored, and nothing states a MongoDB topology at all.

Each of the three designs attacks exactly one of those, and none of them requires the other two. "Thin
slice" means: the smallest version that can be *verified* with synthetic fixtures and one owner-approved
drill, not the smallest version that can be demoed.

| Design | One-line goal | Smallest verifiable slice |
|---|---|---|
| **A. Headless worker parity** | One bounded worker, one invocation contract, identical behaviour from CLI, cron and `sbatch` | Envelope conformance test + kill/resume test + offline-UI reconciliation test, no cluster needed |
| **B. Firefox pairing and field mode** | A researcher can see, pause, revoke, disconnect and replay a field session on a laptop with no backend | Pairing/revoke/pause state machine tests against a synthetic backend, no live platform |
| **C. Distributed data resilience** | A project-scoped store that survives a member loss and whose backup is proven by restoring it | Restore drill into a throwaway database + immutability + ledger reconciliation, no production data |

---

# Design A — one headless worker, three callers

## A.1 Goal

Define a single **worker invocation contract** such that the same bounded unit of work can be started by
(a) a direct CLI call, (b) cron, and (c) `sbatch` on CSC Roihu, with the same retry, checkpoint,
cancellation and result-reconciliation semantics — including when the research UI is offline for the whole
run.

The unit already exists: `laclaugpt-analysis-worker` (`LaclauGPT-Data-Analysis/src/laclaugpt_data_analysis/contextual_entrypoints.py::worker_main`) claims at most `--max-tasks`, writes canonical results and
exits. Cron starts it through `scripts/run_ai26_laskin.sh`; Roihu starts it through
`scripts/roihu/roihu_submit_ai26_all.sh` and an `sbatch` template. The design does **not** propose a second
binary. It proposes that the three callers stop being three implementations of the same contract.

## A.2 Constraints

| Constraint | Source | Consequence for the design |
|---|---|---|
| The worker is **bounded** — claim N tasks, exit | `docs/AI26_DISTRIBUTED_WORKER.md`; `scripts/run_ai26_laskin.sh` header | No daemon, no scheduler inside the worker. Cron and Slurm remain the schedulers. |
| A no-Redis execution path must remain | `docs/DISTRIBUTED_PROJECT_STORAGE.md` ("Redis is an optional control/messaging plane… not required for direct/synchronous execution") | Checkpoint and cancellation cannot be Redis-only. |
| Workers **fail closed** on any frozen-revision mismatch (project, run, schema, model, public Git SHA, config hash, codebook hash) | `docs/AI26_DISTRIBUTED_WORKER.md`; `laclaugpt-freeze-ai26` in `LaclauGPT-Data-Analysis/src/laclaugpt_data_analysis/freeze_run.py` | Retry must never paper over a revision mismatch: that class is terminal by definition. |
| Durable result before stream acknowledgement | `LaclauGPT-Data-Analysis/docs/REDIS_TASK_WORKER.md` | The ack order is part of the contract, not an implementation detail. |
| Private config lives in a mode-600 file outside Git; the run manifest is written by the installer | `scripts/roihu/ai26_worker.sbatch.example` (`stat -c %a` guard); `scripts/install_ai26_laskin_cron.sh` | The envelope must name a path, never carry a secret value. |
| Slurm kills at the time limit | `#SBATCH --time` in the Roihu templates | The worker needs a deadline it can see *before* the kill, and a `SIGTERM` path that checkpoints. |
| One plan-only precedent exists | `AI26_DRY_RUN`/`LACLAUGPT_DRY_RUN` branch in `scripts/roihu/ai26_full_pipeline.sbatch` | Reuse it as the semantic reference; do not invent a second meaning of "dry run". |

## A.3 Proposed components (design only)

**A.3.1 `WorkerInvocation` — one envelope, three producers.**

A small versioned document (YAML/JSON, `schema_version: 1`) with exactly these semantic fields:

```yaml
project_id: ai26
run_id: <shared run id>
execution: direct | cron | slurm | systemd      # existing env vocabulary
bound:
  max_tasks: 5                                  # hard stop; the worker never exceeds it
  deadline_seconds: 3300                        # soft stop, see A.3.4
lease:
  lease_seconds: 900                            # renewal cadence derived, not guessed
  worker_id: <stable per-caller identity>
checkpoint:
  store: durable | none                         # "none" is legal for a one-shot direct call
retry:
  max_attempts: 3
  transient: [endpoint_unavailable, timeout, rate_limited]
  terminal: [revision_mismatch, schema_invalid, unanalysable_within_budget]
cancellation:
  run_flag: <durable run-document field>        # authoritative
  sentinel_path: <private path, optional>       # Slurm SIGTERM convenience only
result:
  sink: durable                                  # never Redis
  digest: true                                   # see A.3.6
private_config_dir: <path only, never contents>
```

Producers: the CLI builds it from flags; `run_ai26_laskin.sh` builds it from its environment;
`roihu_submit_ai26_all.sh` writes it into the job's private directory and the `sbatch` template passes the
path. **The three producers must be able to produce the same file for the same intent**, and that equality
is a test (A.5.1), not a hope.

**A.3.2 One resolution point.** A single resolver validates the envelope (unknown `execution` refused,
missing private path refused, `deadline_seconds` > lease refused) and is the only code that reads the
process environment. Callers stop reading `LACLAUGPT_*` variables themselves; today each wrapper reads a
different subset, which is why a variable can be honoured by cron and ignored by `sbatch`.

**A.3.3 The bounded cycle, unchanged in order.** Claim → validate frozen revisions → durable idempotency
check → work → persist result → acknowledge. This order is already documented; the design only insists it
is expressed once and asserted by one test rather than re-derived in each wrapper.

**A.3.4 Deadline before kill.** The worker stops claiming new tasks when `now + expected_task_seconds >
deadline`, finishes the in-flight task, checkpoints, and exits with a distinct code. Under Slurm the same
number is derived from `SLURM_JOB_END_TIME` (or the `--time` argument the submit wrapper passed), so a
`TIMEOUT` state becomes rare instead of routine. Under cron the deadline is the next tick minus a margin.

**A.3.5 Checkpoint.** A per-run durable document: last acknowledged idempotency key, per-outcome counters,
attempt counters, and the set of claimed-but-unfinished task ids. Written after every acknowledgement, in
the same durable store as the results. Under `checkpoint.store: none` the worker behaves exactly as today
(each invocation independent), which is what keeps the direct CLI path honest.

**A.3.6 Reconciliation with the UI offline.** The UI must never be the record of what happened. After a
cycle the worker writes a **result digest**: counts per outcome, the idempotency keys touched, the frozen
revision triple, timestamps, exit reason. A separate reconcile step compares three views:

```text
worker digest (what the run says it did)
  vs  durable rows (what the store contains)
  vs  served export (what a dashboard would render)
```

The third view already has an implementation pattern in
`LaclauGPT-Data-Visualization/scripts/ep24/verify_served_export.py` and
`LaclauGPT-Data-Visualization/scripts/ep24/verify_export_manifest.py`; the first two already have
implementations in `scripts/ai26_worker_status.py` (queue/lease health) and
`scripts/compare_ep24_manifests.py` (frozen-manifest comparison). The design is to make the *three-way*
comparison one documented operation, so "the UI was down" cannot be confused with "the work was not done".

**A.3.7 Cancellation, cooperatively and identically.** A durable `cancel_requested` flag on the run
document is the authoritative mechanism and works under all three callers. The Slurm `SIGTERM` handler and
an optional sentinel file only *set* that flag; they never shortcut it. On observing the flag the worker
finishes or releases the in-flight task, writes its digest with `exit_reason: cancelled`, and exits with a
distinct, documented code.

## A.4 Failure modes

| Failure | Today's likely behaviour | Designed behaviour |
|---|---|---|
| Worker killed mid-task | Lease expires; task reclaimable | Lease expiry + durable idempotency check → reclaim produces no second result; checkpoint marks the task unfinished |
| Slurm time limit hit | Job state `TIMEOUT`, in-flight work lost | Deadline check stops claiming early; `SIGTERM` checkpoints; `exit_reason: deadline` |
| Duplicate submission (two `sbatch`, or cron overlapping) | `flock` under cron only; submit wrapper dedupes only against its own view | Single envelope carries `worker_id` + bound; overlapping workers are harmless because claims are leases and results are idempotent |
| Mongo unavailable | Fail closed | Fail closed, and the digest is *not* written — an absent digest is the signal |
| Redis unavailable | Depends on caller | `execution: direct` with `checkpoint.store: durable` must still run; this is the no-Redis path the contract requires |
| Revision drift after `git pull` | Fail closed at task validation | Fail closed; installer refreshes the manifest explicitly (`laclaugpt-freeze-ai26`), never implicitly |
| Model endpoint down / rate limited | Retried ad hoc | Classified transient with bounded attempts; terminal after `max_attempts`, written durably, re-armable via `--rearm-failed` |
| Cancellation requested while the worker is between tasks | Not defined | Flag observed at the task boundary; clean exit with a digest |
| UI offline for the whole run | Untested path | Digest + reconcile make the run auditable without the UI; UI reads state on return, never the queue |
| Operator cannot tell "plan" from "did" | Two dry-run names already coexist | One `--plan` semantic, printed by all three callers |

## A.5 Verification approach (synthetic, no cluster, no production data)

| Test | Fixture | Assertion |
|---|---|---|
| Envelope conformance | Same intent expressed as CLI flags, as cron env, as `sbatch` env | Normalised envelopes are byte-identical; resolver accepts all three |
| Resolver refusals | Missing private path; `deadline_seconds` < lease; unknown `execution` | Refused with a clear message, nothing claimed |
| Cycle order | In-memory durable store + `InMemoryTaskStore` (pattern exists in `docs/REDIS_TASK_WORKER.md`) | Persist happens strictly before acknowledge; a forced ack failure leaves exactly one result |
| Kill/resume | Kill the worker at N checkpoints (after claim, after work, before ack) | No task lost, no duplicate result; checkpoint shows the unfinished task |
| Deadline | Synthetic task that takes longer than the budget | Worker stops claiming at the boundary, exits with the deadline code, digest written |
| Cancellation | Flag set at the task boundary; flag set mid-task | Boundary case exits cleanly; mid-task case finishes or releases the lease — both leave no half-written result |
| Parity | Same task set via direct CLI and via the cron wrapper | Identical claim order and identical digest counters |
| Offline-UI reconcile | Digest + durable rows + synthetic served export, deliberately diverged | Reconcile reports the divergence instead of trusting any one view |
| No-Redis | `messaging_backend: none`, durable checkpoint only | Identical results; no Redis import needed |

**Size (guess, not a measurement):** envelope + resolver + digest S; checkpoint and cancellation M; tests M.
The expensive part is not the code, it is agreeing that cron and `sbatch` hand over authority.

---

# Design B — Firefox pairing, field mode and replay

## B.1 Goal

A researcher on a laptop must be able to see what the collector is doing, pause it, have access revoked,
keep working with **no backend reachable at all**, and later replay what was captured — without any of
those actions becoming an automatic upload to a server.

## B.2 Constraints

| Constraint | Source | Consequence |
|---|---|---|
| The capture backend binds loopback; bridging needs an explicit opt-in | `LaclauGPT-Data-Collection/src/laclaugpt_data_collection/capture_server.py` (`host` guard; `LACLAUGPT_BROWSER_ALLOW_BRIDGE`) | "No backend" is the *normal* case for a WSL2/Windows browser, not an exotic one |
| The extension declares explicit platform hosts, no `<all_urls>` | `browser/firefox/manifest.json` | A study pack can only ever widen the tour within a declared host set |
| Capture forwards response bodies only; no credentials, cookies or history | `browser/firefox/capture.js` header; `docs/EXTENSION_PRIVACY.md` | Any new control channel must carry no session material |
| There is currently **no popup and no visible state** | `manifest.json` declares `browser_action` with `default_title` only | Pause/revoke/disconnect need a UI surface that does not exist yet — the design must justify adding one |
| `/tour` is a `GET` that returns `active`, `date`, `study`, `accounts`, `window`, `timezone` | `capture_server.py` `do_GET` | The tour document is already the study-config projection; it needs a revision and an expiry, not a new concept |
| Navigation never opens a second tab and never closes the last one | `browser/firefox/navigation.js` header | Remote control must not reintroduce tab churn |
| Captures can already be dropped to the Downloads folder and collected later | `LaclauGPT-Data-Collection/scripts/ai26_capture_watch.py` | A durable local outbox has a proven fallback route already |
| Body size is bounded in the extension | `capture.js` `MAX_FALLBACK_BYTES = 8 MiB` | Outbox entries inherit the same cap; replay must be bounded per item |
| Import of Zeeschuimer files is an existing interop path | `docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md` §4; `import_zeeschuimer_record()` | Replay output should be shaped so the same importer can read it |

## B.3 Proposed components (design only)

**B.3.1 Study pack — the offline unit of authority.** A signed, versioned JSON document exported from a
configured checkout (`study`, `collection_id`, `window.start/end`, `timezone`, platform allowlist, tour
rows, `max_capture_bytes`, `pack_expires_at`). It is the only thing that can authorise capture when no
backend exists. Import is explicit and visible. A pack that is expired, unsigned or addressed to another
`collection_id` is refused, not downgraded.

**B.3.2 Pairing — out-of-band, one-time, device-bound.** A short human-transferable pairing code (grouped
characters with a checksum) produced by the local backend and typed into the extension; exchanged exactly
once for a device-bound session key stored in extension storage, bound to `study` + `collection_id` + a
device label. The code expires; the key is revocable server-side; re-pairing is an explicit action that
replaces the old binding. **No credentials and no browser session material are ever part of the exchange.**

**B.3.3 Visible session state.** A popup (a deliberate, justified addition to `manifest.json`) showing:
session name, study, tour position, items captured this session, last error, and three controls —
**Pause**, **Disconnect**, **Forget session**. State is client-authoritative for the *display* and
server-authoritative for *authorisation*: the popup never shows "capturing" when a revocation has been
received.

**B.3.4 Remote tour as a revisioned control document.** Keep `GET /tour` for compatibility. Add
`revision` (monotonic) and `expires_at`. The extension applies a tour only when `revision` increases, so a
stale response can never move a browsing researcher backwards, and stops touring entirely when the document
expires. A **paused** session ignores the tour: pausing means no navigation and no capture, and says so.

**B.3.5 Revoked access.** A revocation list served with the tour response and checked at every control
fetch. On revocation the extension stops capturing immediately, wipes the session key, keeps the outbox
read-only, and shows why. **Offline caveat, stated honestly:** a revoked device that never contacts the
backend cannot be stopped; revocation is enforced at the next control fetch, and the pack's expiry is the
backstop. This must be in the privacy document, not only in the design.

**B.3.6 Disconnect = field mode, not failure.** When the backend is unreachable, the extension switches to
a visibly-labelled field mode: captures go to a local, bounded, append-only outbox (IndexedDB), each entry
carrying `session_id`, a monotonic `nav_index`, `observed_at`, `capture_kind: field`, and the pack id. This
adopts the three data-model ideas the Zeeschuimer assessment already decided to adapt (`nav_index`,
supersede/`overwrite_partial`, visible outbox) — as ideas, in our own code, per `docs/THIRD_PARTY_REUSE.md`
§2.3. Outbox behaviour at the cap is **stop capturing and say so**; never silently evict.

**B.3.7 Replay — explicit, bounded, idempotent.** A researcher-triggered replay when a backend is
reachable again (or via the existing Downloads-folder route for the WSL2 split). Each item is acknowledged
individually; dedupe is by the identity key, so a replay after a partial success is safe. Replay never goes
to a remote server: the target is the researcher's own backend, and the privacy distinction between
"auto-post to my machine" and "auto-upload to a server" is restated in the UI and the privacy document.

## B.4 Failure modes

| Failure | Designed behaviour |
|---|---|
| No backend for days | Field mode with a visible banner; outbox bounded; capture stops at the cap with a message |
| Backend reachable but study window closed | `active: false` in the tour → no navigation, no capture; the popup says "outside study window" |
| Clock skew between laptop and backend | `observed_at` (client) is kept distinct from `captured_at` (server); ordering uses `nav_index`, never wall-clock comparison |
| Browser killed / laptop rebooted | Outbox is durable storage, not memory; the temporary add-on must be reloaded (`scripts/run_capture_browser.sh` exists precisely because it is session-scoped) |
| Session key leaked | Key is device-bound and revocable; revocation is checked at control fetch; re-pairing replaces it |
| Revoked device replays a stale outbox | Replay is refused when the pack is expired or the collection id does not match; items are quarantined, not silently dropped |
| Duplicate replay | Idempotent by identity key; ack carries the canonical record id |
| Pause raced by an in-flight request | Pause takes effect at the next response boundary; the request already intercepted is delivered to the backend **or** written to the outbox — never dropped silently, and the choice is stated in the UI |
| Stale tour moves the researcher backwards | Monotonic `revision`; older revisions ignored |
| MV2 removal in Firefox | The design names MV2/MV3 as an open risk; the control channel and outbox are specified so they do not depend on `webRequestBlocking` alone |
| Prompt injection from captured page text | Page content stays untrusted input; the popup and any agent surface quote and cite, never act on captured text |

## B.5 Verification approach (synthetic, no live platform, no live capture)

| Test | Fixture | Assertion |
|---|---|---|
| Pairing | Synthetic backend issuing a code | Code exchanged once; second use refused; expired code refused |
| Revocation | Backend returns a revocation | Capture stops on the next control fetch; key wiped; outbox becomes read-only |
| Pause | Pause pressed with a request in flight | No capture and no navigation; in-flight item lands in exactly one place |
| Disconnect | Backend unreachable | Field mode entered; outbox grows; banner state matches storage state |
| Outbox cap | Synthetic items to the cap | Capture stops with a message; nothing evicted silently |
| Replay idempotence | Replay the same outbox twice | One canonical record per identity key; second replay acks without writing |
| Stale pack | Expired pack, foreign `collection_id` | Refused; items quarantined |
| Tour monotonicity | Revisions 5 then 3 | Revision 3 ignored |
| Ordering | 20 outbox entries with `nav_index` 0..19 in shuffled arrival order | Stored order equals `nav_index` order |
| Privacy | Request builder inspection over a synthetic capture | No `cookie`/`authorization` header is ever read or forwarded |
| Supersede | Partial then full observation of one post | One record, `supersedes` chain of length 1 |

**Size (guess):** study pack + pairing S; popup state + pause/revoke M; outbox + replay M; tests M.
The licence boundary is fixed by `docs/THIRD_PARTY_REUSE.md` §2.3: ideas only, no MPL-2.0 code.

---

# Design C — distributed data resilience

## C.1 Goal

A project-scoped store that (1) survives the loss of one member without losing an acknowledged write,
(2) uses Redis only for leases and transient status, (3) keeps immutable artifacts in Allas/S3 with a
ledger, (4) treats a backup as unverified until it has been **restored** and checked, and (5) lets a
restricted compute node participate without ever holding a database credential.

## C.2 Constraints

| Constraint | Source | Consequence |
|---|---|---|
| MongoDB is the queryable record plane; Redis is an optional control plane and **never** the authoritative store | `docs/DISTRIBUTED_PROJECT_STORAGE.md` | Leases must be re-derivable from durable state; Redis loss must not lose work |
| Allas/S3 is the object plane under project prefixes | `docs/DISTRIBUTED_PROJECT_STORAGE.md` | Artifacts are addressed per project; cross-project reads are a boundary violation, not a convenience |
| `auto` backend selection must never invent endpoints; `csv` must never touch Mongo | `docs/STORAGE_BACKEND_CONTRACT.md` | A resilience design must not make the local-first profile depend on a cluster |
| Enrichments must never overwrite immutable/raw fields | `docs/STORAGE_BACKEND_CONTRACT.md` | Restore verification must distinguish raw from derived, or it will "repair" raw data |
| Secrets never in Redis documents, example records or object metadata | `docs/DISTRIBUTED_PROJECT_STORAGE.md` | Backup manifests carry hashes and counts, never credentials |
| Restricted projects keep manifests, codebooks, endpoints and paths private and fail closed | `docs/RESTRICTED_ROIHU_REPROCESSING.md` | Restricted nodes get staged inputs, not a connection string |
| The module's exported BSON validator must match the contract | `scripts/verify_mongodb_source_validator.py`; `docs/MONGODB_SOURCE_RECORD_CONTRACT.md` | A restored database that the validator rejects is not a restored database |
| A throwaway-database pattern already exists | `LaclauGPT-Data-Collection/scripts/ai26_jobs_smoke.py` (`laclaugpt_smoke_<uuid>` created and dropped) | Restore drills can reuse the pattern instead of inventing one |

**Gap this design has to name plainly:** the three hub contracts define the *logical* division of planes
and the module environment names, but none of `docs/STORAGE_BACKEND_CONTRACT.md`,
`docs/DISTRIBUTED_PROJECT_STORAGE.md` or `docs/DEPLOYMENT_PROFILES.md` states a topology, a write concern,
a failure-domain rule or a restore procedure. Today the topology is an operational fact that lives only in
private runtime knowledge. That is the thing design C makes explicit and reviewable.

## C.3 Proposed components (design only)

**C.3.1 Project-scoped replica set across approved failure domains.** One replica set per project (or one
set with project-scoped databases and `__`-prefixed collections, as the storage contract already
prescribes), with:

- **three voting members**, one per **approved failure domain** (the list is an owner decision, not a
  design decision — see C.6);
- **majority write concern with journaling** for anything that is a research record, a handoff envelope or
  a review-state change; the same for the reads that feed review decisions, so a reviewer never reviews a
  rolled-back row;
- **no arbiter-only quorum** for writes: an arbiter cannot hold data, so a set that survives on arbiters
  survives on paper;
- a **local-first exception**: the CSV/filesystem profile stays first-class
  (`docs/STORAGE_BACKEND_CONTRACT.md` `csv`), and a single-member set is explicitly *not* called a replica
  set in our documentation.

**C.3.2 Redis: leases and transient status only.** Namespace `laclaugpt:<project>` as already specified.
What may live in Redis: lease ownership, heartbeats, poller status, dead-letter *events*, cache. What may
never live there (already the contract, repeated because resilience is where people break it): results,
review state, the audit log, large payloads, secrets. **A design invariant follows:** every lease must be
reconstructible from durable state — claimed-but-unfinished task ids in the checkpoint document (design
A.3.5) — so losing Redis costs time, not work.

**C.3.3 Object plane: content-addressed and immutable.** Every artifact (raw capture, media, transcript,
frame, export, model output) is stored under a project prefix with identity derived from its content
(`sha256`), and a **ledger row** in Mongo records `key`, `sha256`, `size`, `created_at`, `producer`,
`project_id`, `retention_class`. The same key with different bytes must be refused; overwriting an artifact
is a new object, never an in-place mutation. This formalises what Collection already does in practice
(`media_runner` checksums; `brazil26_consolidate.py` per-file SHA-256; `archive_ai26_attachments.py` to
Allas) and what Visualization already verifies on the read side (`verify_export_manifest.py`).

**C.3.4 Backup-by-restore verification.** A backup is a manifest plus bytes:

```text
backup/<project>/<stamp>/manifest.json    # per-file sha256, per-collection counts, schema/validator id
backup/<project>/<stamp>/<dump files>
```

Verification is **not** "the dump exited 0". It is: restore into a throwaway database named
`laclaugpt_restore_<uuid>`, then assert (a) the per-collection counts match the manifest, (b) the sorted
document ids hash matches the manifest digest, (c) the module's exported validator accepts the restored
collections, (d) a sampled canonical record still traces to its source identity and its object ledger rows,
then drop the throwaway database. A backup with no successful restore is reported as `unverified` and the
age alarm fires — the state must be visible, not inferred.

**C.3.5 Staged execution for restricted nodes.** Two stages with an explicit boundary:

```text
stage 1 (restricted compute node, no network, no credentials)
  read staged input manifest from a local staging dir
  run the work; write outputs + a digest (per-file sha256, counts, run id)

stage 2 (login node or host with network access)
  validate the digest and the frozen-revision triple
  commit results to the durable store under the run id
  register artifact ledger rows
```

The restricted node never receives `LACLAUGPT_MONGODB_URI`; the commit is a distinct, auditable step. This
is the same fail-closed posture as `docs/RESTRICTED_ROIHU_REPROCESSING.md` and the same shape as design
A's digest, deliberately: one reconciliation grammar for both.

**C.3.6 One health surface.** A single read-only command reporting: replica set member state and last
election, write-concern verification for the last N acknowledged writes, lease table summary (reusing
`scripts/ai26_worker_status.py` semantics), ledger reconciliation (Mongo references without objects;
objects without ledger rows; digest mismatches), last verified restore age, and backup age. Read-only, and
it must be safe to run against a production set, which means aggregates only — no payloads, no credentials
(the same discipline as `ai26_worker_status.py`).

## C.4 Failure modes

| Failure | Designed behaviour |
|---|---|
| Primary lost | Election; writers with majority concern either have the write or get an error — an error is "unknown", so the idempotency key decides on retry, never a blind rewrite |
| Split brain / network partition | Odd voting-member count across approved failure domains; the minority side fails writes loudly instead of serving stale research records |
| Laptop/WSL2 member disappears (the common case) | Set continues on two members; when it returns it resyncs. If a laptop cannot be an approved failure domain, it is a client, not a member — the owner decides, in writing |
| Redis evicted or lost | Leases lapse; claims are re-derivable from durable checkpoint state; nothing lost but time |
| Object store quota exhausted | Deferred-capture path already exists (`replay_pending_raw_captures.py`); the design keeps it as the documented recovery, and the ledger shows what is pending |
| Artifact overwrite attempt | Refused by content addressing; the attempt is reported, not silently accepted |
| Restore that "succeeds" but is empty | Counts + id hash + validator all three must pass; an empty restore fails on counts |
| Backup rot (files gone, manifest stale) | Age alarm + last-verified-restore age; `unverified` is a reported state |
| Restricted node gains network by accident | Stage-2-only commit plus fail-closed env assertions: a stage-1 run that finds a Mongo URI set must refuse |
| Schema change lands on some hosts only | Validator per contract (`verify_mongodb_source_validator.py`); a restored or newly joined set member fails closed on mismatch |
| Deletion request vs immutable artifacts | **Open question, flagged rather than answered:** immutability and erasure are in tension. A tombstone/provenance decision is needed before artifacts are declared immutable in a policy document |

## C.5 Verification approach (synthetic and drill-based, never on production data)

| Test | Fixture | Assertion |
|---|---|---|
| Restore drill | Synthetic project database + manifest | Restore into `laclaugpt_restore_<uuid>`; counts, id-hash and validator all match; database dropped afterwards |
| Empty/corrupt restore | Truncated dump, manifest with wrong counts | Reported `failed`, never `verified`; age alarm fires |
| Failover drill (owner-scheduled, non-production set) | Three-node local set | Kill primary; writers reconnect; no duplicate result by idempotency key |
| Immutability | Same key, different bytes | Refused; ledger unchanged |
| Ledger reconciliation | Deliberately orphaned object and orphaned reference | Both reported, neither deleted automatically |
| Redis loss | Stop Redis mid-cycle | Leases lapse and are re-derivable; durable state correct |
| Staged execution | Stage 1 with network blocked | Completes with no Mongo URI; stage 2 rejects a tampered digest |
| Validator gate | Restored collection missing a required field | Validator fails the restore |
| Age alarms | Fixture with old backup and old verified restore | Both alarms fire |

**Size (guess):** ledger + immutability S; restore-verification command M; replica-set topology and
write-concern policy M (mostly an owner decision plus a runbook); staged execution M; drills are ongoing
operational work, not a ticket.

---

# 4. How the three interlock, and what is *not* authorised

**Shared grammar.** Design A's result digest, design B's outbox replay acknowledgement and design C's
stage-1 digest are the same idea at three scales: a run states what it did, and a separate step compares
that statement with what the store and the reader see. Building one reconciliation vocabulary is the
single highest-value piece of the thin slice.

**Sequencing, if a later decision authorises work.** A's envelope and `--plan` are prerequisites for
anything automated on Roihu. B's study pack is independent and can proceed alone. C's restore verification
is independent of A and B and is the cheapest of the three to make real, because the throwaway-database
pattern and the manifest-verification pattern both already exist.

**Explicitly not authorised by this document:**

- no new console command, no schema change to `BrowserCapture`, no `manifest.json` change;
- no MongoDB topology change, no new bucket, no new backup job;
- no cron or Slurm change on any host;
- no implementation of any ticket named in the three assessments;
- no claim that any of the above is scheduled.

**Explicitly deferred:** the `capture_id` identity fix (`docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md` §5)
is a defect, not a design, and must not be bundled into design B; the failure-domain list and the
erasure-versus-immutability decision in design C belong to the owner, not to an agent.

# 5. What these designs do not claim

- No cluster, no replica set, no Allas bucket, no Firefox session and no Slurm job was created, changed or
  run for this document. Nothing here was measured; every size is a guess.
- The current system is not described as broken. Cron-driven bounded workers are appropriate for the
  current load; the designs address *parity* and *provability*, which is a different problem from
  throughput.
- The three designs are alternatives to nothing: none of them replaces
  `docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md` or the canonical data contract.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.

**Plan only. No implementation is authorised by this document.**

AI (愛) - Don't Collapse The Wave Function!
