# Umbrella-framing review comments on LaclauGPT_Ideological_Contestation_Over_AI.md

**Status:** proposed, 2026-12-11; agent comments for Tomi. Manuscript untouched.
**Scope:** comment-only review anchored to the draft on `main`
(`LaclauGPT_Ideological_Contestation_Over_AI.md`, 44,744 bytes / 269 lines).
**Directive:** AI26 is now the umbrella project including EP24 and FI27; the umbrella will be used
to reprocess the EP24 dataset and other old datasets. Data Steward best practice and
University of Helsinki / EU rules apply; EP24 data stays strictly in
`TomiToivio/LaclauGPT-Private`.
**Companion work:** entity-layer acceptance spec merged via #315; sibling comments on #313
(current §3.3, §4.1, §4.2, §4.4). This note adds the umbrella/source-manifest grounding only and
does not repeat those.

---

## C1. Abstract and §3.3 — "development context" will already be historical soon

The abstract and §3.3 (lines 121–123) position the EP24-era work exclusively as development
context ("An earlier version supported the collection and analysis of TikTok and Instagram
material concerning the 2024 European Parliament elections", "These development experiences
motivate the revised design, but they do not demonstrate its accuracy").

Under the umbrella directive EP24 is not only past context: the EP24 dataset is slated to be
**reprocessed** with the revised pipeline, and "other old datasets" follow. Two consequences for
the text, as a framing comment (no edit):

1. The temporal claim will be misleading within months. It may be better to state the intended
   use prospectively — e.g. that EP24 and earlier material are candidates for a declared
   *transfer or retrospective application*, not part of the primary AI-contestation validation
   sample — or to leave the sentence as-is only if "development context, not evidence" stays the
   documented status of EP24 until an authorized reprocessing run exists.
2. The umbrella naming must not silently upgrade EP24 from "context" to "validated evidence."
   The paper already says this (line 39 and §3.3); the comment is to keep it true as reprocessing
   begins. A retrospective application needs its own declared sample, permissions record and
   transfer framing (§4.2), and it is not the same claim as the AI-contestation evaluation.

## C2. §4.1 — the deployed source mix already differs from the EP24-era description

The draft's §3.3 describes the earlier work with "candidate accounts, election-related hashtags,
and search queries" (TikTok/Instagram era). §4.1 describes the AI26 design. The **current deployed
manifest** (public `LaclauGPT-Data-Collection` `data/config/ai26.sources.toml`) is:

- 81 feeds (RSS/Atom)
- 30 web sources
- 23 X accounts
- 15 Bluesky accounts
- 3 Mastodon accounts
- 5 YouTube sources
- 5 scholarly queries

This matches the arena contract's deliberate priority of "RSS/web/scholarly material over social
volume". A comment-only suggestion for §4.1: name the two collection generations explicitly
(EP24-era TikTok/Instagram vs AI26 RSS/web/scholarly-first) so a reader cannot mistake the
EP24-era account/hashtag frame for the AI26 design — the sibling's §3.3 comment asked which stream
the draft describes; this note adds the manifest numbers so the split is verifiable.

## C3. §4.4 — one umbrella, many permission records (Data Steward)

The merged acceptance spec (§4.4 already covered by sibling) and the ENTITY_LAYER proposal both
insist authorization must not be an editable label. The umbrella adds the concrete case: a single
project name ("AI26") will cover AI26, EP24 and FI27 workstreams with different data classes,
different lawful bases and different publication futures. Comment-only suggestion, one sentence
for §4.4: the paper should state that a workstream under the umbrella keeps its own permissions,
retention and disclosure record, and that reprocessing under the umbrella is a secondary use
requiring its own recorded permission (per EU/University of Helsinki data-management practice),
independent of the AI26 collection permission.

## C4. Public-boundary statement

Keep the EP24 data boundary literal: no EP24 record, count or identifier is reproduced in this
note; the numbers here (source manifest) are from the public Data-Collection config, not from the
private corpus. The private EP24 dataset location and shape are documented in
`LaclauGPT-Private` only.

---

*No manuscript text was modified. Sections anchored to the draft on main as of 2026-12-11.*