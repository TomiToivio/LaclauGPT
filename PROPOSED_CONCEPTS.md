# PROPOSED_CONCEPTS.md

**Status: proposal, not approved, not implemented.** Nothing in this file is a semantic contract
yet, no prompt reads it, no schema enforces it and no code depends on it. It exists so that Tomi can
write the concept list for each analysis step himself, by taking, editing or rejecting entries here.

Source issues: [#190](https://github.com/TomiToivio/LaclauGPT/issues/190) (AC/DT inspirations,
Carpentier's *Discursive-Material Knot*, optional Stage 3), with the registry it extends in
[`THEORY.md` §14](THEORY.md) and the AC/DT stance in
[`docs/ACDT_METHOD_CONTRACT.md`](docs/ACDT_METHOD_CONTRACT.md).

## How to use this file

1. Each section is one step of the analysis chain (`laclaugpt/step_01..07` in
   `LaclauGPT-Data-Analysis`, plus the optional Step 0 gate and the optional Stage 3 layer).
2. Inside a section, every entry is a candidate for **that step's concept list**. Edit the working
   definition, delete the entry, or promote it into `THEORY.md` §14 — the decision is yours.
3. `✔` marks a concept that already exists in `THEORY.md` §14 (do not re-invent its id). `proposed`
   marks an id that does not exist anywhere yet. `method` marks a concept that must never become a
   label, field or classifier.
4. Nothing here authorises a prompt, schema or code change. Steps 1–7 are TOMI-LOCKED; a concept
   list is input to your manual edit of the step, not a substitute for it.

## Map: where concepts may enter, and what they may do there

| Step | Concept families | May label a document? |
|---|---|---|
| 0 relevance gate (optional) | gate vocabulary only | yes, but only `relevance` |
| 1 preprocess | evidence and derivation vocabulary (`ev.*`) | no |
| 2 modality routing | social-semiotic description (`ss.*`) | descriptive only |
| 3 summary | descriptive reporting (`desc.*`) | descriptive only |
| 4 Laclau analysis | discourse theory (`dt.*`), Palonen (`pal.*`), populism (`pop.*`) | yes, as `PROVISIONAL` candidates |
| 5 postprocess | contract vocabulary (`status.*`) | yes, as status |
| 6 DNA (optional) | discourse network (`dna.*`) | yes, from explicit coding only |
| 7 SNA (optional) | network observation (`sna.*`) | yes, from observed ties only |
| Stage 3 (optional, experimental) | Carpentier DMA (`dmk.*`) | no — see the warning in that section |
| everywhere | AC/DT method concepts (`method.*`) | **never** |

The single most important rule in this file: **method concepts and the Stage 3 ontology are not
document labels.** They justify and constrain the workflow; they do not classify a post.

---

# Step 0 — relevance gate (optional, off by default)

No discourse-theoretical concept belongs here. The gate answers one question — is this record in
scope for the study — and must not smuggle theory in as a side effect.

| Proposed id | Definition | Must not become |
|---|---|---|
| `gate.relevance_decision` | `in_scope` / `borderline` / `out_of_scope` for the configured study | a proxy for political importance or for quality |
| `gate.relevance_basis` | the observable reason for the decision, with the source field it came from | a topic label |

---

# Step 1 — preprocess

Derived representations only: transcript, OCR, sampled frames, translation. This step never
interprets. Its concepts are about **where the text came from**, which is the AC/DT computational
leg's provenance requirement (Lindgren) in its most concrete form.

| Proposed id | Definition | Must not become |
|---|---|---|
| `ev.derived_representation` | a text/visual representation produced from media: `transcript`, `ocr`, `frame`, `translation` | a claim about what the post means |
| `ev.derivation_uncertainty` | typed uncertainty of a derivation: `ocr`, `asr`, `translation`, `frame_sampling`, `speaker`, `missing_modality` | a confidence score that gets multiplied into correctness |
| `ev.source_field` | the exact field, offset or timestamp the representation came from | a citation of the post's argument |

✔ Already normative: missing evidence is represented, never filled in silently
(`docs/SOCIAL_SEMIOTIC_PREANALYSIS.md`, data-contract items 1 and 9).

---

# Step 2 — modality routing and the semiotic description

Vocabulary source: `docs/SOCIAL_SEMIOTIC_PREANALYSIS.md` (Halliday's metafunctions, Kress and van
Leeuwen, Martinec and Salway, Wanselin et al.). This is the vocabulary the first pass already uses;
the list here is only a proposal for how to name it in a concept list.

| Proposed id | Definition | Must not become |
|---|---|---|
| `ss.modality` | observed semiotic mode: linguistic, visual, auditory, gestural, spatial, typographic, symbolic, temporal/editing, interface, metadata | a discourse type |
| `ss.semiotic_resource` | the specific resource used within a mode (e.g. gaze, colour, subtitle, watermark) | a signifier in the Laclauian sense |
| `ss.affordance` | an interface or platform possibility the material observably offers | material agency; a cause of discourse |
| `ss.denotation` | what is observably written, shown, said, arranged or exposed | an interpretation of what it does politically |
| `ss.connotation` | a cautious, evidence-based reading beyond denotation, with alternatives | a political classification |
| `ss.composition` | layout, salience, foreground/background, centre/periphery, reading order, sequence, emphasis | a hierarchy of importance in the argument |
| `ss.intermodal_relation` | `redundancy`, `extension`, `elaboration`, `contrast`, `ambiguity` between modes | a resolved meaning when the modes conflict |
| `ss.metafunction` | ideational / interpersonal / textual, used descriptively | an interpersonal stance, let alone an ideology |

Hard negative, already normative and worth repeating in any concept list: this step must not emit
analyst classifications for signifiers, nodal points, chains, antagonisms, populism, ideology,
hegemony, political subjects or sentiment.

---

# Step 3 — descriptive summary

The first descriptive pass: what the record says, which entities and topics it names, which claims
and demands it makes, which futures it imagines. These are **reported** categories, not
discourse-theoretical ones, and the distinction has to survive into the naming.

| Proposed id | Definition | Must not become |
|---|---|---|
| `desc.claim` | an assertion the record makes, quoted or attributed | a demand, an articulation |
| `desc.demand` | a request or claim addressed to someone, as reported | `dt.demand` — the Laclauian category is a later, evidenced judgement |
| `desc.entity` | a named actor, organisation, platform or place | a collective subject |
| `desc.topic` | what the record is about, in the record's own terms | a formation, a discourse |
| `desc.imagined_future` | an explicit future the record projects | an imaginary in Palonen's sense |
| `desc.salient_sign` | a sign the record foregrounds, with the observable basis for salience | a nodal point or empty signifier |

The temptation to reuse `demand` and `imagined_future` from the theory vocabulary is the main risk
in this step. If the ids are shared, the step becomes a theory step by accident.

---

# Step 4 — Laclau analysis (the Stage 2 core)

This is the step where a document may carry discourse-theoretical candidates. All of them are
`PROVISIONAL`; corpus-level concepts need corpus validation. Entries marked ✔ already exist in
`THEORY.md` §14 with an id — use those ids unchanged.

## 4a Candidate signifiers and the relational base

| Id | Concept | Note |
|---|---|---|
| proposed | `dt.signifier_candidate` | a form the record uses that could carry a differential position; the weakest, most rejectable claim in the step |
| ✔ `DT_ELEMENT` | element | difference not yet articulated into a discourse |
| ✔ `DT_MOMENT` | moment | differential position articulated within a discourse |
| ✔ `DT_DISCOURSE` | discourse | structured but incomplete totality; never a topic or a cluster |

## 4b Articulation, equivalence, difference

| Id | Concept | Must not become |
|---|---|---|
| ✔ `DT_ARTICULATION` | relation among elements that modifies their identity | co-occurrence, similarity, topic membership |
| ✔ `DT_EQUIVALENCE` | relation linking heterogeneous elements through a shared limit or positioning | semantic similarity, literal identity |
| ✔ `DT_DIFFERENCE` | relation preserving or expanding differentiated positions | "the opponent's side" |

## 4c Frontier, Us/Other, antagonism

| Id | Concept | Note |
|---|---|---|
| proposed `DT_FRONTIER` | the boundary produced by equivalence that excludes a constitutive outside | named in `THEORY.md` §3 and in the Formula, but not yet a registry id; decide whether it is one concept or two (`us` / `other`) |
| proposed `DT_US` / `DT_OTHER` | the two sides a frontier constitutes | Palonen's Us and Other are analytical positions, not actor labels |
| ✔ `DT_ANTAGONISM` | constitutive limit where an outside is represented as preventing identity | criticism, negativity, disagreement |

## 4d Naming and partial fixation

| Id | Concept | Must not become |
|---|---|---|
| ✔ `DT_NODAL` | nodal point: privileged signifier that partially fixes relations | frequency, degree, betweenness |
| ✔ `DT_FLOATING` | floating signifier: contested between competing articulations | polysemy |
| ✔ `DT_EMPTY` | empty signifier: particular signifier representing an equivalential chain or absent fullness | vagueness, a missing definition |

## 4e Subjects, affect, formation

| Id | Concept | Note |
|---|---|---|
| ✔ `DT_COLLECTIVE_SUBJECT` | provisional political subject produced through articulation and representation | group mention only |
| ✔ `DT_AFFECT` | affective loading through which signification acquires political force | a sentiment score, a fixed positive/negative mapping |
| proposed `dt.formation` | a provisional ideological formation the record participates in | the six AI26 labels are reproducibility anchors, not a closed ontology; a record may overlap or stay unclassified |

## 4f Populism and the Palonen layer

| Id | Concept | Note |
|---|---|---|
| ✔ `POP_LOGIC` | populism as an affective-antagonistic political logic | the word "people", anti-elitism, emotion, an ideology label |
| ✔ `POP_FORMULA` | Us^(Affects) + Frontier^(Affects); heuristic, not mathematics | a score |
| ✔ `PAL_POLARISATION`, `PAL_FRINGE`, `PAL_MAINSTREAM`, `PAL_COMPETING` | relational dynamics | permanent actor labels |
| ✔ `PAL_MYTH`, `PAL_IMAGINARY` | recurrent reference point; sedimented horizon | a frame inventory |
| ✔ `DT_HEGEMONY` | contingent articulation assuming a wider organising function | frequency; a single-document assertion |

---

# Step 5 — postprocess

Not theory: the contract that keeps the theory honest. Worth its own small list because these are
the fields a reader checks first.

| Proposed id | Definition | Note |
|---|---|---|
| `status.provisional` | every Laclau object is provisional until human review | already the rule |
| `status.corpus_validation_required` | a corpus-level claim carried by one record | hegemony, polarisation, imaginary |
| `status.abstained` | the step declined to code, with a reason | a required outcome, not a failure |
| `status.evidence_ref` | pointer from a coded object to the source field that supports it | no evidence, no object |
| `status.not_available` | the field exists but the datum does not | never invented |

---

# Step 6 — Discourse Network Analysis (optional)

The step's own rule decides the concept list: *Laclauian themes, demands and signifiers alone are
not binary stances*, and the step abstains when no explicit coding exists.

| Proposed id | Definition | Must not become |
|---|---|---|
| `dna.statement` | an explicitly coded, evidence-linked statement by a named actor | a summary sentence |
| `dna.actor` | the actor the statement is attributed to, with the attribution basis | an inferred stakeholder |
| `dna.concept` | the shared concept or signifier the statement is about | a topic model output |
| `dna.stance` | `support` / `reject` / `neutral` / `ambiguous`, from explicit coding only | a sentiment score; a stance inferred from a theme |
| `dna.congruence` | shared stance between two actors on a concept | a social tie |

---

# Step 7 — Social Network Analysis (optional)

The rule here is the same shape: *shared topics, DNA agreement and semantic similarity do not
establish social ties*. Only observed communication relations enter.

| Proposed id | Definition | Must not become |
|---|---|---|
| `sna.actor` | a node with provenance back to the source records | a "discourse participant" in general |
| `sna.observed_tie` | a tie the metadata or reviewed coding reports: mention, reply, repost, follow, co-appearance | a similarity edge |
| `sna.direction` | direction of the observed tie where it exists | an inferred influence |
| `sna.tie_type` | the kind of observed relation | a discourse relation |

Cross-step invariant to keep visible in the list: **centrality is not a nodal point, agreement is
not equivalence, and a dense cluster is not a hegemony.**

---

# Optional, experimental Stage 3 — Carpentier's discursive-material knot

Source: Carpentier, N. (2017). *The Discursive-Material Knot: Cyprus in Conflict and Community
Media Participation*. Peter Lang. https://doi.org/10.3726/978-1-4331-3754-9. Consulted via the
private library note; folios are not claimed here, so no page-level citation is offered.

**Read this before using any entry.** The knot is an **ontological** claim and the assemblage is its
**ontic** operationalisation. Neither is a document-level label. The four components are analytical
distinctions inside one overdetermined phenomenon, not entity classes, and a single post cannot
evidence an assemblage, a material invitation or an agonistic relation. Everything below belongs to
a disabled-by-default experimental layer that must not alter Stage 1/2 outputs.

## 3a The knot and the assemblage

| Proposed id | Definition | Must not become |
|---|---|---|
| `dmk.knot` | constitutive entanglement of the discursive and the material, neither privileged | a label; a variable |
| `dmk.assemblage` | the ontic, contingent arrest of those flows into a particular discursive-material combination | a synonym for discourse, for a topic cluster or for an actor-network |
| `dmk.component_discursive` | the signifying practices at issue | "the text" |
| `dmk.component_material` | the material arrangements at issue | a generic "context" field |
| `dmk.component_structure` | sedimented structural conditions | a confounder |
| `dmk.component_agency` | the capacity to act that the arrangement distributes | an individual intention |

## 3b Material vocabulary

| Proposed id | Definition | Note |
|---|---|---|
| `dmk.machine` | a technological arrangement with effects on what can be said and done | observe, do not attribute discourse to it |
| `dmk.proto_machine` | an arrangement not yet functioning as a full machine | Carpentier's own category — keep his word |
| `dmk.architecture` | built or designed space structuring participation | affordance, not cause |
| `dmk.body` | embodied presence, capacity and appearance | not a demographic attribute |
| `dmk.organisational_machine` | an organisation that operates as a machine | not an "actor" in the SNA sense |
| `dmk.affordance` | what the arrangement observably allows | an intention behind it |
| `dmk.invitation` | the way an arrangement invites a practice or reading | an audience effect measured from one post |
| `dmk.investment` | what actors put into the arrangement | affect in the `DT_AFFECT` sense |
| `dmk.dislocation` | disruption of an established arrangement | crisis as explanation |
| `dmk.disruption` | the observable break itself | a dislocated subject |

## 3c Participation, rhizome, agonism

| Proposed id | Definition | Note |
|---|---|---|
| `dmk.rhizome` | connection, heterogeneity, multiplicity, asignifying rupture, cartography | **not** a network graph; a graph is a representation, the rhizome is a principle |
| `dmk.participation` | a floating signifier; access and interaction are prerequisites, not equivalents | a binary present/absent field |
| `dmk.participatory_assemblage` | a community-media organisation theorised as participation plus agonism | a label for a platform |
| `dmk.agonism` | a we/they relation where adversaries recognise each other's legitimacy — conflictual consensus | absence of antagonism, politeness, "civil" tone |
| `dmk.conflict_transformation` | movement from antagonism toward agonism | a measured outcome from text alone |

## 3d Method terms

| Proposed id | Definition | Note |
|---|---|---|
| `dmk.dma` | discourse-material analysis: primary, secondary and tertiary sensitizing concepts | a coding manual |
| `dmk.sensitizing_concept` | a concept that suggests directions along which to look | a classifier |

## Compatibility limits to state whenever Stage 3 is used

- Carpentier keeps a **broadly anthropocentric definition of discourse**. Non-humans invite, disrupt
  and dislocate, but do not produce discourse in his sense. That is why a platform, an algorithm or
  an LLM must not be said to "articulate" anything here.
- The book does **not** complete the Spinoza → Deleuze & Guattari → Hardt & Negri → DeLanda
  synthesis, and does not develop Spinoza, Hardt or Negri in any sustained way. Hayles, Braidotti,
  Shaviro and Bennett cannot be imported as if it had.
- `dmk.*` is a material/assemblage extension of the discourse-theoretical leg. It is not a fourth
  founder of AC/DT and not a replacement for Laclau–Mouffe.

---

# Method concepts (AC/DT) — never codable

The three legs of AC/DT contribute **commitments**, not categories. If any of these appears as a
prompt field, a coding rule or a validation label, that is a defect.

| Concept | Leg | What it licenses | What it forbids |
|---|---|---|---|
| `method.pluralism` | Feyerabend | combining methods when the research question warrants it | a single pipeline presented as neutral |
| `method.counterinduction` | Feyerabend | seeking evidence that contradicts the prevailing reading | confirming the frame with more of the same |
| `method.proliferation` | Feyerabend | entertaining rival interpretations | premature closure on one coding |
| `method.incommensurability` | Feyerabend | saying that two vocabularies do not translate cleanly | forced equivalence between them |
| `method.theory_laden_observation` | Feyerabend | declaring what the observation was made through | "raw data" claims |
| `method.monism_check` | Feyerabend | a review question: why this method and not another? | using it as a score |
| `method.datafication` | Lindgren | treating data as selected and constructed | data as self-explanatory |
| `method.theoretical_io` | Lindgren | the loop between theory, computation, close reading and theorisation | one-directional "theory then test" |
| `method.proxy` | Lindgren | embeddings, topics and similarity as proxies that need close reading | a proxy reported as a measurement of articulation, equivalence, nodal points or hegemony |
| `method.close_reading` | Lindgren | going back to the primary material | trusting aggregate output alone |
| `method.provenance` | Lindgren | recording versions, parameters and evidence paths | an unversioned result |

**"Anything goes" must never enter a prompt, a coding rule or a validation step.** In Feyerabend it
is a reductio of rationalist method-worship, not a research recipe. The operative lesson is
methodological pluralism **plus** accountability: multiple methods, explicit provenance, sensitivity
analysis, human review and the right to contest the frame.

---

# Compatibility and non-equivalence matrix (proposal for #190 item 2)

Read across, not down: the left column is the Stage 3 term, the right columns say what it can and
cannot be translated into. Conflicts are marked, not collapsed.

| `dmk.*` | Nearest `dt.*` / `ss.*` | Relation | Do not merge because |
|---|---|---|---|
| `dmk.knot` | `DT_DISCOURSE` | different level | ontology vs a structured totality produced by articulation |
| `dmk.assemblage` | `DT_ARTICULATION` | analogous, not equivalent | an assemblage is an ontic arrest of flows; articulation is a relation among elements |
| `dmk.component_material` | `ss.affordance`, `ss.semiotic_resource` | narrower in `ss.*` | `ss.*` describes what is observable in a text; the material component includes arrangements outside it |
| `dmk.component_structure` | — | no counterpart | `dt.*` has sedimentation and contingency but no structural component |
| `dmk.invitation` | `DT_AFFECT` | different mechanism | invitation is a property of an arrangement; affect is an investment by subjects |
| `dmk.participation` | `DT_COLLECTIVE_SUBJECT` | different object | participation is a practice and a floating signifier; a collective subject is a representational product |
| `dmk.agonism` | `DT_ANTAGONISM` | contrast pair | agonism is a we/they relation with mutual legitimacy; antagonism is a constitutive outside |
| `dmk.rhizome` | `sna.observed_tie` graph | representation vs principle | a graph is a cartography of observed ties, not a rhizome |
| `dmk.sensitizing_concept` | a codebook entry | different function | a sensitizing concept orients looking; a codebook entry classifies |

Two rules that follow from the matrix and that any Stage 3 implementation should be tested against:

1. **No elevation.** A `dmk.*` observation never becomes a `dt.*` finding without separate
   discourse-theoretical evidence.
2. **No demotion.** A `dt.*` relation is never re-described as "material" merely because a platform
   mediated it.

---

# Open questions for Tomi

1. **Frontier.** Should `DT_FRONTIER` be one registry concept or two (`DT_US` / `DT_OTHER`)? The
   Formula needs both positions; the registry currently has neither.
2. **`dt.demand`.** Step 3 already reports demands descriptively. Does the Laclauian demand get its
   own id (`DT_DEMAND`) so the two never share a field, or does the descriptive one stay `desc.*`
   only?
3. **Formation.** Does the formation belong in `THEORY.md` §14, or do the six AI26 labels stay a
   reproducibility anchor owned by the codebooks without a registry id?
4. **Step 3 vocabulary.** Are `desc.claim` / `desc.demand` / `desc.imagined_future` acceptable as a
   separate namespace, or should the descriptive pass stay free of ids altogether?
5. **Stage 3 scope.** Does Stage 3 get its own schema version and a disabled-by-default flag, or is
   it a documented non-goal for now?
6. **`dmk.*` granularity.** Fifteen Carpentier terms is a lot to carry. Which subset is worth
   operationalising first — knot/assemblage/four components, or the material vocabulary?
7. **Method concepts.** Do `method.*` entries belong in `THEORY.md` at all, or only in
   `docs/ACDT_METHOD_CONTRACT.md` where the method-monism check now lives?
8. **Rhizome.** Is `dmk.rhizome` worth keeping as a term at all, given the standing risk that a
   reader takes a network graph for it?

Nothing in this file changes a prompt, a schema, a step or an output. It is a list of things to
decide.
