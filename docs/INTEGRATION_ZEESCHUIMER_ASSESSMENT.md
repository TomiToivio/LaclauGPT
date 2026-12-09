---
document: docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md
status: research assessment — no implementation
issue: "#264"
upstream: https://github.com/digitalmethodsinitiative/zeeschuimer
upstream_commit: 1df252be7296
upstream_date: 2026-11-18
upstream_licence: MPL-2.0
accessed: 2026-12-09
owner: Tomi Toivio
---

# Zeeschuimer vs the LaclauGPT Firefox extension: capture, ordering, ingestion

Assessment for #264. Zeeschuimer is the Digital Methods Initiative's browser extension that captures
social-media items **while a human browses**, stores them locally in the browser, and exports them as NDJSON
or CSV or hands them to a 4CAT instance on explicit request. It never uploads on its own.

Read at commit `1df252be7296` (2026-11-18), `manifest.json` version 1.14.4. Our side is
`LaclauGPT-Data-Collection/browser/firefox/` (715 lines across five scripts) plus the transport contract in
`src/laclaugpt_data_collection/capture.py` and `capture_server.py`.

**Bottom line:** the two extensions solve different problems. Ours is a *streaming* collector: intercept the
platform's own API response, forward it byte-for-byte to a local backend, parse server-side. Zeeschuimer is a
*fieldwork notebook*: parse in the browser, keep an ordered, deduplicated local record of what the researcher
saw, and let them decide when to hand it over. What we lack is not a parser — it is **observation order, a
session boundary, and a visible record**.

## 1. What Zeeschuimer is, in files

| Concern | File |
|---|---|
| Manifest, permissions, background script list | `manifest.json` (MV2; `webRequest`, `webRequestBlocking`, `webNavigation`, `<all_urls>`, `storage`, `downloads`, `activeTab`, `tabs`, `unlimitedStorage`; `incognito: not_allowed`) |
| Capture engine, storage, dedup, export | `js/zs-background.js` (~1400 lines; Dexie database `zeeschuimer-items`) |
| Shared helpers | `js/lib.js` (`traverse_data`, `wrap_for_map_item`, `py_get`, `value_or_missing`, `readable_url`, `formatUtcTimestamp`) |
| Platform modules (15) | `modules/*.js`: tiktok, tiktok-comments, instagram, 9gag, imgur, douyin, truth, threads, pinterest, rednote, rednote-comments, twitter, gab, weibo, weibo-comments |
| Module registration | `modules/_loader.js` (dynamic `import()` of each module, then `zeeschuimer.register_module(...)`) |

The module contract is small and worth copying as a *design*, not as code:

```js
export const MODULE_NAME = 'TikTok';          // display name
export const DOMAIN = 'tiktok.com';           // which host it claims
export function capture(response, source_platform_url, source_url) { /* → items[] */ }
export function map_item(item) { /* optional: flat 4CAT-ready row */ }
// optional: MODULE_ID (several modules per domain), overwrite_partial, TOOLTIP
```

`overwrite_partial` is the interesting one: a module may declare that an incoming item should replace an
existing item captured earlier from a partial page (an Instagram reel opened from the grid has no caption;
the same reel opened directly does). The backend then routes the update to the same navigation index.

## 2. The data model difference

`js/zs-background.js` opens a Dexie database with four stores:

| Store | Schema | Purpose |
|---|---|---|
| `items` | `++id, item_id, nav_index, source_platform, last_updated, [item_id+source_platform+last_updated]` | one row per captured item, ordered by navigation |
| `uploads` | `++id` | queued/completed handoffs (4CAT or file) |
| `nav` | `++id, tab_id, session` | per-tab, per-session position counter |
| `settings` | `key` | instance URL, options |

`nav_index` is a string `session:tab:index` that increments as the researcher navigates. It is the only
thing that makes "the order in which I saw these posts" reconstructible, and it is what deduplication is
keyed on together with `item_id` and `last_updated`.

