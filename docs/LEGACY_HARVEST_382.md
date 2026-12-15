# Legacy harvest and retirement audit (#382)

**Status:** audit record. Read-only inspection of both legacy repositories at pinned revisions, compared
against the active destinations. No code was copied in this pass; the ports that exist were landed earlier
with per-file provenance, and that record is the evidence below.

| Legacy source | Pinned | Active destination |
|---|---|---|
| `LaclauGPT-Multimodal-Analysis` | `7655b88db000` (2026-12-15T05:09Z) | `LaclauGPT-Data-Analysis` |
| `LaclauGPT-TikTok-Scraper` | `e7b819574d1b` (2026-12-14T16:04Z) | `LaclauGPT-Data-Collection` |

## 1. What the destination already records

`LaclauGPT-Data-Analysis/src/laclaugpt_data_analysis/pipelines/ep24/PROVENANCE.json` lists **91 harvested
files** with, per file, the source name, byte count, destination path and SHA-256. That file is the harvest
receipt: a copy without provenance would be indistinguishable from an original, and this one is not.

Supporting evidence of the port:

- `pipelines/ep24/src/` — 91 modules including `asr_backend.py`, the `ep24_*` pipeline set and the `roihu_*`
  stage runners;
- `multimodality/` — 83 files, the successor of the legacy `social_semiotics/` package
  (`allas.py`, `import_sources.py`, `input.schema.json` all present);
- `analytical_strategies/discourse_network_analysis/` — the DNA successor, with a feature-parity document.

## 2. Legacy modules with no destination equivalent

Eleven root modules of the Multimodal repository are **not** in `PROVENANCE.json`. Each is listed with a
decision, and none was ported in this pass:

| Legacy module | What it does | Decision | Why |
|---|---|---|---|
| `ep24_eligibility.py` | non-blocking stage eligibility (#342): a partial upstream stage no longer halts the run | **port** — recommended next | a real defect fix, not a method; needs destination tests on the stage runner |
| `ep24_scope.py` | the set of active numbered stages (#380) | **port** — recommended next | pipeline configuration, small and testable |
| `ep24_status_identity.py` | status-tool identity arithmetic, split out of a CLI's import side effects | **port** — recommended next | pure helper; removing import side effects is always safe to add |
| `roihu_frames.py` | pure helpers (`_clean_document`, `_bounded`) duplicated across two runners | **port** — recommended next | pure functions with no I/O; duplication is the only cost today |
| `ep24_logging.py` / `ep24_logs.py` | one log directory and filename convention (#324) | **adapt** | the legacy pair is two versions of one idea; merging them is a review decision, not a copy |
| `ep24_graph_aggregate.py` | cross-video aggregation of the step-8 event layer (#380) | **defer** | EP24-specific analytical output; belongs to the EP24 pipeline package, and Phase 3 analysis is out of scope |
| `ep24_sna_aggregate.py` | cross-video aggregation of social events (#380) | **defer** | same reason; the generic core must stay clean |
| `roihu_discourse_network.py` | step 7 DNA extraction for the Roihu runner | **defer** | superseded by `analytical_strategies/discourse_network_analysis/`; porting would give two DNA implementations |
| `roihu_sna.py` | step 8 SNA for the Roihu runner | **defer** | same: the strategy package is the home, not the runner |
| `source_record.py` | "universal minimal MongoDB source-record contract" (#438) | **already present, obsolete as a module** | the contract lives as `LaclauGPT/schemas/mongodb_source_record_v1.json`; a second Python copy would be a second source of truth |

The four "port" items are small, pure and testable, which is why they are recommended; they are not done here
because each needs a destination-side test and a review, and the December priorities take precedence over
optional legacy enhancement.

## 3. TikTok scraper → Data Collection

The entire legacy repository is nineteen files. Its two functional parts are already present and extended:

| Legacy | Destination | State |
|---|---|---|
| `Firefox/manifest.json`, `Firefox/background.js`, `Firefox/content.js` | `browser/firefox/manifest.json`, `background.js`, `content.js` | **present**, extended with `capture.js`, `navigation.js`, `publisher.js` and a phase-1 harness |
| `Node/index.js` (capture service) | `collection/tiktok/` — `scraper.py`, `fetch.py`, `ingest.py`, `database.py`, `handoff.py`, `download.py`, `diagnosis.py`, plus `firefox/` and `firefox_server.py` | **present**, reimplemented in Python and expanded |
| `docs/PHASE_BRANCHING.md` | destination AGENTS/README conventions | **obsolete** — phase-labelled branching is retired (#177) |

No capture-permission, platform-access or analysis-in-Collection change is implied: the destination already
owns those boundaries.

## 4. Routing and dependency audit

- **Active Hermes cron jobs: 17, of which 0 reference either legacy repository.** The only mentions in the
  cron tree are in archived *output logs* from 2026-12-12, which are history, not configuration.
- **No systemd unit and no crontab entry on this host references either repository.**
- The umbrella `AGENTS.md` routes all work to the active repositories; this document is the pointer for why.

## 5. Archival notices

Not duplicated here: both repositories already have an open, reviewed PR adding the ARCHIVED LEGACY notice to
`README.md` and `AGENTS.md` — Multimodal **#461**, TikTok **#39**. Merging them is the notice step; this
document is the harvest step beside it.

## 6. What remains, and who can do it

| Item | Owner |
|---|---|
| Merge the two archival-notice PRs (#461, #39) | maintenance review |
| Port the four recommended modules, each with destination tests | a later reviewed change per module |
| Decide the `ep24_logging` / `ep24_logs` merge | code review |
| Archive both repositories in GitHub settings | **owner** — a settings change with no agent substitute; do not claim it as done |

## 7. Explicitly not done

No repository renamed, deleted, rewritten or relocated. No dataset, credential, private configuration or
restricted EP24 material imported. Nothing in the legacy repositories was edited by this audit; the notices
belong to the two PRs named above.

---

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective intelligence
assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**. Tomi Toivio remains
responsible for scientific decisions and final text; agent contributions are proposals subject to human review.

LaclauGPT
