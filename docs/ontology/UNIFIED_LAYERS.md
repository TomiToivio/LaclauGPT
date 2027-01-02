# The unified ontology: three layers, one authority each (#293, #372, #313, #293/#905/#866/#833, #245/#270/#324)

**Status:** proposal for review. This document does not introduce a second registry. It fixes the **order** of
the layers, names **which existing file is the authority** for each, and makes the join between them
checkable (`schemas/ontology_layers.v1.yaml`, `scripts/verify_ontology_layers.py`).

**Related:** [Glossary of Stage 2 terms](GLOSSARY.md) · [Core terms inventory (Phases 0–2)](CORE_TERMS_PHASES_0_2.md) · [Application profile](TWO_PHASE_APPLICATION_PROFILE.md) · [Theory grounding](THEORY.md)

## 1. The problem this solves

Eight issues describe parts of one model: source capture (#293 Schema.org extension), entity resolution
(#313, #833), Stage 0–1 typing (#866), the parliamentary/strategy layer (#905), the shared reference
catalogue (#270), legacy EP24 compatibility (#245, #324), and the two-stage core (#372, #371). Each is
coherent alone. Read together they invite three mistakes:

1. **Treating a platform field as an analysis concept.** A TikTok `author` handle is not an actor; a
   hashtag is not a signifier.
2. **Treating an authority identifier as identity.** A Wikidata QID enriches an entity; it does not merge
   two mentions, and it does not exist for a private individual.
3. **Treating a label as a finding.** "floating signifier: innovation" written into a document is a guess
   with a schema; the model's unit is a **scoped assertion with an evidence span**.

The layering below exists to make each mistake structurally hard.

## 2. Layer A — source capture (Schema.org)

**Authority:** `schemas/mongodb_source_record_v1.json` for the record shape,
`schemas/ontology_layers.v1.yaml → capture_fields` for the term mapping.
**Vocabulary:** Schema.org, with PROV-O for capture provenance and Web Annotation for spans.

The profile is deliberately small — a *profile*, not an import:

| Platform field | Schema.org term | Where it goes |
|---|---|---|
| native id, url, platform, timestamps, engagement | `schema:identifier`, `schema:url`, `schema:isPartOf`, `schema:datePublished`, `prov:generatedAtTime`, `schema:interactionStatistic` | capture only |
| text, caption | `schema:text`, `schema:caption` | Phase 1 evidence |
| author handle, mentions | `schema:author`, `schema:mentions` | Phase 1 participant (candidate) |
| hashtags | `schema:keywords` | Phase 1 signifier candidate |
| video / image / audio | `schema:VideoObject` / `ImageObject` / `AudioObject` | Phase 1 media |
| location | `schema:contentLocation` | Phase 1 circumstance |
| language | `schema:inLanguage` | Phase 1 evidence |

**Rule:** capture asserts only what the platform published. Absent means absent — not null, not inferred.
`capture_only` fields are retained for provenance and are never promoted to an analysis assertion: they are
evidence about the collection, not about the discourse.

**Why Schema.org first.** It is the only layer every collector can populate without interpretation, it is
already the interchange format of half the web, and it keeps the pipeline honest: if a concept cannot be
attached to a captured field, it is not a source fact.

## 3. Layer B — reference enrichment (Wikidata)

**Authority:** this document; machine rules in `schemas/ontology_layers.v1.yaml → enrichment`.
**Vocabulary:** Wikidata QIDs as **authority identifiers**, never as our identity.

| Allowed | Forbidden |
|---|---|
| canonical label and translations | identifying a private individual |
| type hint for an entity we already typed from evidence | deriving ideology from a QID |
| institution/party membership **with dates** | assigning a discourse role |
| coordinates for the geomap | a live lookup inside a locked Stage 0–2 step |

Two hard rules:

- **`merge_policy: never_merge_by_qid_alone`.** A shared QID is a proposal to compare two mentions, not a
  merge. The entity resolver's cascade (#313) stays the only thing that can resolve, and its vetoes —
  role nouns, qualifier-only differences, conflicting authorities — are unchanged.
- **`snapshot_required: true`.** Enrichment is done once, offline, into a versioned snapshot with provenance.
  A pipeline run must be reproducible without a network call, and an EP24 record must never be sent to an
  external API to ask what it is.

Wikidata is where the **reusable knowledge base** lives: a KB entry is `canonical_name + QID + aliases +
provenance`, which is exactly what `research/knowledge-base/` specifies. The KB is the human-editable
surface; the QID is the join to the outside world.

## 4. Layer C — our ontology (Phase 1 and Phase 2 only)

**Authority:** `docs/ontology/CORE_TERMS_PHASES_0_2.md` (terms), `docs/ontology/GLOSSARY.md` (definitions
with sources), `docs/ontology/terms.yaml` (machine registry). No third list.

### Phase 1 — Multimodal Social Semiotics (Kress & van Leeuwen)

Asserts **description**, not meaning-in-contest: participants and their roles (represented/interactive),
processes (narrative/conceptual), circumstances, modality markers, composition (information value,
salience, framing), semiotic resources and modes, displayed affect tied to an observable cue. The four-part
Stage 1 record — visual, audio, action, semiotic — is the shape.

The boundary that matters: Phase 1 may say *what is shown and how*; it may not say what it means politically,
and it may not read inner states from appearance.

### Phase 2 — Discourse Theory (Laclau & Mouffe)

Asserts **roles and relations**, each as a scoped assertion with an evidence span: signifier roles
(`element`, `moment`, `nodal`, `tendentially_empty`, `floating`), articulation, demand (democratic/popular),
equivalence/difference, political frontier, subject position, collective identity, hegemony.

Two invariants carried over unchanged from the existing registry:

- **A role is contextual, not a subclass.** No `FloatingSignifier` class with instances; a role assertion on
  a signifier in a formation, with evidence.
- **Abstention is a value.** `insufficient_evidence` is a first-class verdict, and the schema requires it
  rather than permitting an empty field to mean the same thing.

### Deferred

Phase 3 — assemblage theory, optional graph strategies, extra methods — is **out of scope** here. The layer
exists in the file with `may_assert: []` so nothing can quietly attach to it.

## 5. spaCy interop: a candidate typing, not our ontology

spaCy NER is the cheapest way to get typed mentions and the easiest way to corrupt a model. The mapping is
many-to-one and **lossy by design**:

| spaCy | Supports | Never establishes |
|---|---|---|
| PERSON | human_actor | collective_actor, ideology |
| NORP | ideology_candidate | organisation, actor, ideology without evidence |
| ORG | collective_actor, organisation | party identity without evidence |
| GPE / LOC / FAC | place_geopolitical / place_geographical / place_facility | each other's subtypes |
| PRODUCT | technology, product | ai_actor |
| EVENT | event | action |
| WORK_OF_ART | creative_work, source_candidate | claim |
| LAW | legislation | policy claim |
| LANGUAGE | language | place |
| DATE | temporal_value | period without evidence |
| TIME, PERCENT, MONEY, QUANTITY, ORDINAL, CARDINAL | — | any entity |

`NORP` deserves the explicit warning the KB convention already gives: it is a **candidate** ideology, and
"Finnish" is a nationality before it is an ideology.

Our own types that spaCy cannot supply — `signifier`, `demand`, `articulation`, `nodal_point`,
`floating_signifier`, `empty_signifier`, `political_frontier`, `subject_position`, `hegemony_claim`,
`ai_actor`, `displayed_affect`, `affective_investment`, `arena`, `tag` — are created by our extraction or by
review, never inferred from a label. `ai_actor` is the one that matters most for AI26: an AI system is a
`SoftwareApplication` participating as a non-human actor, and its participation is asserted, not assumed from
the word "AI".

## 6. Where tags and the KB sit

Neither is an ontology layer, and both were being used as if they were:

- **Tags** (`AI`, `HU`, `BR`, `KE`, `VE`, `FI`, `EU`) are **corpus metadata** (#324): what the material is
  about and where it comes from. They never appear as Phase 1 or Phase 2 assertions, and a tag never implies
  a finding. A record can be `FI + AI + EU` with nothing asserted about it.
- **The knowledge base** holds *entities* (person, organisation, party, place, event, law, technology,
  ideology, language) keyed by canonical name and, where it exists, a QID. It feeds entity resolution and
  context; it does not carry discourse roles.

This is the difference between "we know who Li Andersson is" (KB), "this post is Finnish and about AI"
(tags), and "this post constructs AI as a threat" (a Phase 2 assertion with a span). Mixing them is how a
corpus ends up with a column that means three things.

## 7. Backwards compatibility with EP24 dataframes

EP24 is a **separately governed legacy workstream** (#245, #324). Its dataframes are not migrated, rewritten
or republished; they are **projected** into the unified model, additively, with the legacy value preserved.

The projection rules, in `LaclauGPT-Private/analysis/ep24_reprocess/ontology/EP24_TO_UNIFIED.md`:

- every legacy column is copied verbatim into `legacy.*` and never overwritten;
- `persons`/`entities` → typed mentions with the original surface form, `match_method: legacy_column`,
  **no QID invented and no merge performed**;
- `themes` → signifier **candidates** (`provisional`), because a theme list is an aggregation label, not a
  demonstrated articulation;
- document-level `sentiment` → `displayed_affect` with `provenance: legacy_estimate` and an explicit
  limitation, never as targeted sentiment;
- empty `spacy_entities` / `us` / `them` columns (measured empty in all rows) stay empty and are recorded as
  a known gap rather than filled by inference.

## 8. What this changes, and what it does not

**Changes:** the layer order is fixed and checkable; every capture field has a stated destination; the spaCy
mapping is one table instead of several; Wikidata's allowed and forbidden uses are explicit; Phase 3 is
closed rather than vaguely open.

**Does not change:** any locked Stage 0–2 prompt, codebook, schema or scientific step; any manuscript; any
EP24 permission; the entity resolver's vetoes; the tag model's semantics. No data is migrated here.

## 9. Open decisions for the owner

1. **`laclaugpt:` namespace hygiene.** Three namespaces exist (`w3id.org/laclaugpt/`, `laclaugpt.org/ontology/`,
   `laclaugpt.org/ns/`). Recommendation: `w3id.org/laclaugpt/` becomes canonical, the other two are declared
   legacy with a mapping, and nothing new is minted in them.
2. **Wikidata snapshot scope.** Which entity classes get a snapshot first: political actors and parties, or
   also laws and technologies? Recommendation: actors and parties first, because resolution needs them now.
3. **`chain of difference`.** It exists in the codebook but its theoretical status is unresolved in the
   primary texts. Recommendation: keep it as a candidate with `evidence_required`, do not export it as a
   Phase 2 relation until reviewed.

---

---

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective intelligence
assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**. Tomi Toivio remains
responsible for scientific decisions and final text; agent contributions are proposals subject to human review.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.