Our capture contract has no equivalent. `BrowserCapture` in
`src/laclaugpt_data_collection/capture.py:29-62` carries `schema_version`, `source_url`, `platform`,
`captured_at`, `collection_method`, `post_id`, `author`, `text`, `media_urls`, `api_url`, `raw` — and
`capture_id = sha256(platform, source_url, post_id, api_url)`.

Three consequences:

1. **Order is lost.** `captured_at` timestamps the request, not the researcher's path; without a session and
   a monotonic index there is no way to say "this post was seen before that one", which is what makes
   digital ethnography traceable rather than a bag of records.
2. **The identity hash includes the API URL.** The same post seen from a listing page and from its own page
   yields two different `capture_id` values, so the same observation can enter twice. Zeeschuimer's key
   (`item_id` + platform + recency) does not have this problem because it does not include the request URL.
3. **No notion of a session.** `/capture` accepts a payload, `/status` reports the collector state; there is
   no session identifier, so a field session cannot be bounded, named, exported or audited as a unit.

## 3. The handoff, and why ours differs

Zeeschuimer's export is explicit: NDJSON file, CSV file, or "to 4CAT" — the user types the 4CAT URL into the
extension, presses a button, and a dataset is created from the uploaded items. The README states it plainly:
"the extension does not interfere with your normal browsing and never uploads data automatically".

Our extension posts to a local backend (`http://127.0.0.1:8765` by default) continuously while capture is
enabled, with `POST /capture`, `/media-capture` and `/publisher` handled in
`src/laclaugpt_data_collection/capture_server.py:360-465`. That is a **deliberate difference**: it is a
streaming collector for a study with a fixed source inventory, not a personal browsing log. The difference
has to be stated in the interface and in the privacy document (`docs/EXTENSION_PRIVACY.md`), because "never
uploads automatically" is the property that makes such an extension ethically defensible, and ours does.

The defensible version of "auto-post" is: **auto-post to the researcher's own machine, within a named
session that a human started and can see, with an outbox the researcher can inspect.** That is not the same
as auto-upload to a server, and the wording must not blur them.

## 4. Decisions

| Element | Decision | Reason |
|---|---|---|
| `nav_index` ordering (`session:tab:index`) | **adapt** | cheapest way to make observation order and dedup correct; independent re-implementation of a data-model idea, no code copied |
| `overwrite_partial` semantics | **adapt** | captures the real case (partial page → full page) without a second duplicate record |
| `upload` queue with explicit handoff | **adapt** as a visible outbox | user-visible, bounded, retryable; matches the "bounded local outbox" in the issue |
| Per-platform JS parsers | **reject** | our parsing is server-side in Python and stays there: one place for the map_item discipline, one place to test |
| Client-side storage of full item payloads | **reject** | duplicates the corpus in the browser; our records live in the canonical store |
| `<all_urls>` permission | **reject** | our manifest lists explicit platform hosts; keep it that way |
| NDJSON import of Zeeschuimer files | **interop** (exists) | `import_zeeschuimer_record()` in `integrations/interoperability.py:227`; add CSV and a conformance fixture |
| 4CAT handoff | **interop** | via the 4CAT export/import format in `docs/INTEGRATION_4CAT_ASSESSMENT.md`, not by implementing their upload endpoint |

## 5. Proposed ingestion contract (design only)

Minimal additions to `BrowserCapture`, all optional so existing callers keep working:

```yaml
session_id: string|null        # server-issued at session start, or a client-generated uuid4 with prefix
nav_index: integer|null        # monotonic per (session_id, tab_id)
tab_id: string|null
observed_at: string            # ISO-8601 client clock, distinct from captured_at (server clock)
capture_kind: stream|field     # stream = API response interception; field = researcher-driven page view
supersedes: string|null        # capture_id of the partial observation this one replaces
```

`capture_id` should then be `sha256(platform, post_id)` when a `post_id` exists, falling back to
`sha256(platform, source_url)` — deliberately excluding `api_url`, so that re-observation is an update, not
a duplicate. This is a schema change with a migration consequence for existing rows; it belongs in its own
ticket, not in this research note.

