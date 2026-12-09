---
document: docs/INTEGRATION_4CAT_ASSESSMENT.md
status: research assessment — no implementation
issue: "#263"
upstream: https://github.com/digitalmethodsinitiative/4cat
upstream_commit: aef743a56784
upstream_date: 2026-12-09
upstream_licence: MPL-2.0
accessed: 2026-12-09
owner: Tomi Toivio
---

# 4CAT: reusable pieces, interop surface and decisions

Assessment for #263. 4CAT is the Digital Methods Initiative's capture-and-analysis toolkit: a Flask web
application over a Postgres-documented corpus of *datasets*, where collection is done by **datasources**
and analysis by **processors**, both discovered at startup as separate Python modules.

Read at commit `aef743a56784` (2026-12-09), `VERSION` = 1.53. Everything below is from that checkout; the
`file:line` references can be re-checked with `git -C 4cat show aef743a56784:<path>`.

**Bottom line:** do not fork, do not vendor, do not copy code. 4CAT publishes its own dataset export
format, which is the contract worth implementing on both sides — we already read rows from it; the missing
piece is the ZIP envelope. The genuinely reusable ideas are methodological, not legal to lift: the
missing-versus-null mapping discipline and the "one module per source/processor" registration pattern.

## 1. What 4CAT is, in files

| Concern | File |
|---|---|
| Worker scheduling, job polling | `backend/lib/manager.py` (`WorkerManager`), `common/lib/job.py`, `common/lib/queue.py` |
| Base classes | `common/lib/fourcat_module.py`, `backend/lib/worker.py` (`BasicWorker`), `backend/lib/processor.py` (`BasicProcessor`), `backend/lib/search.py` (`Search`) |
| Module discovery | `common/lib/module_loader.py` (`ModuleCollector`, scans `processors/`, `datasources/`, `backend/workers/`, extensions) |
| Dataset object, lineage | `common/lib/dataset.py` (`DataSet`, `key_parent`, `parameters`, `result_file`, status types) |
| Field mapping contract | `common/lib/item_mapping.py` (`MissingMappedField`, `value_or_missing`, `MappedItem`, `DatasetItem`) |
| Database schema | `backend/database.sql` (`jobs`, `datasets`, `datasets_owners`, `annotations`, `metrics`, `users`, `access_tokens`) |
| Front end / API | `webtool/views/api_tool.py`, `api_standalone.py`, `views_dataset.py`, `views_admin.py` |
| Config | `common/config_manager.py` (INI + `settings` table + memcached) |
| Design principles | repository `AGENTS.md`: modularity, transparency, traceability |

Two structural facts matter for us. First, a processor is a class with `type`, `category`, `title`,
`description`, `extension`, `get_options()` and `process()` — options are declared as data and rendered by
the web UI. Second, a dataset is a row with `key_parent`, so an analysis of an analysis is a **child
dataset**: lineage is the primary key chain, not a log.

## 2. Datasources (28 directories, one module each)

Verified from `datasources/*/` at the pinned commit:

| Kind | Datasources |
|---|---|
| Platform collection | `bsky`, `telegram`, `tiktok`, `tiktok_comments`, `tiktok_urls`, `truthsocial`, `gab`, `threads`, `instagram`, `facebook`, `weibo`, `weibo_comments`, `xiaohongshu`, `xiaohongshu_comments`, `douyin`, `vk`, `tumblr`, `pinterest`, `imgur`, `ninegag`, `linkedin`, `douban`, `twitterv2` |
| Import only | `fourcat_import` (4CAT URL or ZIP), `media_import`, `upload` (CSV and formats), `twitter-import`, `audio_to_text`, `test` |

Against our own collectors (`LaclauGPT-Data-Collection/src/laclaugpt_data_collection/collectors/platforms/`)
the useful comparison is narrow:

| Capability | 4CAT | LaclauGPT today | Decision |
|---|---|---|---|
| TikTok capture incl. comments, user and challenge details | `datasources/tiktok*` | `collectors/platforms/tiktok.py`, `tiktok_extras.py`, browser capture | **keep ours**; ours is the study-specific path |
| Bluesky | `datasources/bsky` | none | **research spike** (separate ticket, not this one) |
| Telegram | `datasources/telegram` | none | **research spike** |
| Threads / Weibo / Xiaohongshu / Truth Social / Gab | present | none | **reject for now** — no AI26/FI27 need |
| 4CAT dataset import | `datasources/fourcat_import` | row-level adapter only | **interop** (§4) |
| CSV / media import | `datasources/upload`, `media_import` | `import_*` in `integrations/interoperability.py` | **interop**, extend formats |

