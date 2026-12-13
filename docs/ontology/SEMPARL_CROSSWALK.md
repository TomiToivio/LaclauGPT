# SemParl / ParliamentSampo vocabulary crosswalk (#321, layer 5 of #293)

Status: draft crosswalk — **no ontology import and no mandatory external calls**.

This documents how the published SemParl / ParliamentSampo model and the Parliament of
Finland (PoF) ontology *relate to* the AI26 ontology vocabulary (layer 5 of #293). It is a
mapping analysis for the layered parliamentary context in #321, not an import and not a
claim that the two vocabularies are identical. Sources are checked on the access date;
machine-readable schema files still need verification before any import decision.

## Sources checked (2026-12-12)

| Source | Type | Verified content |
|---|---|---|
| SemParl project page | https://seco.cs.aalto.fi/projects/semparl/en/ | project scope; publication list; LOD infrastructure links |
| Hyvönen et al. 2021 | `hyvonen-et-al-semparl-2021.pdf` | ParliamentSampo: Parliament of Finland on the Semantic Web; S-KG (Speech Knowledge Graph) + P-KG (prosopographical knowledge graph); ~1M plenary speeches since 1907 |
| Hyvönen et al. 2023 | `hyvonen-et-al-ps-ontology-2023.pdf` | A data-driven approach to create an ontology of parliamentary work; **PoF ontology classes: Person, Party, Committee, parliamentary group, Organization**; person instances 2828, party instances 44; datasheets linking parliamentary groups ↔ parties; time expressions |
| Linked Data Finland service | `https://ldf.fi/semparl` | HTTP 303 (redirect) on bare namespace; endpoint schema not verified this pass |

No ontology RDF/TTL file was downloaded in this pass; the class list above is from the
peer-reviewed paper text, not from a machine-readable schema. Mark every mapping below
`import=pending` until the actual OWL/SKOS/Turtle is downloaded and diffed.

## Semantic mapping: SemParl/PoF → AI26 ontology (layer 5)

| SemParl/PoF notion (source) | AI26 ontology candidate | Import status | Notes |
|---|---|---|---|
| Person (2828 instances incl. MPs; biographical data fi/sv/en) | `Person` (Stage 0 entity type, #313 resolver; actor in Stage 1) | pending | Canonical people live in the shared entity registry (#270); SemParl IDs become external-authority IDs, not alternative canonical IDs |
| Party (44 instances; inception/dissolution years) | `Organization`/`Party` arena-agnostic actor type | pending | Keep `party` distinct from `parliamentary group` and `EP group` (existing entity-layer rule) |
| Parliamentary group | `Organization` subgroup; never merged with party | pending | Datasheet linking groups ↔ parties is an external mapping, import pending review |
| Committee (16 permanent committees in PoF) | `Organization` (institution) | pending | Additional institutional source, not a new ontology class |
| Speech (S-KG; plenary speeches; transcript/audio/video) | Stage 1 `speech` / `transcript` asset with source + time span | pending | Reuse Web Annotation/media fragment links; do not duplicate the whole S-KG |
| Session / plenary session | Stage 0 source-scoped `event`/`session` context; time-bound | pending | Distinguish session (meeting) from speech (item) from vote (decision) |
| Vote | Stage 2 evidence; time-valid; never inferred from “without a vote” (see #321 UN fixture note) | pending | `no vote inference from absence` rule (A/RES/78/265 fixture) |
| Temporal membership / mandate | Time-valid affiliation; valid-from/to or unknown | pending | Person ↔ mandate ↔ party/group with role dates; drift-proof for historical records |
| Parliament (PoF as institution) | `parliament` entity type / institution | pending | Arena and institution kept separate from contextual layer |
| Evidence provenance (LOD service, datasheets, XML source) | PROV-O-style provenance in evidence envelope | pending | Record source, extraction date, version, rights before import |

## Rules adopted from the mapping (no schema change yet)

1. **Context layer ≠ institution.** The UN/global, EU, national layers of #321 are
   *selectors* for context, never a claim that a person belongs to that institution.
2. **Person ≠ mandate ≠ affiliation.** Bernie Sanders = one canonical person, US Senate
   actor under the global layer, no UN role (per the #321 verified fixture). Li Andersson =
   one canonical person with time-valid national and EP roles.
3. **External vocabularies stay external.** SemParl/Eduskunta/EU vocabularies are
   referenced by stable IDs in the entity registry; they are not merged into the AI26
   ontology in this pass, and no mandatory external call is introduced.
4. **No vote inference from absence.** Adoption “without a vote” or sponsorship does not
   generate yes/no country votes; a bill record stays a bill, not an enacted law.

## Open decisions (blockers)

- Machine-readable SemParl/PoF OWL/SKOS/Turtle file not yet downloaded/verified — needed
  before any `import=approved` mapping is claimed. Exact class/property names in this
  crosswalk are paper-derived and may differ from the shipped schema.
- License of the PoF ontology and LDF endpoint terms need review before reuse.
- Whether `parliamentary group` membership dates are available/required for AI26 stage
  datasets is an analysis-contract question (#313/#342), not an ontology decision here.

Cross-references: #321 (parliamentary layers), #293 (layer 5), #313 (entity resolution),
#270 (canonical entities, private), EU_PARLIAMENTARY_ARENA.md (arena vocabulary).