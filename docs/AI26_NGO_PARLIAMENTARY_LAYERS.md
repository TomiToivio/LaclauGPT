# AI26 NGO arena and layered parliamentary context — draft proposal (#321)

**Status:** DRAFT-PROPOSAL for review (2026-12-12). Nothing here is wired into
any deployed launcher, schema, dashboard or validation gate; the frozen arena
contract stays [`schemas/ai26_arena_v1.json`](../schemas/ai26_arena_v1.json)
(v1.0.0, #214) unchanged. This documents the proposed shape of the next version
plus the retrieval/processing rules #321 asks for, so reviewers see exactly
what would change before any code does. It coordinates with #313 (entity
resolution), #309 (research topics) and #293 (ontology layer 5 parliamentary
vocabularies). No EP24 data, identifiers or case-level findings are used or
referenced; EP24 country scopes appear only as layer names, never as material.

Machine-readable twin: [`AI26_NGO_PARLIAMENTARY_LAYERS.draft.yaml`](AI26_NGO_PARLIAMENTARY_LAYERS.draft.yaml).

## 1. Fourth arena: `ngo`

| Field | Draft value |
|---|---|
| Stable arena id | `ngo` |
| Display name | NGO / organised civil-society institutions |
| Definition | Institutional discourse of non-governmental organisations, universities, scientific organisations, other research institutions, think tanks and mass media. An **analytical umbrella** — not a claim that every institution is legally an NGO. |
| Retained fields | `organization_subtype`, `ownership_public_status` |
| Source priority | RSS feeds → permitted full article text → manually curated papers/reports as PDFs |
| PDF metadata | bibliographic metadata, DOI, publisher, page provenance, extracted text |
| Attribution | **publishing organization** as primary source identity; individual authors/bylines optional and never required for resolution; attributed quotations and guest contributions are distinguished from institutional positions |
| Dedupe | RSS/URL/PDF versions deduplicated; inclusion criteria, source coverage and topic-filter decisions documented per source |
| Topic filter | reuse existing multilingual AI26 research-topic codebooks |

Assignment follows the existing context-and-role rules (multiple arenas
allowed, `unknown` is a value, evidence required, never inferred from actor
identity/platform/hashtag).

## 2. Common processing budgets (all arenas)

- **Text:** default maximum **8,000 source-text tokens per item per analysis
  prompt**, applied equally to web text, PDF-extracted text, posts and
  audio/video transcripts. Configurable and model-aware:
  `effective cap = min(configured cap, model context − instructions, retrieved
  context, image tokens, output reserve, safety margin)`. Counted with the
  model tokenizer where available; validated on deployed Ollama profiles;
  reduced if needed.
- **PDFs:** single-prompt extracted text with page references preserved; over
  budget, use a deterministic bounded extract (default first substantive text
  within budget) and **record** original length, selected ranges, extraction
  errors and truncation. Never claim full-document coverage; scanned PDFs may
  need local OCR or manual review.
- **Audio/video:** first **300 seconds** maximum by default (transcription +
  visual sampling); record total duration and actual analyzed interval; never
  treat an excerpt as a full item.
- **Images:** at most **one image per post/video** submitted to a multimodal
  prompt — one deterministic representative nonblank frame from the analyzed
  interval or one representative post image; record timestamp/index and
  selection policy; text-only fallback where the deployed model lacks the
  capability.
- Limits apply to **analysis only**, never to archival retention of permitted
  originals. Tested against short/long/empty/scanned PDFs, long transcripts,
  missing media, multiple images and context overflow.

## 3. Parliamentary arena: three contextual layers

One parliamentary arena (`parliamentary`, unchanged) with three reusable
context levels, **not** three arena ids:

1. **United Nations (global parliamentary context)** — all countries and
   parliamentary actors, including countries without a dedicated national
   collection. Initial sources: UN General Assembly, relevant UN agencies and
   documents, Security Council as an additional institutional *source*.
2. **European Parliament / European Union** — EU-level politics and
   supplementary context for EU member states. Initial sources: official EP
   directories/sources, parliamentary groups, committees, parties and
   elections; EP24 political actors are linked only inside the authorized
   private reprocessing route, never activated for public collection by this
   draft.
3. **National parliaments** — country-specific parliamentary politics:
   Finland first; the ten EP24 country scopes (FI, SE, PT, PL, DE, HU, HR, BG,
   ES, FR) plus Brazil for Brasil26 are represented as *layer names*, not as
   activated collections.

**Resolution and identity rules**

- Settings resolve **global → EU → national → project-specific overrides**,
  with explicit provenance and deterministic conflict handling.
- People are merged only by canonical `entity_id`; never duplicate a person
  across layers.
- Keep separate: actor **jurisdiction**, **actual institution**, **collection
  arena**, **contextual layer**.
- **Li Andersson** — one canonical person; Finnish national context plus EU and
  global context; national vs European parliamentary roles distinguished by
  date; never infer UN membership from context inheritance.
- **Bernie Sanders** — US congressional actor classified under the **global**
  layer with US jurisdiction and actual congressional affiliation; no US
  national collection arena is required or created.
- Naming the global layer "United Nations" is requested vocabulary, **not** a
  claim that the UN is a directly elected world parliament, that the Security
  Council is a legislature, or that national politicians are UN
  representatives. Source discovery and verification happen before any
  activation.

Project-layer examples: FI27 = UN + EU + Finland; Hungary26 = UN + EU +
Hungary; Brasil26 = UN + Brazil (no EU inheritance); EP24 = global + EU +
relevant country context when known (authorized private processing only).

## 4. Status and next steps

- Draft only: no schema change to deployed `ai26_arena_v1.json`, no launcher
  change, no collection activation, no dashboard work, no EP24 material.
- Next bounded steps for review: (a) validate the YAML draft against a small
  synthetic fixture set; (b) add the `ngo` arena to the arena contract as
  v1.1-draft after approval; (c) define parliamentary-layer metadata fields in
  the #293 ontology machine-readable registry; (d) verify title-scoped person
  resolution ("PM Orpo" vs "Orpo") with the #313 resolver.