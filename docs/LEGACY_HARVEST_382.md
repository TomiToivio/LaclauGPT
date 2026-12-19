# Archive inventory and harvest decisions · [#391](https://github.com/TomiToivio/LaclauGPT/issues/391)

Compared the final archive revisions against the active destinations linked below. The filename retains the earlier audit number for stable links.

| Source | Frozen revision | Active destination |
|---|---|---|
| Multimodal Analysis | `5978efc74cf30cd985b4670f133170d2d581c426` | Data Analysis |
| TikTok Scraper | `43a90a6bd22d6c035088b0fcf2d3c42db2961974` | Data Collection |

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

## 2. Modules outside the original snapshot

Eleven root modules of the Multimodal repository are **not** in `PROVENANCE.json`. Each is listed with a
decision. [Analysis #957](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/pull/957) covers eligibility and scope.

| Legacy module | What it does | Decision | Why |
|---|---|---|---|
| `ep24_eligibility.py` | stage eligibility | already ported | `ep24_compat/eligibility.py` supports offline review |
| `ep24_scope.py` | stage selection | already ported | `ep24_compat/scope.py` isolates historical rules |
| `ep24_status_identity.py` | reporting arithmetic | already ported | `ep24_compat/status_identity.py` avoids CLI side effects |
| `roihu_frames.py` | row cleanup and bounded text | defer | Frozen runners retain local helpers. Use `modality_windows.bounded_text` for current windows. No new dataframe dependency. |
| `ep24_logging.py` / `ep24_logs.py` | log conventions | obsolete | `multimodality/logging_setup.py` owns the current convention |
| `ep24_graph_aggregate.py` | cross-video aggregation of the step-8 event layer (#380) | **defer** | EP24-specific analytical output; belongs to the EP24 pipeline package, and Phase 3 analysis is out of scope |
| `ep24_sna_aggregate.py` | cross-video aggregation of social events (#380) | **defer** | same reason; the generic core must stay clean |
| `roihu_discourse_network.py` | step 7 DNA extraction for the Roihu runner | **defer** | superseded by `analytical_strategies/discourse_network_analysis/`; porting would give two DNA implementations |
| `roihu_sna.py` | step 8 SNA for the Roihu runner | **defer** | same: the strategy package is the home, not the runner |
| `source_record.py` | "universal minimal MongoDB source-record contract" (#438) | **already present, obsolete as a module** | the contract lives as `LaclauGPT/schemas/mongodb_source_record_v1.json`; a second Python copy would be a second source of truth |

## 3. TikTok scraper → Data Collection

The entire legacy repository is nineteen files. Its two functional parts are already present and extended:

| Legacy | Destination | State |
|---|---|---|
| `Firefox/manifest.json`, `Firefox/background.js`, `Firefox/content.js` | `browser/firefox/manifest.json`, `background.js`, `content.js` | **present**, extended with `capture.js`, `navigation.js`, `publisher.js` and a phase-1 harness |
| `Node/index.js` (capture service) | `collection/tiktok/` — `scraper.py`, `fetch.py`, `ingest.py`, `database.py`, `handoff.py`, `download.py`, `diagnosis.py`, plus `firefox/` and `firefox_server.py` | **present**, reimplemented in Python and expanded |
| `docs/PHASE_BRANCHING.md` | destination AGENTS/README conventions | **obsolete** — phase-labelled branching is retired (#177) |

No capture-permission, platform-access or analysis-in-Collection change is implied: the destination already
owns those boundaries.

## 4. Archive status and routing

GitHub reported both sources as archived on 19 December 2026. Both cited repositories resolve at their original URLs. No open legacy issues were returned. The notices on the default branches link to the earlier tracker #382. Follow [#391](https://github.com/TomiToivio/LaclauGPT/issues/391) for current work. Preserve the notices in place.

| Source | Reader and agent notices | Destination inventory |
|---|---|---|
| [Multimodal Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) | [README](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/blob/5978efc74cf30cd985b4670f133170d2d581c426/README.md) · [AGENTS](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/blob/5978efc74cf30cd985b4670f133170d2d581c426/AGENTS.md) | [Data Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/0f7b90fb7153958f726eaa7fdd676aa4642cabd4/docs/LEGACY_HARVEST_382.md) |
| [TikTok Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) | [README](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper/blob/43a90a6bd22d6c035088b0fcf2d3c42db2961974/README.md) · [AGENTS](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper/blob/43a90a6bd22d6c035088b0fcf2d3c42db2961974/AGENTS.md) | [Data Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection/blob/e60565fdbea687fe1611bd49242e57b7e9722f51/docs/LEGACY_HARVEST_382.md) |

At hub revision `a52819aa1a3e9f89793670d7851b45d691f19673` and the linked destination baselines, the tracked queue, cron, workflow and dependency files showed no active job targeting either archive. Data Analysis retains two historical Git submodules. Their gitlinks pin commits. Never update them with `--remote`. Registry branch labels describe provenance. The default pipeline requires neither checkout. This review covers repository files only.

## 5. Destination changes for review

- [Analysis #991](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/pull/991) adapts the current-record allowlist in `roihu_postprocess.py` and `tests/test_step5_evidence_packet.py` into optional evidence windows. It checks checkout drift and rejects mutable imports. Prior [round-trip](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/pull/966) and [pipeline tests](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/pull/968) cover the compatibility boundary. Local synthetic checks passed 108 tests.
- [Collection #784](https://github.com/TomiToivio/LaclauGPT-Data-Collection/pull/784) adapts `Firefox/background.js` general-search filtering before native ID deduplication in the canonical TikTok parser. Local synthetic checks passed 32 tests. Keep browser permissions and the approved capture API unchanged. Do not port autonomous browsing loops.
- Both ports use Tomi Toivio / LaclauGPT sources. All five repositories have byte-identical CC0 1.0 license texts. Default phases remain technical preprocessing, multimodal social semiotics and discourse theory. Additional methods stay opt-in.

Collaboratively maintained by Tomi Toivio + LaclauGPT + Language + Internet.

AI (愛) - Don't Collapse The Wave Function!
