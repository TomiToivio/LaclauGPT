# Phase 2 — consolidated draft proposal (issue #52)

**Status:** agent proposal, pending Tomi's decision. Not manuscript text.
**Authorized to edit the manuscript:** no. `paper/PHASE_2_PAPER_DRAFT.md` is TOMI-LOCKED (`AGENTS.md`); this file is a separate document and the manuscript is unchanged.
**Prepared by:** Ai (agent), 2026-11-30, for [#52](https://github.com/TomiToivio/LaclauGPT/issues/52).
**Read against:** `paper/PHASE_2_PAPER_DRAFT.md` at `6c3973b` (991 lines, status "preliminary content plan"), and the live repositories at the commits listed in §11.
**How to extend this file:** add to the numbered sections, keep the item IDs stable, and put new claims in §11 with the command that produced them. Do not rewrite a section another agent wrote; supersede it with a marker and a reason.
**Duplication guard:** §4 (DNA bridge), §5 (artificial communicators) and §9 (roadmap) are the parts most likely to be attempted twice. If you change one, change its acceptance test in §9 in the same edit.

---

## 0. Summary

The Phase 2 draft is a **conceptual architecture**: four layers (articulation → discourse network → communication network → social-system context), a rule that the layers must be interoperable but not collapsed, and a source list. This proposal does three things to it:

1. **Grounds it in what already exists.** Three of the four layers have working code, one does not, and the draft does not currently distinguish them. §2 and §3 supply the map.
2. **Fixes the bridge's central ambiguity.** DNA's `agreement` variable is support/oppose of a *coded concept*. It is not a Laclaudian antagonism, and it is not a frontier. The draft says the layers must not be collapsed; §4 states exactly where the collapse would happen and what to write instead.
3. **Adds the layer the draft under-specifies: who counts as a communicator.** The project now runs three bounded AI research roles under one typed contract, and the pipeline records `producer.type` (human/model/tool). That is an empirical, not speculative, answer to Esposito's problem — and it needs a typology before the Phase 2 paper can claim to represent artificial communicators (§5).

Items, with scope labels:

| # | Where | Change | Status of the underlying code |
|---|---|---|---|
| 1 | §2 draft | Layer status table: implemented / partial / conceptual | verified |
| 2 | §4 | `agreement` ≠ antagonism; state the boundary explicitly | verified |
| 3 | §4 | Replace "compatible with DNA" by a *proof*: open a produced `.dna` in DNA 3.1 and round-trip | test exists, opt-in |
| 4 | §4 | EP24 as the first end-to-end DNA validation case (it has real statement data) | verified |
| 5 | §5 | A typology of **communicative position** (speaker / quoted / relay / generated / annotation / code) | partial in code |
| 6 | §5 | The research agents themselves as communicators in the record | implemented |
| 7 | §6 | Metric → supported claim → forbidden claim table for network power | conceptual |
| 8 | §7 | Edge-level evidence reification in the RDF graph | partial |
| 9 | §8 | Validation plan specific to Phase 2 (not a copy of Phase 1's) | — |
| 10 | §9 | Roadmap of five bounded deliverables with acceptance tests | — |

---

## 1. What the current Phase 2 draft gets right

Worth saying before proposing changes, because most of the architecture should survive:

- **The layer separation is the paper's real contribution.** "A semantic relation, an actor–concept stance relation, and a social interaction tie are not the same kind of edge" is the sentence that makes the whole framework defensible. Nothing in this proposal weakens it.
- **Castells as a frame rather than a metric set** is stated correctly in the draft and is the right call; §6 only operationalises it.
- **The refusal to require empirical results** ("Phase 2 does not require research results … illustrative examples must not be presented as findings") is consistent with Phase 1's posture and should stay.
- **The source list is well chosen.** Esposito for artificial communication, White for relational identity, Luhmann selectively, Haraway for the cyborg orientation: each is doing a specific job rather than decorating.

## 2. Current status of the two pipelines (verified 2026-11-30)

### 2.1 AI26 — active

```
ai26__records              22 848
ai26__analysis_results      5 842
ai26__author_day              195   (schema 1.2.0: post spans, message edges)
kg_nodes                   27 139
kg_edges                   33 429
```

Stage registry (`stages/registry.json`, #341 — the machine-readable source of truth, pinned by a test):

```
[0] handoff      collection_handoff        [5] postprocess  phase_1
[1] preprocess   phase_1                   [5] evidence     phase_1_integrity
[2] frame        phase_1_optional_media    [6] laclau       phase_1
[3] video        phase_1_optional_media    [9] graph        phase_1_export
[4] summary      phase_1                   (video is outside the canonical list)
```

Phase-1 analytical objects now available for the Phase 2 layers: `collective_subjects`, `frontier`, `affects`, `antagonisms` with `target_ref`, `equivalence_chains`, `difference_chains`, `formula_of_populism` (`{populist, non_populist_reason, …}`), `imaginaries`, `signifiers`, `uncertainty`, `abstentions`, every object carrying evidence IDs and a review status.

The **author-day** unit (#594) adds what Phase 2's network layer needs and Phase 1 does not describe: per-post spans inside a composed daily document, message-level reply/quote/repost/mention edges, content hashing and compare-and-set revisions.

### 2.2 EP24 — completed, official, separate

EP24 is a finished university project with its own runs, prompts and outputs. It must not be pooled with AI26, but it is the **only corpus in the project that already contains DNA statements**:

```
laclaugpt_ep24_monday500_20261031_poland_dna_statements      1 924 statements
laclaugpt_ep2024_reprocess_finland_dna_statements            1 594
laclaugpt_ep24_monday500_20261031_finland_dna_statements     1 155
laclaugpt_ep24_monday500_20261031_portugal_dna_statements      295
laclaugpt_ep2024_reprocess_france_dna_statements                99
… 12 DNA statement collections in total (9 reprocessing runs + 3 monday500 runs),
  out of 32 EP24 collections
fields: actor_id, actor_name_raw, actor_type, concept_id, concept_label_raw,
        agreement, confidence, context_sha256, concept_provenance
```

That changes the validation plan: the DNA layer does not need a synthetic first test — it can be validated on an EP24 run that already exists, exactly as the draft's "AI26 as application domain, not results section" requires.

### 2.3 What is *not* implemented

- **No AI26 DNA statements collection exists yet.** The preparation module (`ai26_dna_graph_input.py`) and the graph publication path exist; the corpus-level export has not been run.
- **No social-system layer.** Correctly so: Layer D is interpretive, and the draft treats it that way.

## 3. The four layers against the code

| draft layer | what exists | status | what the draft should say |
|---|---|---|---|
| **A. Articulation / semantic graph** | Laclau stage → `collective_subjects`, `signifiers`, `equivalences`, `differences`, `antagonisms`, `affects`, `imaginaries`; graph stage; per-object evidence | **implemented** | keep; add that objects are proposals with review status, not findings |
| **B. Discourse network** | `interoperability/dna/native.py` writes/reads real DNA 3.0–3.1 SQLite; `csv_io`, `dats_native`; `discourse_network/models.py` with `Stance`, `AgreementStatus`, `ConceptType`, `ValidationStatus`; NetworkX projections | **implemented, proof pending** | state the *proof* condition (§4.3), not the claim |
| **C. Social / communication network** | `discourse_network/network.py`: binary actor–concept matrix, actor and concept projections, fixed windows, community detection, fragmentation and coverage summaries; message-level edges from author-day | **partial** | "conventional SNA, NetworkX-compatible" is accurate; temporal and inferential models belong to Phase 3 |
| **D. Social-system / context** | nothing, by design | **conceptual** | keep it interpretive; do not invent a metric for it |

## 4. The DNA bridge: where the layers would collapse if the paper is not careful

### 4.1 The distinction the draft needs to state

DNA codes a statement as **actor → concept, with an agreement value** (support or reject) — in the software, `agreement` is genuinely binary, and the project's writer keeps a missing or ambiguous value missing rather than coercing it to support. DNA then builds actor congruence networks from *co-support* or *co-rejection* of the same concept.

A Laclaudian antagonism is not that. It is a relation in which an identity is constituted against what is represented as preventing its fulfilment. Two actors rejecting the same concept is **agreement between them about a concept**; it is not an antagonistic frontier, and it does not establish an equivalential chain.

Proposed paragraphs for the draft's §4.2:

> DNA's statement model records an actor, a concept and an agreement value. The agreement value is a coding decision about one actor's relation to one concept; it is not a discourse-theoretical relation. Two actors who reject the same concept are in agreement about that concept, which is exactly what an actor-congruence network should measure and exactly what an antagonism is not. The Laclaudian layer therefore contributes three things DNA does not represent: equivalential chains among demands, a frontier constituted against an obstacle, and the affective investment through which a signifier acquires force. These are carried as separate, typed relations with their own evidence, and they are never inferred from agreement patterns.

### 4.2 What the implementation already does

`interoperability/dna/native.py` (verified):

- writes and reads **DNA 3.0/3.1** `.dna` SQLite files with DNA's own tables (`DOCUMENTS`, `STATEMENTS`, `VARIABLES`, `ENTITIES`, `DATABOOLEAN`, `DATASHORTTEXT`, …);
- declares a single coded statement type, `"LaclauGPT Statement"`, and refuses to import annotation-type rows as statements;
- writes `stance` (short text) **and** `agreement` (boolean: support = 1, reject = 0), leaving `agreement` absent when the stance is unknown, neutral or mixed — no coercion;
- writes new files only, and keeps LaclauGPT semantics separate from DNA qualifiers;
- imports a genuine DNA project when `LACLAUGPT_DNA_SAMPLE` points at `leifeld-lab/dna`'s `sample.dna`.

### 4.3 The claim to make, and the proof it needs

"Practically and conceptually compatible with the current `leifeld-lab/dna` software, rDNA, and Leifeld's methodological literature" is the issue's hard constraint. Three separate things have to be true, and only two are:

| requirement | status |
|---|---|
| the writer emits DNA's actual schema for supported versions | **verified** by the module and its synthetic tests |
| the output opens in DNA 3.1.x and the statements are editable/exportable there | **not verified in CI** — the genuine-project test is skipped unless a sample is supplied |
| rDNA can operate on the result (documents, statements, attributes) | **not verified** — no R run is recorded |

Proposed acceptance test (this is the deliverable, not a paper claim):

```
1. export a small AI26 or EP24 slice to out.dna
2. open out.dna in DNA 3.1.2 (java -jar dna-3.1.2.jar), confirm the statement type,
   actor/concept entities and the agreement column are visible and editable
3. run one rDNA operation (e.g. retrieve statements for a document) against it
4. record the DNA version, jar hash, and the rDNA version in docs/
```

Until step 4 exists, the paper should say "implemented against the published schema, pending verification against the application", which is honest and still strong.

### 4.4 EP24 as the first validation case

EP24's completed runs already contain DNA statements with `agreement`, `actor_type`, `concept_provenance` and `context_sha256`. Proposed use:

1. Take one EP24 country run. Poland's monday500 run is the largest (1,924 statements), but size is not the criterion here: Portugal's 295 is small enough to inspect statement by statement, which is what a reconstruction check needs.
2. Re-export it through the native writer, open it in DNA, and compare the reconstruction with the original statement counts and actor/concept inventories.
3. Report the comparison as a **methodological validation** in Phase 2 — not as an AI26 result, and not as evidence that AI26 works.

This gives Phase 2 an empirical anchor without touching Phase 1's locked design, and it keeps EP24 where it belongs: a completed, separate corpus used to test the *bridge*.

## 5. Artificial communicators: the layer the draft under-specifies

Esposito's argument is that algorithms can produce communications that are meaningful to other communicators without the algorithm being a subject who means something. The draft uses this well, but it stops at theory. The project now has practice to match it.

### 5.1 What the pipeline already records

- `Producer(type: human | model | tool, id, version)` on every portable statement.
- Model and prompt revisions per coded object, plus `confidence` and `uncertainty`.
- Three bounded research roles — **Cyborg Anthropologist** (collection), **Discourse Cartographer** (analysis), **Cyborg Theorist** (visualisation) — each returning results with operation, revisions, evidence references and review status; delegation capped at one level; a task may be deferred but never silently dropped.
- Review states that separate a proposed code from an accepted one.

### 5.2 Proposed typology of communicative position

Not every string in the corpus is a speaker's utterance, and the difference is empirically decidable. Proposed vocabulary, one field, six values:

| position | what it means | example in the pipeline |
|---|---|---|
| `speaker` | the actor whose claim this is | a minister's statement in a press release |
| `quoted` | an utterance attributed to another speaker | a journalist quoting the minister |
| `relay` | text carried without being claimed | a repost or a pure quote-post |
| `generated` | text produced by a model or agent | an LLM-generated summary or draft |
| `annotation` | researcher or agent coding, not source content | a codebook note, a memo |
| `aggregate` | a composed document | an author-day |

Proposed paragraph:

> A communicating agent is not always a speaker. The framework distinguishes the position from which a text enters the record — speaker, quoted, relay, generated, annotation, aggregate — and records the producer (human, model or tool, with its version) alongside it. A repost is evidence about the relaying actor, not a claim by them; an annotation is part of the research apparatus, not part of the corpus; a generated text is a proposal that must be reviewed before it can support any claim. This is what makes the model sociologically usable in Esposito's sense: it can represent communications produced without a subject while refusing to attribute meaning to the producer.

### 5.3 The research collective is itself an object

The Phase 2 paper can make a reflexive claim that Phase 1 only gestures at: the analysing apparatus is also a communicating assemblage. The three roles, their typed contract, and the review statuses are **part of the research record**, not an implementation detail. Proposed sentence for the draft's §8 (Critical AI Studies as reflexivity):

> The analysing apparatus is itself an assemblage of human and artificial communicators, and its communications are recorded as such: each coded object names the producer, the model and prompt revision, the evidence it rests on, and whether a human has accepted it.

## 6. Network power: what each metric may and may not claim

The issue is explicit: "ordinary metrics must not be relabeled as theoretical constructs". The draft says this; the paper needs the operational form. Proposed table for the draft's §5.5 (Castells as inherited background):

| measured | may support | must not be claimed |
|---|---|---|
| degree / weighted degree in an actor–concept network | how many coded statements an actor shares with others in this corpus | "influence" or "power" |
| betweenness in a communication network | position between otherwise separated parts of *this* network | "switching power" in Castells' sense |
| community structure | that the coded relations cluster | that a discourse coalition exists politically |
| fragmentation / polarisation summary | a descriptive property of the coded network at a time point | that a frontier has been constituted |
| temporal change in composition | that the set of coded actors or concepts changed | that a hegemonic shift occurred |

Proposed sentence:

> Network metrics describe the structure of a coded network. Castells' concepts — programming, switching, flows, inclusion and exclusion — name mechanisms that require evidence beyond the metric: who controls the protocol, who can connect two networks, whose communication is dropped. A betweenness score is not a measurement of switching power; at most it identifies a position whose role has to be established from the sources.

## 7. Provenance: one graph, and what is still missing

The RDF layer already uses PROV-O and validates that analytical objects retain `prov:wasGeneratedBy`, with review states (`PROVISIONAL`, `ACCEPTED`, `REJECTED`, `REVISED`, `CANONICAL`, `SUPERSEDED`). What Phase 2 needs beyond that:

1. **Edge-level evidence.** A typed edge (equivalence, antagonism, agreement) should be a reified statement carrying its evidence span and producer, not a bare triple. Without reification the graph can show *that* two actors are linked but not *why*.
2. **Supersession as provenance.** The pipeline already versions documents and results (compare-and-set, content hashes). The graph should carry `supersedes`/`supersededBy` so a published figure can be reproduced from a stated revision.
3. **No inference into evidence.** An RDF inference that derives a new relation must be marked as inferred and must not enter the evidence graph as if it were coded.

## 8. Validation plan specific to Phase 2

Phase 1's §4.2 already covers human coding, agreement, abstention and controls. Phase 2 adds four things that Phase 1 cannot test:

1. **Bridge validity (DNA).** The round-trip in §4.3–4.4. Measures: statement count preserved, actor and concept inventories preserved, agreement values preserved, no invented fields.
2. **Extraction validity (actor / concept / stance).** Precision and recall against a human-coded sample of documents, reported per arena and language, with abstention counted separately. A model that extracts few statements accurately is different from one that extracts many sloppily; both must be visible.
3. **Network robustness.** Recompute the actor-congruence network under (a) two extraction runs, (b) dropping the lowest-confidence decile, (c) two window widths. Report which structural findings survive. A coalition that disappears when the confidence threshold moves is not a finding.
4. **Cross-layer consistency.** For a sample of actor pairs, compare the discourse-network relation with the communication-network relation (reply/quote/mention). Where they diverge, that is the interesting case — and the paper must be able to say "divergence observed" without deciding which layer is right.

## 9. Roadmap: five bounded deliverables

Ordered, each with an acceptance test. None of them requires Phase 1 to change.

| # | deliverable | acceptance test |
|---|---|---|
| 1 | **DNA round-trip proof** | a produced `.dna` opens in DNA 3.1.2, statements visible/editable; one rDNA call succeeds; versions recorded in `docs/` |
| 2 | **EP24 DNA reconstruction** | Portugal's 295 statements re-exported and re-imported (small enough to check by hand); counts and inventories match; discrepancies listed |
| 3 | **AI26 DNA export at corpus scale** | statements for a bounded AI26 window exported, with evidence IDs and review status; no statement without `source_url` and span |
| 4 | **SNA baseline report** | actor-congruence network for the same window, with the robustness checks of §8.3 and the metric table of §6 applied |
| 5 | **Evidence-reified RDF slice** | a sample graph in which every typed edge carries its evidence and producer, validated by the existing RDF validator |

Deliverables 1–2 are prerequisites for any claim of DNA compatibility. 3–5 are what make Phase 2 a paper rather than a design.

## 10. What Phase 2 must not claim

- **No validated typology of AI formations.** No scholarly fourfold exists (verified in the Phase 1 proposal); Phase 2 may use a sensitising vocabulary, not a classification.
- **No network metric as theory.** See §6.
- **No machine consciousness or intentionality.** Esposito's point is compatible with treating generated text as *communication without a subject*; it is not evidence of a subject. The PCM/panpsychic layer may motivate reflexivity about distributed agency, and it must not enter source selection, coding, formation labels, or any empirical claim.
- **No pooling of EP24 and AI26.** EP24 validates the bridge; it does not validate AI26.
- **No Phase 1 rewrite.** Phase 1 stays as it is; Phase 2 cites it.

## 11. Verification log

| what | how | when |
|---|---|---|
| AI26 corpus and graph counts | MongoDB `count_documents` on `ai26__records`, `ai26__analysis_results`, `ai26__author_day`, `kg_nodes`, `kg_edges` | 2026-11-30 |
| stage list and statuses | `src/laclaugpt_data_analysis/stages/registry.json` (#341) | 2026-11-30 |
| Phase-1 object model | `canonical.py:280-295`, `postprocess.py:242`, `#452` | 2026-11-30 |
| author-day behaviour | `#594`, schema `1.2.0`, `resolve_post_span`, message edges | 2026-11-30 |
| DNA native writer/reader | `interoperability/dna/native.py`; schema prefixes 3.0/3.1; `stance` + boolean `agreement`; annotation types refused | 2026-11-30 |
| genuine DNA project test | `tests/test_dna_native_compatibility.py`, skipped unless `LACLAUGPT_DNA_SAMPLE` is set | 2026-11-30 |
| DATS surface | `interoperability/dats_native.py`, "verified against uhh-lt/dats v1.11.1 export schemas" | 2026-11-30 |
| EP24 DNA data | 12 `*_dna_statements` collections; Poland/monday500 1,924; Finland/reprocess 1,594; Finland/monday500 1,155; Portugal/monday500 295; France 99; Spain 42; Croatia 25; Hungary 25; Sweden 23; Germany 17; Poland/reprocess 15; Portugal/reprocess 12 | 2026-11-30 |
| DNA software facts | `leifeld-lab/dna` README: Java desktop app, statements of actors about concepts, network export, rDNA via rJava, visone/GraphML | 2026-11-30 |
| Leifeld (2020) | Crossref: *Policy Debates and Discourse Network Analysis: A Research Agenda*, Politics and Governance 8(2), 180–183, `10.17645/pag.v8i2.3249` | 2026-11-30 |
| Esposito (2022) | OpenAlex/Crossref: *Artificial Communication*, MIT Press, `10.7551/mitpress/14189.001.0001` | 2026-11-30 |
| White (2008) | Crossref: *Identity and Control*, 2nd ed., Princeton UP, `10.1515/9781400845903` (ebook edition) | 2026-11-30 |
| Nassehi (2024), Castells (2009) | taken from the draft's existing source list; not independently verified here | — |

## 12. Open questions for Tomi

1. **The DNA proof.** Do you want the round-trip documented as a repository artefact (`docs/DNA_ROUNDTRIP.md`) with a jar hash, or is a one-off verification in the issue enough for the paper to claim compatibility?
2. **Author-day in Phase 2.** Is the aggregate unit a Phase 2 methodological contribution, or does it belong to a methods note? It is implemented, but implemented is not the same as belonging.
3. **EP24 reconstruction.** Is re-exporting EP24 statements through the native writer acceptable, given the EP24 firewall is about *data pooling*, not about read-only methodological reuse?
4. **The communicative-position vocabulary** (§5.2) — six values, or should `aggregate` be an attribute of a document rather than a position?
5. **Layer D.** Keep it purely interpretive in the paper, or name the specific Luhmannian distinctions that do work (communication events, system/environment) and say plainly that they generate no metric?
