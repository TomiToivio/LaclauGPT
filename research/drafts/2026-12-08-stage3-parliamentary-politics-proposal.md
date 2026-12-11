# Optional Stage 3 plugin — parliamentary politics, two-axis ideology and socioeconomic context

**Status:** proposed, 0.1.0; 2026-12-08; agent research-method proposal for Tomi. This is the
deliverable for the first acceptance item of [#185](https://github.com/TomiToivio/LaclauGPT/issues/185)
— *"prepare a small research-method proposal and source inventory; review before implementation"*.

**Nothing here is implemented, and nothing here authorises implementation.** No module, package,
dependency, schema, prompt, codebook, dashboard, glossary entry or manuscript is created or changed by
this file. No implementation issue in any repository has been opened. Steps 1–7 of
`LaclauGPT-Data-Analysis` stay TOMI-LOCKED. *Stage* below means an analytical stage, never a
publication phase (#210: the four manuscripts are not numbered phases).

**Sources consulted:** `docs/ACDT_METHOD_CONTRACT.md` (§2 instrumentalist vs realist use, §8 legacy
scaling, §11–13 method guards), `docs/CANONICAL_DATA_CONTRACT.md` (§9 epistemic types, §14 provenance),
`docs/VALIDATION_PROTOCOL.md` (§5–6 human coding and measures), `docs/CONFIDENCE_AND_UNCERTAINTY.md`,
`THEORY.md` §14, `PROPOSED_CONCEPTS.md` (this proposal adds one section there),
`research/drafts/ONTOLOGY_NORMALIZATION_PROPOSAL.md` (resource matrix — reused, not repeated), and the
closed issue #184 (glossary).

## 0. Relation to the owner's decision — read this first

Issue #185 was closed by the owner on **2026-12-08** with the planning decision recorded in
[the closing comment](https://github.com/TomiToivio/LaclauGPT/issues/185#issuecomment-7501660482):
the strategy is *retained as a future, independently enabled Stage 3 extension, not a mandatory
pipeline dependency or a publication phase*, planning is complete and implementation is deferred until
explicit approval after the core work. **That comment is the approved-scope planning reference. This
file is not a rival to it.**

This document exists because a plan that lives only in a tracker comment is invisible to the next
session, which then rebuilds it wrongly or invents a version of it. What it adds to the decision is
narrow and stated here so the two never contradict each other silently:

| This file adds | The decision already settles |
|---|---|
| the **stance contract** (§2): a compass is a latent scale, so instrumental vs realist use is declared per study | that the extension is optional, disabled by default, and outside the core pipeline |
| **epistemic typing** per layer (§3, §4) against `CANONICAL_DATA_CONTRACT` §9 | the work-package split A–F and their dependency order, which is the schedule |
| the **verified source inventory** (§8): licence status, disposition, and what was checked on 2026-12-08 | that the sources are candidates rather than verified integrations |
| **validation measures** named against `VALIDATION_PROTOCOL` §6 (§6 here) | that the first experiment is a small, researcher-selected, double-coded sample |
| the eight open decisions (§11) | the axis anchors −2…+2 and the `unknown` / `mixed` / `not_applicable` statuses |

Where the two differ, **the closing comment wins** and this file is corrected. The work packages A–F
are the schedule; §10 below maps the issue's acceptance items onto them rather than proposing a
different sequence.

---

## 1. What this proposes, and what it refuses

**Proposes** an optional analysis strategy that reads parliamentary and electoral text qualitatively,
projects it onto two researcher-approved ideology axes, joins it to dated official statistics and poll
series, and can hand another analysis an *as-of-date* contextual snapshot. It is a Stage 3 plugin: run
alone, or as an additive context layer beside an existing result.

**Refuses**, in the order the issue's own guards demand:

- it does not alter Stage 1 (multimodal social semiotics), Stage 2 (discourse theory), locked prompts,
  core contracts or any manuscript;
- it does not profile private individuals or infer voter motives from aggregates;
- it does not present a party score as an ideology, or a compass as a validated instrument;
- it does not use an LLM to produce a number that a deterministic calculation could produce;
- it does not claim causation from temporal coincidence.

The last four refusals are not caveats appended to a design; they are properties the data model in §4
enforces structurally (§4.1 rules R1–R8).

---

## 2. The stance question, declared once per study

`docs/ACDT_METHOD_CONTRACT.md` §2 requires every method to declare whether it is used
**instrumentally** (a navigation device whose quality is judged by usefulness and robustness) or
**realistically** (a measurement of a declared construct, requiring validation against a diagnostic
target). A two-axis compass is a latent scale and falls under §8: *"a latent scale must not be
relabelled as ideology without substantive validation."*

So the strategy must ship with its contract named:

| Use | What the compass is allowed to say | What it must report |
|---|---|---|
| Instrumental (default for this plugin) | "this actor's rhetoric sits at −1 on the redistribution axis in this window" — a reading aid that orders texts for close reading | axis definition, coder, evidence spans, unknown rate, and the fact that no external validation is claimed |
| Realist | "this actor's position on the redistribution axis is *x*" — a construct measurement | a declared construct, a validation target (external expert data or a double-coded held-out set), diagnostics, and reported disagreement |

Mixing the two in one output is the failure mode: a table of numbers that grew out of a reading aid
becomes a measurement claim by presentation alone. Every `ideo.*` object therefore carries the
contract it was produced under.

---

## 3. The four layers

Each layer names its **epistemic type** from `docs/CANONICAL_DATA_CONTRACT.md` §9. Nothing may be
promoted to a higher type because processing succeeded.

| # | Layer | Input | Output | Epistemic type | May label a document? |
|---|---|---|---|---|---|
| T | political text coding | speeches, debates, questions, manifestos, coalition programmes, press releases, policy documents | evidence-linked spans: issue position, demand, promise, argument, frame, criticism/support target, agenda shift — with speaker, party, parliamentary group, role and date | `CANDIDATE_INTERPRETATION` (the span itself is a `SOURCE_OBSERVATION`) | yes, `PROVISIONAL` only |
| I | two-axis projection | layer T output **only** — never raw text, never the whole party's corpus | `ideo.*` positions on two axes, −2…+2, with evidence and uncertainty | `CANDIDATE_INTERPRETATION` | no — aggregate/report level only |
| Q | quantitative series | official election results, StatFin/Eurostat/OECD series, documented poll releases, parliamentary votes and attendance | `qts.*` observations: value, unit, denominator, geography, fieldwork vs publication date, vintage, missingness, source URL | `MEASUREMENT` | no |
| C | contextual snapshot | Q + dated role calendar + dated event timeline | `ctx.*` as-of-date bundle, additive to another result | `MEASUREMENT` and `SOURCE_OBSERVATION` links | no |

**Why I is downstream of T and not of the corpus.** A party's compass position computed from everything
it ever said is a corpus statistic dressed as a judgement. Computed per issue and per window from coded
spans, it can be wrong in a way a reader can check: the spans are named and dated. This also keeps
"party label" out of the inference — `party` is an attribute of the speaker, not the subject of the
position.

---

## 4. Data model sketch

Illustrative and deliberately small; it is a shape to argue about, not a schema. Field names reuse
`docs/CANONICAL_DATA_CONTRACT.md` §14 provenance and §9 epistemic types rather than inventing
parallel vocabulary.

```text
pol.statement_span
  span_id, source_ref, unit_id, actor_ref, party_ref?, group_ref?,
  role_at_date: government | opposition | other (dated), date,
  speech_context: plenary | committee | manifesto | press_release | policy_doc | coalition_programme,
  code: pol.issue_position | pol.policy_demand | pol.promise | pol.argument |
        pol.frame | pol.criticism_target | pol.support_target | pol.agenda_shift,
  evidence_span: {start, end, quoted_text},
  epistemic: SOURCE_OBSERVATION, review_status: PROVISIONAL

ideo.position
  position_id, axis: economic_lr | social_lib_auth, value: -2..-1..0..+1..+2,
  evidence_state: evidenced | unknown | mixed | not_applicable,
  derived_from: [span_id...], window: {from, to}, contract: instrumental | realist,
  coder: {model, version, prompt_ref} | {human_id},
  epistemic: CANDIDATE_INTERPRETATION, review_status: PROVISIONAL
  -- no aggregation across actors, windows or axes without an aggregation_rule object
  -- coder disagreement is recorded in ideo.uncertainty, never as a fifth state

qts.observation
  series_id, measure, value, unit, denominator?, geography, source_url,
  period: {from, to}, fieldwork_vs_publication, vintage (retrieval date + revision),
  missing: {reason}, retrieved_at, checksum

ctx.snapshot
  snapshot_id, as_of, country, actors[], window,
  contents: [series_id...], roles: [{actor, role, from, to}], events: [{date, label, source_url}],
  attached_to: analysis_object_id (additive; never mutates it)
```

### 4.1 Rules the model enforces

- **R1 — no LLM numbers.** Every figure in any output comes from a recorded query against a pinned
  source, computed with pandas. The model may select, interpret and write prose about a number; it may
  not generate one. This is the issue's own instruction and the only version of it that survives
  pressure.
- **R2 — unknown is not neutral.** `evidence_state` is four-valued, following the owner's scheme:
  `0` is a coded neutral position; `unknown` is missing evidence; `mixed` is contradictory evidence;
  `not_applicable` is the axis not bearing on this statement. Coder disagreement is not a fifth state —
  it is `ideo.uncertainty`. A report that shows only −2…+2 has thrown away the distinction the issue
  asks to preserve.
- **R3 — party is not ideology.** No single score per party. Positions are per issue, per window, per
  codebook version. Aggregation happens only through an explicable rule, and both are reported.
- **R4 — as-of-date discipline.** A snapshot carries `as_of`; what may enter it is decided by
  **publication**, not by the date the value describes: only data *published by* the cutoff, including
  the relevant historical vintage. A source with no publication date is unavailable for retrospective
  comparison. This is what makes contextual enrichment legitimate rather than hindsight.
- **R5 — aggregate-only inference.** A hypothesis object about voter motivation is out of scope by
  construction; the ecological fallacy is named in the object, not in a preamble.
- **R6 — no silent promotion.** Epistemic type and review status are separate fields, as in §9/§9.1.
- **R7 — scaling declares itself.** `contract` is mandatory on every `ideo.position` (§2 above).
- **R8 — the six confusions the issue names.** pp vs relative %, poll vs result, fieldwork vs
  publication date, nominal vs real vs seasonally adjusted, speaker vs party vs parliamentary group,
  and stated reason vs researcher inference are each a required field, not a style rule.

---

## 5. The as-of-date contextual snapshot (the only integration surface)

The one thing another analysis may call. It has to be boring on purpose.

**Request** — `{country, actors[], role_kinds[], window{from,to}, as_of, series_ids[]}`.

**Response** — a sidecar keyed by the enriched object's ID and run version: role assignments with
validity dates; dated events with source links; the requested series restricted to what was
**published by `as_of`** (with the vintage that was current then), not to what was merely *dated*
before it; the list of series or actors that could not be resolved, including any published after the
cutoff or without a publication date (explicit abstention, not failure); the `snapshot_id` and
retrieval timestamps.

**Four properties:** additive (the enriched result is never rewritten); provenance-linked (every
imported value keeps its own source); abstaining (a missing series yields "not assessed"); and
declared (the snapshot states which of its contents are `MEASUREMENT` and which are
`SOURCE_OBSERVATION` cross-links).

Consequence worth stating: because the snapshot is additive and dated, an enriched Stage 2
interpretation stays reproducible — the reader can see exactly which context values were in front of
the analyst and which were not.

---

## 6. Validation design

Following `docs/VALIDATION_PROTOCOL.md` §5–6 rather than inventing a parallel regime.

1. **Axis definitions are fixed before coding.** The two axes, their anchors and their examples are
   frozen in a versioned codebook. Changing them after seeing results invalidates the run.
2. **Double-coded held-out sample.** A stratified sample of spans coded independently by a second
   coder (human, or a differently-prompted model acting as a *second coder*, never as an adjudicator).
   Report agreement: Krippendorff's α for the ordinal axes, span-overlap F1 for evidence spans (§6.2),
   abstention/coverage rate (§6.5).
3. **External benchmarks are benchmarks.** CHES, the Manifesto Project and the Comparative Agendas
   Project are compared against — never tuned against, and never treated as ground truth. A run whose
   disagreement with CHES is *reported* is evidence; a run adjusted until it agrees is not.
4. **Language and portability.** Finland is bilingual (Finnish, Swedish) and the sources include
   English. A codebook validated on Finnish cannot be exported to another country's institutions as
   if it were the same instrument; portability means a declared institution vocabulary plus a new
   validation, not a translation.
5. **Error analysis by source type.** A plenary debate, a coalition programme and a press release are
   three genres with three error profiles. The compromise nature of a coalition programme (it is a
   negotiated text, not a party's position) is the clearest single trap in this data.
6. **Deterministic replication of every number** from pinned sources: re-running layer Q on the same
   vintage reproduces layer Q byte-for-byte, or the difference is explained as a revision.

---

## 7. Architecture and boundaries

- **Home:** an optional strategy in the Data Analysis module, independently runnable with text-only,
  statistics-only or combined inputs. Data Collection owns acquisition adapters; Data Visualization
  owns any dashboard. The umbrella repository owns this contract and the theory.
- **Storage:** contextual time series and derived results in separate collections or sidecars with
  stable IDs, versions and provenance. Reuse of canonical MongoDB records and CSV/SQLite interchange
  where they already fit; no second canonical database.
- **Graph/RAG:** optional, and only after approval under #160/#163; no mandatory graph server and no
  inference engine. A party/poll series does not need a graph to be joined to a speech.
- **Glossary:** own namespace under #184's registry — see the section added to `PROPOSED_CONCEPTS.md`.
- **Privacy:** public aggregate statistics and public statements only. EP24 restrictions untouched.
  Fixtures synthetic or public-safe.

---

## 8. Source inventory

Disposition follows the convention already used in `research/drafts/ONTOLOGY_NORMALIZATION_PROPOSAL.md`:
**A** = adopt now as a candidate source, **M** = map a subset, **D** = defer, **R** = reject as a
dependency. `CHECK` means a licence, revision or schema point that must be verified *before* import
and is blocking, not a formality. Rows marked *verified 2026-12-08* were read from the publisher's own
pages during this review; everything else is `CHECK` by default.

### 8.1 Finland first — political text and behaviour

| Source | What it gives | Access | Licence | Disposition |
|---|---|---|---|---|
| Eduskunta open data (`avoindata.eduskunta.fi`) | plenary documents 2015–, votes, absences, MP biographies; older material 1863–2000 at the legacy service | REST API with published API documentation | `CHECK` (Eduskunta publishes under open terms; the exact instrument is not cited here) | **A** — the backbone for text and votes. Coverage start (2015) is a hard limit on any time series |
| ParliamentSampo / Semantic Parliament (Aalto SeCo) | ~1M plenary speeches as linked open data, with speaker, party, date and agenda metadata, enriched from Wikidata | LOD service + semantic portal | CC BY 4.0 recorded in `ONTOLOGY_NORMALIZATION_PROPOSAL.md`; re-`CHECK` at import | **A** — speech-level units ready-made; `M` for its ontology |
| StatFin (Statistics Finland) | election results, turnout, population, prices, wages, unemployment, GDP, confidence, inequality | PxWeb REST API (`pxdata.stat.fi`), CSV/JSON/JSON-stat/XLSX | **CC BY 4.0 — verified 2026-12-08**; API limits also verified: 100 000 cells per request, 30 requests / 10 s | **A** |
| Official election results (Ministry of Justice result service + StatFin election tables) | vote shares, seats, constituency-level results, turnout | web + StatFin | `CHECK` for a machine-readable constituency file | **A** for national aggregates; **M** for constituencies |
| Published voting-intention polls (media-commissioned series; pollster and commissioner pairing to be `CHECK`ed per series) | polling trend, fieldwork dates, sample size, margin of error | HTML/PDF releases; **no open machine-readable API** | `CHECK` — per-pollster terms; redistribution usually not granted | **M**, by *documented manual entry* with URL + fieldwork dates, not scraping. This is the project's real bottleneck and pretending otherwise would be the proposal's first lie |
| Parliamentary votes and attendance | individual and group voting behaviour, absences | Eduskunta API | as above | **A**, but only as `MEASUREMENT`; a vote is not a position |

### 8.2 European context and macro series

| Source | What it gives | Access | Licence | Disposition |
|---|---|---|---|---|
| Eurostat | harmonised inflation (HICP), unemployment, GDP, government finance | SDMX/REST API | `CHECK` per release | **A** for the harmonised series only; `D` for anything Finland's own statistics cover better |
| OECD | comparative macro and confidence series | SDMX API | `CHECK` | **M** |
| National statistical agencies (country-agnostic path) | the same series nationally | varies | `CHECK` | **D** until a second country is actually attempted |

### 8.3 Crosswalk and benchmark resources — the join layer

| Source | What it gives | Access | Licence | Disposition |
|---|---|---|---|---|
| CHES (Chapel Hill Expert Survey), waves 1999–2024 | expert placements of party positions: general left–right, **economic left–right**, **GAL–TAN**, European integration, common to every wave; issue positions since 1999 | `chesdata.eu`; 2024 wave documented in an *Electoral Studies* research note | `CHECK` (registration/terms) | **A** as a *benchmark*, never as the coding scheme: CHES dimensions are related to but not identical with the issue's two axes, and CHES covers parties, not MPs or speeches |
| Manifesto Project (MPDS, current version 2026a; `mp_v5` codebook; ManifestoBERTa) | coded election programmes, party positions; a sentence/context classifier and a precedent for large-scale political text coding | dataset + codebook download; GitLab dataset mirror | `CHECK` (terms, model weights) | **M** — as a topic/position benchmark and label source; `mp_v5` categories are a codebook, not an ideology |
| Comparative Agendas Project | policy topic taxonomy with national subtopics | national releases | `CHECK` | **M** — agenda salience only |
| ParlGov | parties, elections, cabinets for EU/OECD democracies, 1900–2023; the cleanest source for *who governed when* | zipped CSV / SQLite / codebook | `CHECK` | **A** — this is what makes dated `role_at_date` (government/opposition) honest |
| Party Facts | the crosswalk: party IDs across ParlGov, Manifesto, CHES and others; stable versions on Dataverse | downloads + Dataverse | `CHECK` | **A** — adopt its `partyfacts_id` as the join key, or every other row in this table becomes a manual match |
| Wikidata | fallback links for parties, offices and office-holders; multilingual labels | SPARQL | CC0 | **M** — fallback only; Wikidata's politics is unevenly curated |

**Read the table as a budget.** Two of the four layers are cheap because the data is open and
API-served (T for speeches, Q for official series). One is expensive and partly unlawful to automate
(the poll series). One is a research programme in itself (aligning the project's own two axes to
CHES's), and the honest answer is that `partyfacts_id` + `ParlGov` + `CHES` gives the *join*, not the
*validation*.

---

## 9. What would make this fail

- **The poll bottleneck.** Without a lawful machine-readable poll series, the example research question
  ("why has a governing party's popularity declined?") cannot be answered reproducibly for Finland.
  Manual entry of a few dozen poll releases is defensible for a demonstration; it is not a method — and
  it has to record what makes polls comparable at all: question wording, population definition,
  undecided-voter handling, sponsor, and sample design. A weighted, design-complex poll does not carry a
  simple random-sample interval, so the uncertainty attached to a series is a property of the series,
  not a formula applied to it.
- **Circularity.** An LLM codes ideology; the same family of model is then asked to explain the pattern.
  Mitigation is structural (spans, double coding, external benchmarks), not rhetorical.
- **Genre confusion.** Coalition programmes, government statements and party press releases are three
  different kinds of text attributed to overlapping actors. Treating them as one voice is the most
  likely silent error.
- **Temporal misalignment.** A speech on 3 March, a poll fielded 2–10 March and a figure published
  2 April are three dates. Any "as the economy worsened, support fell" sentence that collapses them
  is wrong even when the numbers are right.
- **Portability illusion.** A Finnish codebook applied to another parliament without revalidation is a
  new instrument wearing an old name.
- **Instrument creep.** The plugin starts as a reading aid and ends as a party-score dashboard. R7
  (`contract` on every position) is the tripwire, and only if someone reads it.

---

## 10. Roadmap — what each acceptance item would become

**The schedule is the owner's work-package table A–F in
[the closing comment](https://github.com/TomiToivio/LaclauGPT/issues/185#issuecomment-7501660482)**,
not the rows below. This table only maps the issue's acceptance items onto that schedule so a later
reader can see which package an item belongs to.

None of these issues exists yet. Each belongs in its owning repository and waits for Tomi's approval.

| Issue #185 acceptance item | Would become | Owner's package | Owning repo | Gate |
|---|---|---|---|---|
| 1. research-method proposal and source inventory | **this file** | A | umbrella | review by Tomi |
| 2. transparent two-axis coding of a small set of public speeches, incl. contradictory and unknown positions | a bounded demo: one codebook version, ~20–40 coded spans, double-coded, agreement reported | A then C | Data Analysis | axes and statuses fixed (A); package C authorised |
| 3. one official election dataset + one documented poll series + one official macro series, with provenance and reproducible calculation | three small importers + a re-run test that reproduces every figure | B then D | Data Collection (adapters) / Analysis (calculation) | licence `CHECK`s closed per source |
| 4. a time-aligned example of a popularity change with competing hypotheses and limits | a research brief demonstrating `hyp.*` objects; "association / actor-stated / researcher inference / causal" kept apart | E | Analysis | C and D landed |
| 5. standalone text/statistical run, plus additive enrichment of one existing result without changing Stage 1–2 outputs | the `ctx.snapshot` contract implemented and an enrichment demo against a frozen result | D, E | Analysis | C and D landed |
| 6. review of validation, portability, privacy, glossary and boundaries; bounded issues only on approval | a review note, not code | F (review), plus A for the glossary | umbrella + Visualization | E's output exists to review |

The order is the decision's: A before B/C/D, B before D, C and D before E, E before F. Reading the
rows upwards, no positions means no hypotheses, no series means no timeline, and a snapshot of nothing
is nothing.

---

## 11. Decisions — which are settled, which are still open

The closing comment settled more than this draft assumed. Listed so nothing settled is re-opened by
an agent reading an old question:

**Settled by the decision (2026-12-08):**

| Question | The decision |
|---|---|
| Is the extension mandatory? | No — independently enabled, disabled by default, core Stage 1/2 outputs identical with it off |
| Axis anchors and statuses | −2…+2 ordinal with `unknown` / `mixed` / `not_applicable`; never encoded as zero |
| Is a coding a measurement? | No — each axis placement is a **candidate interpretation** with an evidence span; nothing is inferred from party membership alone |
| Unit of agency | Wider than elected politicians: public-role contributors and institutions; arena and ideology independent |
| Languages | Retain original Finnish/Swedish text and any translated span with provenance |
| Where aggregate series live | Stored separately from text results with stable series/observation identifiers; MongoDB durable, CSV/JSONL interchange, Redis transient, graph optional |
| Polls | In scope as documented public releases (fieldwork dates, sample and method, undecided handling, sponsor, uncertainty); do not mix incompatible series; no simple random-sample interval for design-complex polls |
| As-of semantics | Published by the cutoff, including the historical vintage; no publication date means unavailable |
| Scope of the study arena | Global arena with Finnish priority; AI26's topic stays AI |

**Still open — and the compass question is the one that blocks package A:**

1. **Contract for the compass.** The decision says each placement is a *candidate interpretation*, which
   is the instrumental reading. Whether the project ever adopts a **realist** target — a declared
   construct validated against external data — is a research programme, not a plugin setting, and it
   is not decided. `ideo.contract` exists so the answer is recorded once.
2. **One shared axis codebook or one per study?** A per-study definition makes studies incomparable; a
   shared one makes every study inherit the first one's mistakes. Package A has to choose.
3. **`partyfacts_id` as the join key.** Adopt it, or keep a project-owned registry and map outward?
   Adopting it borrows an external dependency for identity; refusing it costs a manual match per
   source. B/D depend on the answer.
4. **Publication form.** Code and docs only, or a methods note? The decision rules out a *publication
   phase*, which is a different question from whether a methods note is written.
5. **MP-level coding.** The decision widens the actor set but leaves the privacy question implicit: an
   individual MP's speech is public, a position profile assembled from it is a new artefact. Whether the
   project builds that is open.

---

## 12. Limits of this document

**Verified during this review (2026-12-08):** Statistics Finland's open-data licence is CC BY 4.0 and
its PxWeb API is public, with the stated per-request and rate limits; Eduskunta publishes an open-data
service with an API and coverage from 2015 (older material at a legacy service); ParliamentSampo
exists as a linked-open-data service and semantic portal over Finnish parliamentary speeches; CHES
covers waves 1999–2024 including economic left–right and GAL–TAN in every wave; the Manifesto Project
publishes a current dataset (2026a) with a codebook; ParlGov covers EU/OECD democracies 1900–2023 with
parties, elections and cabinets; Party Facts publishes downloadable crosswalks and stable Dataverse
versions.

**Not verified, and marked `CHECK` in the table:** every licence and redistribution term except
Statistics Finland's; poll-series terms and any machine-readable availability; constituency-level
election files; schema stability of the Eduskunta and ParliamentSampo interfaces; ManifestoBERTa model
weights.

**Not in this document:** no implementation, no schema file, no prompt, no dependency, no numbers
about Finland or any party, no private data, no manuscript text. Nothing here is a finding about
politics; it is a plan for how one could be produced and checked.

Where this document and the issue disagree, the issue's guards win — in particular *"prioritize
completion and validation of the existing core first"*, which is why nothing here is scheduled.
