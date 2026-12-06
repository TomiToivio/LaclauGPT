# Proposal for review — independent ontology and normalization layer (2026-12-05)

**Decision requested, not implementation authorization.** Recommend adoption of the design below only after researcher review. No prompts, codebooks, schemas, pipeline code, dependencies or manuscripts changed. Phase numbers below refer to the three analytical modules in this issue, not retired paper milestones.

## 1. Minimal architecture and compatibility

I checked [canonical contract v1.1 draft](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/CANONICAL_DATA_CONTRACT.md) and [current develop walkthrough](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/develop/docs/ACTIVE_PIPELINE_WALKTHROUGH.md). Today's runner still sequences preprocessing, optional frame/video analysis, descriptive summary, Laclau analysis, canonical postprocess, graph. Summary already supplies entities/topics/claims; Laclau supplies signifiers, nodal points, subjects, frontiers and affects; postprocess writes provisional evidence-linked objects. Therefore do not add a mandatory new pipeline stage or duplicate those objects. The intended independent module boundaries are future-compatible, not a claim that the runner is already split.

Propose a standalone, optional **normalize** operation accepting a completed descriptive or discourse result plus a pinned local registry. It reads only approved inputs, emits a small sidecar keyed by analysis object/unit IDs and run version, and never modifies the original result. It can be run after either module, or both, independently. Join only when requested; no required extra DB, Redis, graph database, LLM or RAG. Missing modules, models, registries or matches produce explicit abstention, not failure of analysis. Preserve canonical source identity internally and use protected references; no second canonical database. A future adapter may express accepted links in the existing evidence model after contract review. Until then no schema migration.

## 2. Phase 1 — multimodal social semiotics

Minimal normalization targets: sign/signifier occurrence (observed form, modality, existing source unit reference); named-entity mention (existing object ID, category, optional accepted registry ID); observable expressed/performed emotional cue (optional label, evidence). Use existing source units for text spans, transcript intervals, video ranges, images/regions and OCR; do not copy timestamps or invent them. Distinguish observed gesture, prosody, composition or wording from its interpretation/meaning; a signifier can be verbal, visual or sonic. Reuse 18 spaCy labels as the common vocabulary: PERSON, NORP, FAC, ORG, GPE, LOC, PRODUCT, EVENT, WORK_OF_ART, LAW, LANGUAGE, DATE, TIME, PERCENT, MONEY, QUANTITY, ORDINAL, CARDINAL. Coverage is model/language dependent; unsupported categories mean not assessed, not absent. Literal measures and dates normalize values rather than creating fictional named entities.

Synthetic sidecar example (source and run reference resolve inside the restricted project):
```json
{"source_ref":"synthetic:1","run_ref":"summary:1","registry_version":"demo:1","links":[{"object_id":"mention:1","unit_id":"transcript:2","category":"ORG","candidate_id":"org:example","status":"PROVISIONAL"},{"object_id":"sign:1","unit_id":"frame:3","category":"signifier","status":"PROVISIONAL"}]}
```
The referenced canonical units contain actual modality/timestamp information. In cases without an object ID, an adapter must map to an existing stable unit; do not re-identify by row number.

## 3. Phase 2 — discourse analysis

Normalize lexical variants of signifiers and topics, not the theoretical claims themselves. Keep existing analytical objects for signifier, articulation, nodal point, floating/empty signifier candidate, equivalence/difference and antagonism. Minimal relation fields: existing object ID, relation type, referenced subject/object IDs (or articulation members), evidence link and review state. Topics are assignments to a named codebook and version; multiple independently sourced assignments can coexist. Floating/empty/nodal status belongs to a contextual articulation or corpus-supported interpretation, never to the dictionary entry. An identical phrase can have incompatible articulations. A conventional matcher cannot promote a theoretical proposal to confirmed interpretation.

```json
{"source_ref":"synthetic:1","run_ref":"discourse:1","registry_version":"demo:1","links":[{"object_id":"signifier:4","registry_id":"signifier:ai","status":"ACCEPTED"},{"object_id":"topic:2","scheme":"manifesto","scheme_version":"mp_v5","category_id":"411","status":"PROVISIONAL"}],"sentiment":[{"object_id":"claim:5","target_id":"signifier:4","polarity":"mixed","evidence_id":"edge:5","status":"PROVISIONAL"}]}
```
Illustrative IDs and categories, not an actual classification. Acceptance of lexical link is not acceptance of an ideological interpretation. Source propositions and theoretical relation objects remain unchanged.