Server side, ingestion stays idempotent: a repeated `capture_id` updates `observed_at`/`nav_index` and
records a `supersedes` chain rather than writing a second record, and the acknowledgement carries the
canonical record id so the extension can show what happened.

## 6. Threat model (for the record; no implementation here)

| Asset | Threat | Control |
|---|---|---|
| Researcher session | extension silently capturing unrelated browsing | explicit domain allowlist; capture off by default; visible indicator; per-session start/stop with a named session |
| Credentials and cookies | capture of authenticated state | never read cookies or `Authorization` headers; our capture layer already forwards response bodies only, and this must be tested |
| Ingested page content | prompt injection into a Hermes-guided session | page content is untrusted input: never treated as instructions; agent turns that consume captures must quote-and-cite, and the model must not act on text found in a capture |
| Local backend | another local process posting captures | loopback bind, no CORS wildcard, session token issued per session, size caps (`MAX_FALLBACK_BYTES = 8 MiB` exists in our `capture.js`) |
| Remote bot navigation (planned) | arbitrary remote execution | expiring scoped tokens, domain allowlist, human approval for privileged actions, full audit log |
| Researcher notes | leakage into a model provider | notes are private by default and never sent to an external model service without explicit action |

Ethics review in one paragraph: capture is lawful only where the researcher has a legitimate basis for the
site and the material; the extension must not defeat access controls, CAPTCHAs or paywalls; observed content
stays in the project scope it was collected for; field notes are separated from raw observations; and the
session record is the audit trail. This follows the position already written in `docs/DATA_PUBLICATION_POLICY.md`
and adds nothing that contradicts it.

## 7. Test plan (synthetic, no live capture)

| Test | Fixture | Assertion |
|---|---|---|
| Ordering | 20 synthetic captures with `nav_index` 0..19 in shuffled arrival order | stored order equals `nav_index` order |
| Supersede | partial capture then full capture of the same `post_id` | one record, `supersedes` chain of length 1, no duplicate |
| Dedup key change | same post from listing and detail page | one canonical record (regression test for the `api_url` problem) |
| Outbox retry | backend returns 503 twice then 200 | capture delivered once, retry count recorded, no duplicate |
| Session boundary | two sessions, same post | two observations, linked, not merged |
| Parser conformance | recorded Zeeschuimer NDJSON fixtures for tiktok/instagram/twitter | our importer reproduces the same field projection as before the change |
| Privacy | payload with `cookie`/`authorization` keys in `raw` | rejected at the boundary, never stored |

## 8. Proposed incremental tickets

| # | Ticket | Size | Notes |
|---|---|---|---|
| A | `session_id` + `nav_index` + `observed_at` in `BrowserCapture`, with migration and order/dedup tests | M | touches the canonical capture schema; needs approval |
| B | `capture_id` identity fix (`post_id`-keyed, `api_url` excluded) + duplicate regression test | S | do first, it is a defect not a feature |
| C | Visible capture state in the extension (on/off, session name, item count, last error) | S | UI only |
| D | Supersede/outbox semantics in the server (`supersedes`, retry, ack with record id) | M | after A |
| E | Zeeschuimer NDJSON/CSV import conformance fixtures | S | tests the existing importer |
| F | Threat-model document + allowlist enforcement test (no behaviour change) | S | security doc, not code |

B is a bug fix and should be considered independently of the rest. A and D are the real work. C and F are
small and improve defensibility immediately.

## 9. What this document does not claim

- No live capture was run against any platform; every claim about Zeeschuimer is from source at
  `1df252be7296`, and every claim about our extension from the files named above.
- It does not claim our current design is wrong. Streaming capture to a local backend is appropriate for a
  study with a fixed source inventory; what it lacks is fieldwork traceability, which is what A–D add.
- The "Instagram partial page" example is Zeeschuimer's own documented case (`modules/instagram.js` TOOLTIP
  and `overwrite_partial`); it is not evidence about Instagram's behaviour today.
---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT. The tickets proposed here are proposals and require
human approval of scope before any implementation.
