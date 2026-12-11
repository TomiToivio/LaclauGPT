# AI26 #321 — layered parliamentary context: design proposal (increment 3)

**Status:** proposed, 2026-12-11; doc-only design for [#321](https://github.com/TomiToivio/LaclauGPT/issues/321) §3.
No code, no settings, no codebook, no canon or data change. The design is written so it can be
reviewed before any implementation, and it deliberately reuses existing arena/source/identity
conventions rather than introducing a parallel system.

**Coordination:** entity-resolution work in #313 (canonical actor registry, time-valid roles) is the
natural owner of the *identity* half of this design; #309 owns codebook/v6. This note is the
*layering* half: how a single parliamentary arena carries three reusable context levels without
three mutually exclusive arena IDs.

---

## 1. One arena, three context layers

Keep **one arena ID: `parliamentary`** (per the AI26 arena contract v1, owner decision #214).
Context layering is a **resolution-time** concept, not an arena split:

| Layer | Scope | Initial sources/knowledge |
|---|---|---|
| `global` (United Nations, requested name) | All countries and parliamentary actors, incl. countries without a dedicated national collection | UN General Assembly, relevant UN agencies/documents, Security Council (additional institutional source), Bernie Sanders (US congressional actor) |
| `eu` | EU-level politics, supplementary context for EU member states | EP official sources, EP24 politicians, parliamentary groups, committees, parties, elections |
| `national` | Country-specific parliamentary politics | Finland first; EP24 codebooks for FI, SE, PT, PL, DE, HU, HR, BG, ES, FR; Brazil for Brasil26 |

**Why not three arena IDs:** membership/context would then be enforced as an either/or, which breaks
the examples (a Finnish Euro-MP is simultaneously national + EU + global). Arena stays "sampling
contextual provenance"; layers are an *inherit/normalize* rule over the same arena.

## 2. Resolution rule

Apply settings/context resolution in fixed order with explicit provenance:

```text
global  ->  eu (where applicable)  ->  national  ->  project-specific overrides
```

- Deterministic conflict handling: a nearer layer **overrides** a farther one for the *same
  setting key*; different keys do not collide. Record which layer supplied every resolved value.
- A project may set overrides (e.g. Hungary26 has no EU inheritance; EP24 uses EU + known-country
  context; Brasil26 uses UN + Brazil only).
- Do **not** infer UN membership from EU/national context, and never infer a national collection
  arena from global context (Bernie Sanders stays congressional/global; no US national arena).

## 3. Canonical actor identity (bridging to #313)

Entity aliases merge **by canonical ID**, not by duplicating people:

- **Li Andersson**: one canonical person; Finnish national + EU + global context; time-valid roles
  and party/group affiliations; national vs European parliamentary roles distinguished by date.
- **Bernie Sanders**: global layer, US jurisdiction, actual congressional affiliation; no US-
  specific collection configuration required.
- Store actor jurisdiction, actual institution, collection arena and contextual layer **as
  separate fields**; they are not synonyms.
- Follow #313's entity-layer rule: automatic resolution requires a verified authority ID or a
  reviewed alias uniquely applicable in kind/scope/language/time; unknown scope/time blocks an
  alias; a role is a time-bound relation, not an alias by default.

## 4. Proposed settings/registry shape (no implementation yet)

Reuse `ai26.sources.toml`/study-config conventions; add a `context_layers` section listing for each
project: `[global, eu?, national?]`, the resolution order, and per-layer source registries. Global
sources (UN feeds/documents, Bernie Sanders official sources) go through the normal source
discovery/verification process before activation — **no source is activated by this proposal**. The
existing arena contract's "discovery and relevance" and "privacy and presentation" rules apply to
every layer unchanged.

## 5. Acceptance mapping (what implementing this would have to satisfy)

- Finland/FI27: UN + EU + Finland resolves correctly.
- Hungary26: UN + EU + Hungary (no Brazil contamination).
- Brasil26: UN + Brazil only (no EU inheritance).
- EP24: global + EU + relevant-country context when known.
- Li Andersson: one canonical identity across national/EU/global with date-bounded roles.
- Bernie Sanders: global layer only; no US national arena created.
- No erroneous institutional membership (e.g., no UN membership inferred from context).
- No cross-project leakage: EP24 restricted data never enters public registries/APIs; published
  codebooks/KB content is only what is independently public or explicitly authorized.

## 6. Open decisions (Tomi)

1. Adopt the single-arena + layers model vs introducing distinct context source groups now.
2. Which global sources to discover/verify first (UN GA official feeds; Bernie Sanders official
   sources) and their activation order.
3. Where the layer registry lives (study config vs a shared settings file) once implemented.
4. Sequencing with #313's canon entity registry so the two proposals share one actor model.

*No file outside research/drafts was modified; existing arena contract and v6 codebook remain
authoritative.*