## 4. Resource matrix / configurable defaults

A = adopt lightweight vocabulary or optional reference, M = map selected concepts only, D = defer, R = reject as required dependency. Minimum fields below describe the local projection, not the upstream ontology. Optional metadata: labels, aliases, language, parent, definitions, source URI, validity dates as applicable. Independently enable/disable and pin exact release/revision and license at registry import time. A license marked CHECK is a blocking pre-adoption verification, not permission to redistribute. Default resources are proposed configuration entries, not downloads or active dependencies.

| Resource (primary source) | Module / purpose | Minimum → optional fields | Version/license and language | Match / disposition |
|---|---|---|---|---|
| [spaCy NER](https://spacy.io/api/entityrecognizer) | 1 entities | label, mention/unit ID → score, model | pin spaCy + each model; code MIT, model terms check; language-specific | exact model output; A |
| [W3C Web Annotation](https://www.w3.org/TR/annotation-model/) | 1 evidence | target/unit ID → selector | 2017 Recommendation; W3C terms; language-neutral | map source units; M |
| [OntoLex-Lemon](https://www.w3.org/2016/05/ontolex/) | 1/2 lexical variants | form, language, registry ID → sense/reference | 2016 community report; W3C terms; multilingual | exact aliases then candidates; M |
| [Semiotics OWL Pattern](https://ontologydesignpatterns.org/wiki/Submissions:Semiotics) | 1 expression/meaning/reference | sign ID, referent or interpretation link | revision/license CHECK; language-neutral | map relations only; M |
| [SKOS](https://www.w3.org/TR/skos-reference/) | 1/2 concept labels | ID, label, lang → broader/related | 2009 Recommendation; W3C terms; multilingual | exact label/alias vs relatedness; M |
| [PODIO](https://podio.linkeddata.es/) | 2 political communication | proposal/discourse reference, actor/target → platform/time | ontology release/license CHECK; language-neutral model | map existing claim/actor IDs; M |
| [ASAP](https://popwords.github.io/ontology/index-en.html) | 2 speech acts/populist rhetoric | speech act ID, speaker/context → political role at time | ontology release/license CHECK; language-neutral model | evidence-based contextual links; M |
| [Manifesto coding scheme](https://manifesto-project.wzb.eu/coding_schemes/mp_v5) | 2 political content/evaluation | scheme version, category ID → hierarchy | mp_v5 candidate; exact handbook/data terms CHECK; multilingual corpus | code IDs; A |
| [ManifestoBERTa](https://manifesto-project.wzb.eu/information/documents/manifestoberta) | 2 optional independent classifier | category ID, model revision, unit → scores | 56topics.sentence.2026.1.1 / context.2025.1.1 documented variants; weights/license and codebook mapping CHECK; multilingual | sentence/context classification; A optional baseline; no automatic equivalence with CAP |
| [Comparative Agendas Project](https://www.comparativeagendas.net/) | 2 policy topics | topic ID, codebook version → national subtopic | master and country release/license CHECK; national languages | approved mapping or human coding; A |
| [EuroVoc](https://op.europa.eu/en/web/eu-vocabularies/dataset/-/resource?uri=http%3A%2F%2Fpublications.europa.eu%2Fresource%2Fdataset%2Feurovoc) | 2 multilingual EU vocabulary | concept URI, label/lang → broader | pin EU dataset release/reuse terms CHECK; multilingual | exact/alias, semantic candidates; A |
| [YSO](https://finto.fi/yso/en/) | 1/2 Finnish terms | URI, label/lang → broader | pin Finto export/reuse terms CHECK; FI/SV/EN | exact/alias then candidate; A |
| [ParliamentSampo](https://seco.cs.aalto.fi/projects/semparl/en/) | 1 public Finnish political actors | URI, label → role, dates | published CC BY 4.0; snapshot CHECK; Finnish parliamentary context | approved local list then authority; A |
| [Wikidata](https://www.wikidata.org/) | 1 public entities | QID, label/lang → aliases, type | CC0 structured data; date/revision pin; multilingual | type/context disambiguation; A |
| [Party Facts](https://partyfacts.org/) | 1 parties | party ID, name → country/time | release/license CHECK; international | candidate name + country/time; A |
| [EP Open Data](https://data.europarl.europa.eu/) | 1 MEPs/groups | URI, name → mandate/date | dataset release/reuse CHECK; multilingual | role/time and exact aliases; A |
| [DNA](https://github.com/leifeld/dna) | 3 optional statement model | actor, organization, concept, agreement, date, document/span → project variables | pin version/license CHECK; project languages | map approved statements, no official OWL ontology established; D |
| [DATS](https://dats.science/core-concepts/) | 1/2 codebook/annotation precedent | code ID, annotation target → hierarchy, memo | pin release/license CHECK; project languages | compare hierarchical project-specific codes/span and image regions; M, not software integration |

DATS demonstrates reusable project-maintained codes with evidence anchors; DNA demonstrates configurable statement variables, not a universal political ontology. Country researchers own local aliases/topic additions and may maintain separate namespaces. Phase 3 may later consume accepted IDs and evidence-linked graph relations for actants, assemblages, DNA and controversy maps; defer RDF/OWL, IBIS, AIF and MARDY design. No mandatory Phase 3 dependencies.

## 5. Emotional expression and sentiment — recommendation

Compare **target-dependent polarity only** (positive/neutral/negative, plus mixed and unknown) against a MORES-compatible emotional expression extension. Recommend the latter as an optional research vocabulary, not automatic internal emotion inference. Political anger and fear can both be negative but have different mobilizing functions; hope and pride matter for collective identity. Ask EP24 collaborators which codebook they already use before choosing. Distinguish target of evaluation, expressed emotion, speaker/quoted speaker, political stance, affective articulation. Never infer emotions from biometric/appearance cues as psychological facts.

| Existing approach | Label scheme / measurement | Disposition |
|---|---|---|
| [MORES Pulse AI](https://mores-horizon.eu/toolkit/mores-pulse-ai), [MORESPulse](https://huggingface.co/MORES-horizon/MORESPulse) | anger, fear, disgust, sadness, joy, none; text model card also maps to coarse polarity, not target-aware | compare first; optional local classifier only after approval |
| [MORES emotions9](https://huggingface.co/MORES-horizon/MORES_emotions9) | above plus enthusiasm, hope, pride | compare extended list, especially politically mobilizing positive affect |
| [GoEmotions](https://github.com/google-research/google-research/tree/master/goemotions) | 27 emotions + neutral; English Reddit, multilabel | contrast granularity, not default |
| [openSMILE](https://github.com/audeering/opensmile) | acoustic features (e.g. pitch, loudness, spectral/prosodic descriptors); any emotion labels depend on downstream classifier | reference only; do not install |
| [Praat](https://github.com/praat/praat.github.io) | phonetics/acoustics, not a built-in universal emotion codebook | reference only; do not install |
| [AffectNet TFLite conversion](https://huggingface.co/pat229988/AffectNet-face-to-emotion-tflite) | neutral, happiness, sadness, surprise, fear, disgust, anger; face-image class output, not proof of felt emotion | compare label list only; do not integrate biometric inference |

Both MORES cards advertise CC BY 4.0 but gate weights for academic use; training description specifies EN/DE/FR/PL/SK/CS/HU, despite eight language tags. Finnish, Portuguese and other project language performance needs validation. Pin exact model revisions after access/terms review. No external API or private data transfer. Separate “none detected”, not assessed, unknown/ambiguous; not the same as neutral sentiment. Preserve explicit evidence and timestamps; do not infer a target from the emotion label. A Phase 1 cue (e.g. observable emphatic speech) may support a Phase 2 interpretation, never establish a private mental state. No continuous emotion intensity or added dependencies in core. Compare MORES6 vs MORES9 and polarity-only with agreement, per-language/domain class metrics, target accuracy and abstention; no adoption until EP24 researchers/Tomi decide.

## 6. Registry, resolution and researcher approval

Illustrative YAML (public synthetic example only):
```yaml
version: demo:1
resources:
  manifesto: {enabled: false, release: mp_v5}
  manifestoberta: {enabled: false, release: 56topics.sentence.2025.1.1}
  cap: {enabled: false, release: pending_review}
  eurovoc: {enabled: false, release: pending_review}
  yso: {enabled: false, release: pending_review}
entries:
  - id: signifier:ai
    type: signifier
    labels: {en: AI, fi: tekoäly}
    aliases: {en: [artificial intelligence]}
    status: approved
```
All registry releases remain disabled until licensing/versions checked and human approval. Workflow: privacy-screen input locally first (unknown public status → private by default); public entities match approved canonical names/aliases with context, then authority candidates using only eligible public data; spaCy PhraseMatcher exact expressions, Matcher lemmas/patterns, RapidFuzz spelling, multilingual embeddings for candidate translations/similarity. Ambiguity or no reliable match → pending proposal with nonidentifying reviewer context and candidate IDs. Never promote fuzzy/semantic similarity to same_as. Human confirms, revises, splits or rejects; only accepted entries enter versioned registry. Store reviewer ID/time, source resource version and reversible supersession in restricted project review records. Do not equate different political meanings by translation alone.

Anonymize non-public people before any external query or enrichment persistence; no private names/handles in sidecars, proposals, exports or logs, even failed matches. Only use supported safe category (e.g. Finnish Activist) where explicit evidence and re-identification review permit; otherwise Anonymous Person/Actor. Anonymous category is never identity; local nonidentifying per-project IDs only when necessary, no cross-project linkage. Scrub URLs, quotes, metadata and rare trait combinations from public exports, and keep raw evidence access restricted. Public-figure eligibility itself needs a documented review. Country-specific registries and runtime data stay in private data directories, not Git.

## 7. Validation / acceptance

- Synthetic baseline: standalone runs after either module; disabled mode leaves analysis bytes unchanged; versioned deterministic sidecars and stable references, no data duplication.
- Existing contract adapters: verify referential integrity, missing modalities, unknown and ambiguous values, model/run lineage, round-trip where applicable; no new persisted contract fields without separately reviewed migration.
- Entity precision/recall, ambiguous aliases across languages/time, homonyms, public/private names, reviewer rejection and rollback; spies ensure zero private external queries or logs.
- Topic validation: compare Manifesto classifier with human codebook annotations; CAP/EuroVoc/YSO assignments separate; check language-specific error, codebook version and category IDs; no unreviewed translation merges.
- Emotion validation: preregister sample across language, modality, actor type and project; double coding and adjudication, agreement and per-class precision/recall, target correctness, irony, quoted/reported affect, no visible cue, conflicting modalities, abstention. Report uncertainty and failures, not just aggregate accuracy. Restricted EP24 only under its project rules; no public row-level examples.
- Non-goals: no LLM/RAG integration, analysis redesign, codebook/prompt edits, production job changes, biometric emotion recognition, auto-confirmation of discourse claims, entire ontology imports, Phase 3 implementation or extra infrastructure.

**Review requested:** (1) approve separate sidecar design and 18-label common vocabulary; (2) approve distinction between lexical normalization and theoretical interpretation; (3) select polarity only, MORES6, or MORES9 as optional candidate vocabulary with EP24 colleagues; (4) assign country researchers ownership and authorize exact version/license verification and later implementation separately. Outstanding: several upstream license/version checks explicitly marked CHECK, no model runs or empirical validation performed, no consultation with EP24 researchers yet. Keep issue open and all acceptance boxes unchecked until reviewed.

## Review status, 6 December

This consolidates the earlier proposal for human review, not an accepted implementation specification. See the [license verification follow-up](https://github.com/TomiToivio/LaclauGPT/issues/160#issuecomment-7438986627) for corrections and restrictions; that follow-up supersedes conflicting version/license claims above. CAP remains disabled/deferred pending decision; all other external resources remain disabled until approved and pinned. Prefer polarity plus target as the initial baseline; compare MORES6/9 only with EP24 researchers. #164 source profile and #446 source importer merged, but #163 identity remains unresolved; Stage 1 relocation #453 changes the owning implementation. No core prompt, schema, pipeline, dependency or ontology adoption is authorized by this document. Human decision: accept sidecar scope and privacy workflow, choose emotion benchmark and approve resource policy.