4CAT's own `is_from_zeeschuimer = True` marker (`common/lib/module_loader.py:483`) is how a datasource
declares that it accepts Zeeschuimer uploads; the repository also ships a map_item sync CI
(`helper-scripts/map_item/`, `.github/workflows/zeeschuimer_map_item_sync.yml`). That pairing — one parser
definition shared by the extension's target and the server's import — is the pattern our #264 work should
imitate, not the code.

## 3. Processors (120 files in 12 categories)

Counts by directory at the pinned commit: `visualisation` 26, `conversion` 16, `networks` 13,
`text-analysis` 13, `machine_learning` 11, `metrics` 11, `twitter` 10, `filtering` 9, `presets` 6,
`statistics` 4, `audio` 1, plus the category index.

The processors that intersect our pipeline, and what we already have:

| 4CAT processor | Path | Our counterpart | Decision |
|---|---|---|---|
| `url-network` (URL co-occurrence) | `processors/networks/colink_urls.py` | none in Data-Analysis; arena link analysis is manual | **adapt the construct** (co-link networks, cf. DMI IssueCrawler, `literature/dmi-2026-corpus.md`) |
| `quote-network` (reply network) | `processors/networks/quote_network.py` | `author_day_edges.py`, `sna_relations()` in `analytical_graph_export.py` | **reject** — ours is evidence-linked to canonical records |
| `coword`/`cotag`/`hashtag-user` networks | `processors/networks/*.py` | `network.py` projections | **reject** — ours are typology-aware |
| `tfidf`, `collocations`, `vectorise-tokens` | `processors/text-analysis/*.py` | Data-Analysis text stage (TOMI-LOCKED) | **reject** — locked core, and no licence to touch it |
| `generate-embeddings`, `similar-word2vec` | `processors/text-analysis/*.py` | `rag` + strategies embeddings | **reject** |
| `llm-prompter`, `text-from-image`, `blip2-image-caption`, `clip_categorize_images` | `processors/machine_learning/*.py` | multimodal analysis repo | **reject** — separate multimodality module |
| `export-datasets` | `processors/conversion/export_datasets.py` | `write_records(projection="4cat")` | **interop** (§4) |
| `upload_annotations`, `annotation_metadata` | `processors/conversion/*`, `processors/metrics/annotation_metadata.py` | `HumanReview`, `ValidationStatus` | **interop** (§4) |
| `ndjson_to_csv`, `csv_to_json`, `split_by_thread`, `stringify` | `processors/conversion/*` | trivial in our code | **reimplement** only where needed |
| `video_frames`, `video_scene_detector`, `download_images` | `processors/visualisation/*` | multimodal repo | **reject** |

The pattern behind the rejections is consistent: 4CAT analyses are dataset-shaped (a table in, a table
out), while every LaclauGPT derived object has to stay attached to a canonical record, an evidence span and
a review state. A processor that returns a CSV cannot satisfy `docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md`.

## 4. The interop surface that is worth building

4CAT's own export is a ZIP built by `processors/conversion/export_datasets.py`:

```
<top_dataset_key>_metadata.json      # dataset.get_metadata()
<result file>.csv|.ndjson|.zip       # the dataset itself
<top_dataset_key>.log                # the processor log
export.log                           # what was included / skipped
```

It walks the dataset **and all finished children**, skips unfinished or empty datasets, and sets the
export to expire after one day. `datasources/fourcat_import/import_4cat.py` reads that ZIP (or fetches the
same dataset from another 4CAT by URL) and requires **both servers to run the same 4CAT version**.

Our current adapter is row-level only: `import_4cat_record()` and `export_4cat_projection()` in
`LaclauGPT-Data-Collection/src/laclaugpt_data_collection/integrations/interoperability.py:144,205`, plus
`read_external_records(path, tool="4cat")` and `write_records(..., projection="4cat")`. It accepts a flat
row with alias-tolerant column names and preserves the whole row in `raw_capture.payload`. What it does not
do is read the ZIP envelope: the `_metadata.json`, the parent/child relation between a dataset and its
analysis children, or the log.

Decision: **implement the envelope reader, and emit a conforming envelope.** That gives bidirectional
interoperability without touching 4CAT's code, and it is exactly what the issue asks for ("consider an
optional upstream export processor rather than forking 4CAT" — the answer is that no upstream processor is
needed at all, because their exporter already produces the format).

Concretely, on our side:

1. **Import**: accept a 4CAT export ZIP; for each `*_metadata.json`, create one canonical record per row,
   and keep `dataset_key`, `key_parent` and the processor `type` as `source_native_ids` plus a
   `provenance` entry — a derived 4CAT dataset is a projection, and the provenance has to say so.
2. **Export**: write the same four-part structure for a project-scoped selection, with our provenance in
   `_metadata.json`, so a 4CAT instance can import our export with its own importer.
3. **Guard**: never import an analysis child without its parent dataset; if the parent is missing from the
   ZIP, record the import as partial and refuse to promote review state.

## 5. The two methodological assets

**Missing is not zero.** `common/lib/item_mapping.py` distinguishes `MissingMappedField` from an actual
null or a zero, and the repository's `AGENTS.md` states the rule: an absent key means the source told us
nothing; zero, empty string and false are values the source did send. Our normalisation currently treats
absent and empty the same way in places. The **rule** is reusable (and is a research-quality issue, not a
licencing one): a field that was never sent must not appear in the corpus as an empty string, because later
stages cannot tell the difference and the loss is silent. Note the concrete case they document: Instagram
reports a small fabricated like count on posts whose likes are hidden, revealed only by
`like_and_view_counts_disabled`.

**Traceability by construction.** Their three principles — modularity, transparency, traceability — are
implemented as (a) one module per source/processor, (b) processor descriptions rendered in the UI, and
(c) `key_parent` chains. We have (a) and (c) in different shapes; we have no user-facing statement of what
a given stage did. That is a documentation gap, not a code gap, and it belongs to #244/#247 rather than
here.

## 6. Licence and dependency assessment

- **4CAT is MPL-2.0** (`LICENSE`, `Copyright (c) 2018-2023, Open Intelligence Lab`), with a separate
  `LICENSE-3PARTY` for bundled components. MPL-2.0 is file-level copyleft: an MPL file may be combined into
  a larger work under other terms **provided the MPL file keeps its licence and notices**. Our repositories
  are **CC0-1.0**, so any copied file would remain MPL-2.0 and would have to be marked as such, file by
  file. Because every reuse decision here is `interop` or `reject`, **no MPL code enters our tree**, and no
  notice obligation is triggered. This assessment must be repeated if that changes.
- Runtime dependencies we would inherit only if we ran 4CAT: Python ≥ 3.11, Postgres, memcached, Flask,
  Gunicorn. None of these are in our stack. We are not deploying 4CAT, so the dependency surface is zero.
- The export format itself (a ZIP of JSON/CSV/NDJSON with a log) is not a protected work; the field names
  are facts about their output, and re-implementing a reader for a published format is not copying.

## 7. Limits of the method

Importing a 4CAT dataset imports **someone else's analysis**, including their tokenisation, their
deduplication and their missing-data decisions. It must never be presented as our collection. The canonical
contract already has the vocabulary for this (`collection_method="external-import"`, `collector="4cat"`);
what is missing is a rule that derived 4CAT analyses are stored as **provenance-tagged projections**, never
as core analysis output, and that our own stages can be run on the imported raw rows if they are to be
compared.

## 8. Test plan (synthetic only)

| Test | Fixture | Assertion |
|---|---|---|
| ZIP import | Hand-built ZIP: one parent `*_metadata.json` + NDJSON + one child | N canonical records; parent/child relation and processor `type` preserved in provenance |
| Missing parent | ZIP with a child only | import marked partial; review state not promoted |
| Missing vs null vs zero | Row with the key absent, with `null`, and with `0` | three distinct outcomes, no silent empty string |
| Export → import round trip | 50 canonical records | field-for-field equality of the projection, `laclau…schema_version` intact |
| Duplicate import | Same ZIP twice | second import is idempotent (no duplicate records by `source_url`) |
| Version guard | `_metadata.json` with an unknown schema version | refused with a clear error, nothing written |

No live 4CAT instance is required for any of these; the format is documented by its own writer.

## 9. Proposed incremental tickets (each needs Tomi's approval before implementation)

| # | Ticket | Size | Depends on |
|---|---|---|---|
| A | 4CAT export ZIP reader: envelope, parent/child, provenance tags | S | — |
| B | Conforming 4CAT export writer for a project-scoped selection | S | A (shared schema module) |
| C | Missing-vs-null-vs-zero mapping rule in normalisation, with the three-value test | S | — |
| D | Annotation interchange: 4CAT `annotations` ↔ our `HumanReview`/`ValidationState` | M | A |
| E | Co-link URL network as an optional strategy input (DMI construct, not 4CAT code) | M | — |
| F | Bluesky / Telegram collection spike (capability only, no 4CAT code) | M | #264 |

A and C are independent and small; B is pointless without a consumer, so it follows A. D is deliberately
last because it is the only one that touches review semantics.

## 10. What this document does not claim

- It does not claim 4CAT's processors are correct or better than ours; only what they do and whether the
  code is reusable.
- It does not verify 4CAT at runtime: no instance was installed, no processor was executed. Claims are
  about source code at `aef743a56784`.
- The version-compatibility requirement for cross-server import is 4CAT's own statement in
  `datasources/fourcat_import/import_4cat.py`; it is not tested here.
---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT. The tickets proposed here are proposals and require
human approval of scope before any implementation.
