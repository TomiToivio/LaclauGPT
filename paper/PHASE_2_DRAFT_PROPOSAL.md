# Phase 2 — agent draft proposal for issue #52
**Status:** pending Tomi's review; a methodological proposal, not a manuscript or completed validation.
**Prepared:** ChatGPT, 30 November 2026 (with independent theory and pipeline audit contributions).
**Target:** [PHASE_2_PAPER_DRAFT.md](PHASE_2_PAPER_DRAFT.md), inspected blob `00d55e31be0701546143fe3d82832020e64ed8be`. Neither this file nor any other manuscript is authorized for editing. [Issue #52](https://github.com/TomiToivio/LaclauGPT/issues/52); implementation tracker [#69](https://github.com/TomiToivio/LaclauGPT/issues/69).
**Collaboration:** Extend this working proposal rather than replace another agent's reasoning. Attribute additions, date empirical audits, retain rejected alternatives and unresolved questions, and use separate proposal sections for disagreements. Tomi alone writes and approves manuscript text. No proposal merge is scholarly acceptance.

## 0. Executive recommendation

**Working title:** *LaclauGPT: From interpretive discourse analysis to evidence-linked discourse and communication networks — a computational social-science methodology.*

The existing Phase 2 outline already makes the right decision: three interoperable layers, none reducible to the others. Keep the paper method-first, not a new grand theory or a results article. The distinguishing contribution is an **auditable translation from political meaning to attributed statements to network observations**, using text and multimodal evidence, conventional tools and human interpretation. EP24 is the retrospective multimodal stress test; AI26 is the prospective real-time, predominantly textual, digital-ethnographic stress test. Neither is a completed validation dataset simply because software ran.

Suggested thesis (agent wording):

> Political discourse is constituted relationally, through articulations whose meanings remain contested and contingent. Digital research can examine these articulations, actors' publicly attributed positions and observable communication relations through complementary representations. LaclauGPT connects the representations through shared source evidence, identifiers, explicit transformations and review, not by reducing political meaning to graph topology. The research apparatus is itself a human–machine assemblage and must be subject to reflexive scrutiny.

Phase 2 belongs to the **paper programme**, not a new version of the software. The continuous Collection → Analysis → Visualization workflow on main is unchanged; optional advanced exports must not block Phase 1 or invalidate prior records. Phase 3 can use any subset of the methods that actually passes validation. The older issue language proposing version-specific phase flags is historical; use project-level capabilities and the canonical contract.

## 1. Proposed outline and editorial decisions

| Existing section | Recommendation | Reason / boundary |
| --- | --- | --- |
| Introduction, §1 | Frame means–positions–ties as distinct empirical questions; introduce EP24 and AI26 as complementary methodological test beds | No cross-case political generalization; Phase 1 is cited, not rewritten |
| §2–3 DA | Preserve Laclau/Mouffe, Palonen and AC/DT; describe evidence-linked relational interpretation | The current draft's core remains |
| §4 DNA | Make compatibility with actual DNA/rDNA a testable requirement, not just an analogy | Establish reviewed statement data and matched projection semantics |
| §5 SNA | Keep White as main relational sociological interpretive anchor; ordinary graph analysis first | Do not operationalize White/Luhmann/Castells as metric synonyms |
| §6/9/12 | One source-preserving research graph with explicit projections, approval and revision | RDF is an optional representation, not a replacement for canonical storage |
| §7/8 | Put Lindgren's interpretive social data science at the centre of methodological reflexivity; retain classical baselines and multimodal close reading | Not an LLM-only method |
| §10/11 | Add a staged, reproducible pilot and network-level validation | A working pipeline is not construct validity |
| §13–15 | Two methodological test beds, limitations and readiness gate | No results or freeze claim |

The paper need not introduce panpsychism, simulation, quantum social science, an agent architecture paper, an exhaustive systems theory or a unified posthumanist ontology to justify those three analytical layers. These belong to optional future developments, or PCM.

## 2. Theory: disciplined division of labour

### 2.1 Three layers, one interpretive research process

| Layer | Primary intellectual anchor | Question | Unit and evidence | Not equivalent to |
| --- | --- | --- | --- | --- |
| DA | Ernesto Laclau / Chantal Mouffe; Emilia Palonen and AC/DT | How are demands, signifiers, subjects, equivalences and frontiers articulated? | Attributed passage, multimodal cue, situated interpretation; corpus comparison for role/hegemony | Word frequency, embeddings, fixed ideology label |
| DNA | Philip Leifeld | Who endorses or contests which coded claim/concept, at what time? | Actor–statement–concept–qualifier–timestamp with evidence span | Antagonism or equivalence in the Laclaudian sense |
| SNA | Conventional SNA; Harrison C. White for relational interpretation | How are observable communication actors related, and how do relations change? | Typed, directed source-native events or documented affiliation relations | Evidence of influence, actual exposure, consensus or political subjectivity |

A subject position is not a person/account identifier. A nodal point is a contextual discursive function, not simply the highest-degree signifier. A DNA concept should be a codable proposition or policy concept, not automatically a string extracted by the DA model. Shared stance does not show a coordinated coalition; a reply can signal opposition or amusement; co-occurrence does not show a social relation. Use graph positions as prompts for further reading, not conclusions about hegemony. Palonen's formula and fringe/mainstream/competing dynamics belong to the DA interpretation; dynamic positions require comparison across a field.

### 2.2 White, Luhmann, Castells: relational rather than individualist SNA

White's *Identity and Control* (2008) makes identities, stories and networks mutually informative, rather than treating an actor as a fully formed node with permanent ideology. Record account, actor, affiliation and subject position separately; allow time-dependent affiliations, uncertainty and domain switching, rather than forcing all accounts into a single resolved entity. Netdoms are networks intertwined with domains of meaning; a detected cluster is not a netdom. Structural equivalence is a calculable relational similarity, not identical political identity. Use White as the main new SNA theoretical reading, and standard SNA as the actual first operational toolkit.

Luhmann's communication-centered systems sociology supplies a non-anthropocentric starting point. Communication is not identical to message content or an individual sending it: recursive social operations involve selection and interpretation. A source event is a **trace** of communication, not direct observation of a whole social system or its autopoiesis. Systems and environments, observation and second-order observation, and functional differentiation are interpretive concepts. The three AI26 research arenas are sampling contexts, not one-to-one Luhmannian functional systems. In a posthumanist reading, Luhmann decentres the human subject; this does not imply that he held a panpsychist metaphysics.

Castells remains the macro-context of networked communication power, flows, programming/switching and exclusion. Show both what the observed topology permits researchers to ask and what data are missing about who programs, owns, moderates or controls infrastructures. Betweenness is not communication power, retweet counts are not influence, and recommendation edges require observation rather than speculation. Esposito and Nassehi update that vocabulary for algorithmic and digital communication, rather than forcing a replacement.

### 2.3 Esposito, Nassehi and Lindgren: observation of digital society

Esposito's *Artificial Communication* (2022) makes algorithmic participation a sociological object independently of claims about human-like cognition. Distinguish AI as political signifier, AI as communicative participant/mediator, and AI as analytical instrument. A model output received by humans is different from a research model generating an annotation. Types should be evidenced (human/organization, account, documented automation, AI-assisted workflow, uncertain); unknown is legitimate. Record producer, publisher, quoted speaker, source and recipient separately. Do not infer AI authorship or private algorithmic recommendations from style.

Nassehi's *Patterns* (2024 English edition) makes digital traces an observation of already structured social patterns; their representation is selective and feeds back into decisions. A dashboard is a second-order observation, not society itself. Lindgren's *Data Theory* (2020) is the methodological spine: iterative movement between situated interpretation and computational pattern recognition, with computational categories treated as situated and revisable. This is a practical rationale for close reading after network analysis, human corrections feeding revised codebooks, and a separation between raw evidence, proposed interpretations and validated findings.

### 2.4 PCM as philosophical and reflexive horizon — not an empirical prerequisite

Recent discussions suggest a possible broad synthesis: **posthumanism + Laclau/Mouffe + Hardt/Negri**, with Deleuze/Guattari, Luhmann/Esposito and cybersemiotics as bridges. Haraway's cyborg offers a concrete methodological model: HUMAN + LLM + LANGUAGE + INTERNET, extended through data infrastructure, source archives and instruments. Hayles distinguishes cognition from consciousness; distributed cognition does not establish panpsychism. Bennett and Shaviro can motivate a re-examination of agency, Wendt's *Quantum Mind and Social Science* directly connects panpsychist/quantum debates to social science, and Faggin, Hoffman and Kastrup motivate Tomi's broader consciousness-first research programme. Do not attribute panpsychism to every posthumanist, nor infer consciousness from agency, cognition, language output or graph participation. Metaphysical claims remain explicitly outside empirical premises of this paper; they are legitimate topics for PCM.

Deleuzian process and heterogeneous assemblages clarify distributed agency without replacing Laclaudian articulation. Hardt/Negri's multitude brings plural political agency and radical democracy into dialogue with Laclau's contingent construction of the people; there is a real theoretical tension over representation and hegemonic unity. A graph cluster is neither a multitude nor a people. Brier's cybersemiotics (Peirce/Luhmann) is an optional bridge between sign, interpretation and recursive communication, not a mandatory fourth method. If Tomi wants a philosophical companion essay, develop these tensions in [PCM](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude) separately. Keep Phase 2 empirically open to rival political conclusions, including competing accelerationist, safety, critical and left-wing positions.

**Proposed bounded insertion (§5 or §8):**

> The analytical apparatus is a cyborg research assemblage: human researchers, linguistic models, software, digital traces and institutions jointly enable interpretation. This description concerns the distribution of research work, not the attribution of consciousness or equal epistemic authority to every component. Accountability for scientific judgments remains with the researcher; model-generated annotations and research notes are kept distinguishable from participant communication.

## 3. Method: a common source record, three explicit transformations

```text
Frozen source evidence (original language, media refs, spans, channel, time)
  ├─ Phase 1 DA: evidence-linked interpretations and competing readings
  │     └─ eligible attributed normative statements → reviewed DNA observations
  │           └─ actor×concept×stance matrices → registered DNA projections
  ├─ collection-native events → resolved actor/account IDs → typed SNA projections
  └─ canonical links + review + revision history → optional RDF / interoperability
                             ↓
                 evidence drill-down → human interpretation and adjudication
```

This is a dependency diagram, not a new linear pipeline or phase numbered software system. Shared source identity and evidence anchor all outputs, independent of storage backend. Read the current [canonical contract](../docs/CANONICAL_DATA_CONTRACT.md), [four-layer research record](../docs/FOUR_LAYER_RESEARCH_RECORD.md), [cross-tool compatibility contract](../docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md), [RDF profile](../docs/RDF_APPLICATION_PROFILE.md) and [validation protocol](../docs/VALIDATION_PROTOCOL.md). Preserve raw capture, intermediate data, current canonical analysis and derived human-readable view. MongoDB/CSV/Allas are representations; Redis is a coordination/cache plane, not the durable evidentiary store. Do not invent a parallel ontology.

### 3.1 DA to DNA translation: eligibility and abstention

Unit: a bounded statement spoken/written or explicitly endorsed by an attributable actor about a coded claim/concept. A single source may contain zero, one or many. Preserve the exact source, passage/span (original and translated where applicable), actor/account and attribution role, codebook concept ID/version, qualifier/stance, source publication time and timezone, coder/model/version, provisional/accepted/revised/rejected state, and stable statement/revision IDs. A neutral mention, ambiguity, quotation, reported speech, irony or unreadable media is not agreement. Distinguish no statement, explicit opposing stance, ambiguous statement and inaccessible source. Do not turn absence into disagreement. Maintain a reversible link to DA, but do not require every statement to express a Laclaudian relation or every DA relation to become a DNA statement.

Synthetic example (not empirical data): a post says “A proposes mandatory audits, but we oppose them.” Two attributed statements can be coded if the narrative supports them: A supports audits (reported claim flagged; prefer underlying primary evidence), author opposes audits (own statement). DA could interpret the articulation with sovereignty/market freedom only if the passage or wider context supports it. A reply from B is a directed communication edge, irrespective of its position. If identity or quote attribution is uncertain, retain that uncertainty rather than resolve it by guess.

### 3.2 DNA: exact interoperability as an acceptance test

Use the actual [Discourse Network Analyzer](https://github.com/leifeld-lab/dna) and rDNA, not an imitation. The upstream README describes document annotation and export of actor/concept matrices; it documents data exchange returning in DNA 3.1 and an rDNA 3.1.2 package. Pin a tested release and R/Java environment, rather than assume the README's example is current or supported locally. Round-trip small synthetic and authorized human-coded datasets both ways: document text, stable document IDs, statement anchors/offset convention, actors, concepts, qualifiers, dates, coder/review distinction, metadata. Preserve unsupported fields in a versioned sidecar with explicit loss report. Compare the same settings in upstream DNA/rDNA to LaclauGPT: statement-type definition, actor and concept granularity, duplicate/aggregation policy, time windows, agreement vs conflict, weighting/normalization and node inclusion. Verify matrix equality within numerical tolerance where equivalent; no silent omission of conflicting stances. Inspect upstream manual, current code and sample tests before declaring compatibility. Native interchange and projections are separate gates: a statement CSV alone is not round-trip compatibility.

Keep bipartite matrices as first-class outputs. Separate actor congruence (shared positions on the same concept) from conflict (opposing positions) and concept projections. Record projection parameters, which observations generate each edge, and temporal aggregation. A signed or combined graph is an explicitly declared transformed object, not the only network. Normalize/weight carefully so prolific actors and high-volume concepts do not dominate simply by repetition. Do not mix languages or concept IDs unless equivalence is reviewed.

### 3.3 SNA: conservative implementation and interpretation

Start with directed per-layer event graphs, degree/strength, reciprocity, components, isolates, and inspectable community detection where useful. Brokerage/centrality and diffusion only if the observed edges and sampling support them. Preserve direction and event type; treat mention, repost, reply, quote, hyperlink, documented affiliation or funding as different relations. For temporal comparisons use comparable windows and account populations; record source access, missing ties, API caps and collection delays. Distinguish actual interaction from projected co-membership or attributed association. Do not reconstruct a follower network from mentions, or treat visual co-presence in EP24 as proof of communication. A cross-platform graph requires validated identities and comparable coverage; use parallel platform-specific graphs otherwise.

Cross-layer analysis is optional and should compare, not conflate: e.g., overlap of discourse congruence clusters and interaction communities under matched actor IDs, time windows and a documented null/sensitivity analysis. A high overlap invites close reading; low overlap is scientifically informative. Do not infer causation from graph or temporal association.

### 3.4 RDF, DATS and reproducibility

The RDF graph maps canonical records, evidence spans, DA relation observations, DNA statements, typed SNA events and human reviews with named graphs or equivalent assertion provenance. Follow existing profile: PROV-O for entities/activities/agents, Web Annotation for span targets, SKOS for codebooks, DCTERMS metadata, minimal Laclau-specific vocabulary and SHACL for structural constraints. RDF does not validate scholarly inference. A review revision supersedes but never erases a prior observation; distinct assertion and derived edge identities prevent a graph triple being mistaken for an observed fact. Match source and revision IDs through exports; store adapter settings and input/output checksums. Provisional vs accepted and graph scope (study, arena, platform, time) must survive import/export. Access restrictions are inherited; public graph export excludes private notes, source lists, credentials, raw records and restricted artifacts. No public EP24-derived data in AI26 demo.

DATS is a qualitative/multimodal workbench: documents, code taxonomies, annotations, assistant suggestions, concept-over-time, memos and whiteboards. Map to canonical document/evidence, codes, notes and explicit review; whiteboard edges are researcher representations, not necessarily observed ties. Test supported export/import capabilities and report losses, not assume a generic graph export equals DNA. Python/pandas/NetworkX, igraph, R/rDNA/quanteda and classical NER, dictionary and supervised text baselines remain complementary; embeddings may propose candidates but never alone infer articulation or positions.

## 4. Implementation audit: two complementary test beds (30 November 2026)

**Evidence levels:** specification ≠ merged code ≠ tested fixture ≠ documented operational run ≠ independently reproduced run ≠ validated research result. The following audit uses public repository docs and dated issue/commit evidence, not live CSC/MongoDB/Laskin access. Never substitute an earlier snapshot for current production throughput. No private data were copied.

### 4.1 EP24: retrospective multimodal workflow

The [active multimodal README](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/blob/main/README.md) documents steps 1–9: preprocessing (ASR, translation, OCR and 1-second stills), frame semiotics, native video, fusion/summary, postprocessing, Laclaudian DA, DNA, SNA and CPU RDF. Legacy outputs remain historical; the reprocessing pipeline is not evidence that all country corpora have completed. The 15 November [parsed LFS audit #405](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/405#issuecomment-6919918302) reported a frozen pilot of 500 unique videos per country for FI/PL/PT with 500 outputs through step 6 per country. At that snapshot:

| Country | DNA (step 7) | SNA (step 8) | RDF (step 9) |
| --- | --- | --- | --- |
| Finland | 1,218 statements across 447 videos | 472 OK, 930 evidenced edges, 1 parse error | none |
| Poland | 6 schema-valid outputs, zero statement-bearing; 4 errors, 490 unattempted | none | none |
| Portugal | 48 schema-valid, 3 statement-bearing; 13 errors, 439 unattempted | none | none |

These are **historical** counts solely illustrating the importance of distinguishing job completion from statement yield, not updated corpus counts. Later reports and Tomi's direction to resume all videos and countries are not confirmation of completion. [#379](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/379#issuecomment-6800404927) documented a pilot namespace mixed with the full corpus on 10 November; freeze the immutable cohort roster and verify study/dataset IDs before analysis. Do not assume contamination persists or that newer processing fixes it.

[#380](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/380#issuecomment-6800405544) established steps 8–9 are active and SNA is based on descriptive metrics with relation-specific graph construction and corroborated joins. Recent engineering repairs include [Step 7 bounded context](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/commit/87c4fbe3cc2221a25cc7dd395582402cfec0f91e), [Step 8 retries #432](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/pull/432), [Step 1 sparse annotation #433](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/pull/433) and [Step 3 interpreter repair](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/commit/5e75f277c6ab679554a848e1c78a225fa353dc1e). These are reliability engineering evidence, not proof of end-to-end current success. Capture errors, missing artifacts, retries and truncation/compaction effects in a versioned coverage manifest. Never infer a statement from a model summary alone if original evidence is unavailable.

EP24 offers a distinctive methodological question: do frame/OCR, transcript and native-video observations contribute complementary information to attributed statements and communication relations? Evaluate modality disagreement, original vs translated language, timing and attribution. A visual symbol, background object or co-appearance is not a speaker stance or an interaction. Time-coded evidence must resolve to original interval, frame and transcript segment. Compare text-only and multimodal extraction on paired source items, not EP24 with AI26 directly. Country, platform, language and electoral context differ; 500 earlier selected videos are not a probability sample of European politics. Legacy researcher dictionaries and merge lists are hypotheses requiring review, not immutable ground truth. Separate EP24 from AI26 in data access, graph scope and public presentations.

### 4.2 AI26: prospective, text-first real-time workflow

The [AI26 reference](../docs/AI26_REFERENCE_CASE.md) and locked Phase 1 paper establish three arenas; source and language coverage need registered denominators, not store-wide counts. Collection has been predominantly textual; dormant media capabilities are documented in [Analysis #586](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/586#issuecomment-7269360792), including synthetic sampling/skip tests, not active native-video/audio processing. Archiving attachments in Allas for later analysis is distinct from processing them. Laskin is the operational baseline; [#591](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/591#issuecomment-7269826831) describes a merged Roihu launch adapter with shared claims, offline tests but not verified live two-worker parity. Distribution is a compute topology, not a different scientific method.

Early 26 November [#578](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/578#issuecomment-7195742412) and [#579](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/579#issuecomment-7195742911) recorded DA edges but no live dashboard DNA/SNA producer graph. Later the same day, the [AI26 network publication document](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/docs/AI26_NETWORK_PUBLICATION.md) (blob 0a2b75d58943b39819c41936a1c8427fbe1e1dbc) reported a stored-result projection: 5,541 results, 11,071 coded statements, 802 duplicate IDs deduped, 27,029 nodes, 33,340 edges (33,213 DNA and 127 SNA mentions), 272 unresolved replies. This is dated operational evidence reported by the repository, not independently reproduced, not a current live dashboard claim, and not validated science. Many DNA edges are not evidence of richer real-world social relations; scarcity of SNA edges and dashboard bounded-reader bias must be disclosed. Explicitly use evidenced statements and observed mentions/resolved replies, never co-occurrence edges as SNA. Keep unresolved references rather than invent actors.

[#594](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/594#issuecomment-7284600323) merged AUTHOR/DAY grouping, stable post spans, typed relations and revision safeguards. A [read-only pilot](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/594#issuecomment-7284456674) found 593 posts composed into 195 author-days (67.1% fewer jobs); scientific comparison to per-post analysis was not completed. Group by stable platform account and explicit calendar timezone, not display name. Preserve each post ID, URL, timestamp and span; quote/repost vs own speech; late arrivals supersede aggregate revisions and invalidate dependent graphs. Treat author-day as an interpretive context, not the equivalent of a single statement or a day's unanimous actor stance. Test how aggregation changes stance yield, evidence matching, conflicting positions, rare actors, computational cost and network projections. Register day/window rules before evaluation; no future content in past-window inference.

[#597](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/597#issuecomment-7283938841) records relevance gate code with activation still guarded at that report; deployment and human-label evaluation are separate. Sample rejected and abstained content to estimate false exclusions and language/arena differences. Filtering on relevance can bias network topology by removing messages and actors. Do not equate a gate decision with a political classification.

### 4.3 Cyborg Research Collective: digital ethnography plus computational methods

The recent design names three Hermes roles: [Cyborg Anthropologist (Collection #519)](https://github.com/TomiToivio/LaclauGPT-Data-Collection/issues/519), [Discourse Cartographer (Analysis #602)](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/602), [Cyborg Theorist (Visualization #384)](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/issues/384). Their responsibilities are social-scientific: gather and document evidence, propose theoretically informed interpretations, synthesize with explicit uncertainty. Human researcher field reports with links/text/media ([Visualization #385](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/issues/385)) are research notes, distinct from participant utterances. The collector may use browser-based or manual acquisition when appropriate, but sampling and provenance are explicit. Keep collection-time, publication-time and analysis-time distinct.

[#602 dispatcher evidence](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/602#issuecomment-7283772695) describes optional durable leased tasks with reference-only notifications and offline fallback/defer/unavailable behavior; concurrent capacity-slot atomicity was still unresolved in that report. [Review persistence](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/602#issuecomment-7283792541) includes a rubric and seeded manifest, not two independent completed human reviews. Record agent role, task/run IDs, input evidence and revision, tool/model/version, handoff and review decisions; failure or unavailability must be visible, never silently change the study method. Repeated agreement among agents sharing a model is not independent intercoder validity. The paper can describe this apparatus as a cyborg research collective without presenting agents as conscious co-authors or participant actors. Human judgments remain identifiable; human contributions do not automatically become public data.

### 4.4 Interoperability maturity

[#69 closure audit](https://github.com/TomiToivio/LaclauGPT/issues/69#issuecomment-5916180400) reported repository-level implementation acceptance at then-current heads. [Analysis #307](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/307#issuecomment-5907516062) documents native DNA files, NetworkX/GraphML/GEXF, unified RDF/SHACL and DATS CSV/ZIP exchange (762 passed, 6 skipped at that audit). [#312](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/312#issuecomment-5907353864) exposes why self-roundtripping is insufficient: real upstream DNA uses person/organization/concept/agreement, where Boolean 1/0 signify support/reject and absence is uncoded. Earlier LaclauGPT-only interchange missed this; a fix is documented. Repeat independent GUI/rDNA and projection parity with new fixtures, documented versions and explicit absent/unmapped states. [#60](https://github.com/TomiToivio/LaclauGPT/issues/60#issuecomment-5741566204) and [#35](https://github.com/TomiToivio/LaclauGPT/issues/35#issuecomment-5711982442) document RDF/DATS profiles. Do not assert round-trip correctness for new releases without testing them.

Researcher dashboard and RDF export require source drill-down and review states. Public AI26 demo readiness is distinct; [Visualization #376](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/issues/376#issuecomment-7285733697) reports deployment HOLD, only Jeeves responsible, privacy/disclosure/live access checks pending as of report. This proposal authorizes no deployment or data exposure. Use appropriate private workbench for pilot.

## 5. Proposed validation protocol (not completed)

Use the Phase 1 [validation protocol](../docs/VALIDATION_PROTOCOL.md) as baseline, especially the sparse-cell rule and independent human adjudication; extend it for layer-specific and graph-level error propagation. Preregister a minimal bounded pilot before examining results. Select inspectable items from frozen cohorts, including failures, no-stance, quotations, ambiguity, minority actors and rare languages where coder capacity exists. Use a development/calibration split separate from a held-out, actor/time/duplicate-aware evaluation split. A small diagnostic pilot (e.g. 30 development and 60 held-out units per case if feasible) identifies failure modes, **not** a power calculation or new registered sample size; Tomi approves size, languages and context. Do not pool sparse strata merely to reach a threshold; retain the Phase 1 reporting rules for AI26. Evaluate paired EP24 modalities and AI26 per-post vs author-day on the same evidence.

| Test | What to measure | Gate before stronger claims |
| --- | --- | --- |
| A. Coverage and traceability | Eligible, attempted, technical success, substantive output, abstain, missing evidence, reviewed denominators by study/platform/language/date; stable IDs and exact evidence resolution | 100% resolvable source links on accepted pilot observations, no unmarked losses, meaningful coverage stratification |
| B. Actor attribution/resolution | Mention spans, speaker vs quoted actor, identity precision/recall, merge/split errors, unresolved cases; separate account/person/organization | Two independent trained coders; report per-task error and adjudication, retain abstention |
| C. DA validity | Evidence support, claim status, interpretation disagreements, formula elements; corpus-level role/hegemony assessed qualitatively | Preserve Phase 1 framework and distinguish document proposals from corpus-level readings |
| D. DNA | Statement detection, concept and stance precision/recall/F1 by label including opposed/uncertain; calibration, coder agreement with chance-corrected statistic where appropriate | Native DNA/rDNA round-trip, exact semantics of time/Boolean/duplicates, no coercion of missing, human benchmark |
| E. SNA | Event type/direction/endpoint correctness, duplicate and unresolved edge rates; node completeness and sampling limits | Source-native or documented relation only; provenance links; compare graph with manually reconstructed subset |
| F. Graph sensitivity | Edge overlap/Jaccard, signed-weight differences, degree/centrality rank correlation, cluster agreement (ARI where same actor set), uncertainty and temporal robustness | Compare under matched actor sets, models, time windows and normalization; report failures rather than tune to favorable metrics |
| G. Comparative method | Manual vs simple classical baseline vs LLM vs hybrid; EP24 text-only vs multimodal, AI26 post vs author-day, costs/latency and annotation burden | Demonstrate added insight/efficiency without obscuring errors; predeclare windows and thresholds |
| H. Infrastructure/reproduction | Fixed manifest, model/prompt/codebook/code commit, checksums, adapter versions, same-run replay, retry/revision/worker equivalence and loss report | No silent data loss, duplicate publication or private leakage; successful replay on synthetic and authorized source fixtures |

Do not declare a universal F1 target before defining the application and cost of false positives/negatives. A low-precision actor resolution can produce dramatically misleading centrality; inspect the error cases. Report statement-level and aggregated graph validity independently. Angst et al. (2025) find that time-window aggregation can improve internal validity under their specific setup; test this hypothesis rather than use smoothing to hide actual stance changes. Walker & Angst (2025) show stance results depend on model, prompt and claim; domain-specific validation is required. Barić et al. (2024) motivates separate actor normalization tests. Follow Lindgren's iterative interpretive method: return graph outliers and surprising co-structures to close reading, log rival interpretations, and revise only with auditable evidence; hold the final benchmark apart from such tuning.

### 5.1 Readiness decision

- **Continue full method** if statement and graph validity, faithful interchange and added interpretive value are demonstrated.
- **Narrow** to DA + DNA or DA + bounded source-native SNA if another layer is sparse, unstable or redundant.
- **Skip** Phase 2 extensions in Phase 3 where evidence is inadequate. Preserve Phase 1 as viable independently; never let a failed advanced adapter block existing research.
- Before any empirical publication, record the approved cohort, model/version, sampling exclusions, reviewed cases and accountable researcher decision. No current paper freeze or empirical findings are asserted.

## 6. References and reading priorities

Metadata and conceptual claims checked against publisher/author/software records or prior documented repository source reading on 30 November 2026. A link is not evidence of having read an entire book; where based on an existing repository summary or publisher record, treat as a reading recommendation. See [network/cybernetics source notes](../sources/AI_ERA_NETWORK_CYBERNETICS_APPENDIX.md), [reading suggestions](../sources/READING_SUGGESTIONS.md) and [Phase 1](PHASE_1_PAPER.md) for inherited literature.

**Core (read first):**
- Laclau, E. (2005). *On Populist Reason*. Verso. [Publisher](https://www.versobooks.com/en-gb/products/1941-on-populist-reason). Alongside Laclau & Mouffe and Palonen already in Phase 1; preserve articulation and contingency, not a universal coding ontology.
- Leifeld, P. (2017). Discourse Network Analysis: Policy Debates as Dynamic Networks. In *The Oxford Handbook of Political Networks*. https://doi.org/10.1093/oxfordhb/9780190228217.013.25.
- Leifeld, P. (2020). Policy Debates and Discourse Network Analysis: A Research Agenda. *Politics and Governance*, 8(2), 180–183. https://doi.org/10.17645/pag.v8i2.3249. DNA links qualitative coding with networks; distinct from organizational coordination.
- Leifeld, P., & Mastroianni, L. (2025). Discourse network analysis and its use in education. https://doi.org/10.4337/9781035312191.00019. Practical design workflow.
- White, H. C. (2008). *Identity and Control: How Social Formations Emerge* (2nd ed.). Princeton University Press. [Publisher](https://press.princeton.edu/books/paperback/9780691137155/identity-and-control). Relational identities, ties/stories and netdom switching.
- Lindgren, S. (2020). *Data Theory: Interpretive Sociology and Computational Methods*. Polity. [Publisher](https://www.politybooks.com/bookdetail?book_slug=data-theory-interpretive-sociology-and-computational-methods--9781509539277). Primary methodological bridge. Lindgren's *Discourse Machines* is listed as forthcoming (January 2027), not evidence from a completed book: [publisher](https://www.wiley.com/en-us/discourse-machines-power-and-knowledge-in-the-age-of-large-language-models-p-9781509575114).

**Communication and reflexivity (selective):**
- Luhmann, N. (1992). What is Communication? *Communication Theory*, 2(3), 251–259. https://doi.org/10.1111/j.1468-2885.1992.tb00042.x.
- Esposito, E. (2022). *Artificial Communication: How Algorithms Produce Social Intelligence*. MIT Press. https://doi.org/10.7551/mitpress/14189.001.0001.
- Nassehi, A. (2024, English ed.). *Patterns: Theory of the Digital Society*. Polity. [Publisher](https://www.politybooks.com/bookdetail?book_slug=patterns-theory-of-the-digital-society--9781509558216).
- Castells, M. (2009). *Communication Power*. Oxford University Press. Existing project anchor; see repository source summaries.
- Lindgren, S. (2024). *Critical Theory of AI*. Polity. [Publisher](https://www.wiley.com/en-us/critical-theory-of-ai-p-9781509555772).
- Haraway, D. (1991). *Simians, Cyborgs, and Women: The Reinvention of Nature*. Routledge. [Publisher](https://www.routledge.com/Simians-Cyborgs-and-Women-The-Reinvention-of-Nature/Haraway/p/book/9780203873106). Situated epistemology and cyborg assemblage.
- Hayles, N. K. (2017). *Unthought: The Power of the Cognitive Nonconscious*. University of Chicago Press. [Publisher](https://press.uchicago.edu/ucp/books/book/chicago/U/bo25861765.html). Distinguishes cognition and consciousness.

**Direct validation and technical references:**
- Angst, M., Müller, N. N., & Walker, V. (2025). Automated extraction of discourse networks from large volumes of media data. *Network Science*, 13, e4. https://doi.org/10.1017/nws.2025.4.
- Walker, V., & Angst, M. (2025). Promises and pitfalls of using LLMs to identify actor stances in political discourse. *PLOS ONE*, 20(11), e0335547. https://doi.org/10.1371/journal.pone.0335547.
- Barić, A., Padó, S., & Papay, S. (2024). Actor Identification in Discourse: A Challenge for LLMs? [ACL Anthology](https://aclanthology.org/2024.codi-1.6/). CODI 2024, pp. 64–70, https://doi.org/10.18653/v1/2024.codi-1.6 (ACL metadata checked).
- [DNA/rDNA upstream software](https://github.com/leifeld-lab/dna); [DATS upstream software](https://github.com/uhh-lt/dats). Software and release-level versioning separate from scholarly references.
- W3C (2013). [PROV-O](https://www.w3.org/TR/prov-o/). Follow the LaclauGPT RDF profile for other reused vocabularies and validation.

**PCM companion reading, not required for the empirical paper:**
- Wendt, A. (2015). *Quantum Mind and Social Science: Unifying Physical and Social Ontology*. Cambridge University Press. [Publisher](https://www.cambridge.org/core/books/quantum-mind-and-social-science/3D5DB273B648D0A23B49C1C4ABA5CF7A). Explicit metaphysical proposal; does not validate computational indicators of consciousness.
- Bennett, J. (2010). *Vibrant Matter*. Duke University Press. [Publisher](https://www.dukeupress.edu/vibrant-matter). Nonhuman agency and material participation.
- Shaviro, S. (2014). *The Universe of Things: On Speculative Realism*. University of Minnesota Press. [Panpsychism chapter](https://doi.org/10.5749/minnesota/9780816689248.003.0006).
- Brier, S. (2008). *Cybersemiotics: Why Information Is Not Enough!* University of Toronto Press. [Record](https://www.jstor.org/stable/10.3138/9781442687813).
- Hardt, M., & Negri, A. (2004). *Multitude: War and Democracy in the Age of Empire*. [Publisher paperback record](https://www.penguinrandomhouse.com/books/292993/multitude-by-michael-hardt-and-antonio-negri/9780143035596/). Productive tension with Laclau rather than a forced synthesis.

## 7. Open questions for Tomi and collaborators

1. Is EP24 primarily a multimodal validation stress test rather than a second empirical case of the paper? My recommendation: yes; keep the paper methodological.
2. Is Lindgren the main methodological anchor, White the main new sociological anchor, and Esposito/Nassehi the communication-society context? Recommend this division of labour, retain Castells and Luhmann selectively.
3. Is a limited cyborg/posthumanist reflexivity paragraph sufficient in Phase 2, with the explicit panpsychist / multitude synthesis in PCM? Recommend yes; Wendt can be an acknowledged philosophical horizon without hidden ontology in coding.
4. Which approved strata and languages have coder capacity for a paired multimodal / author-day pilot? Determine from frozen coverage, do not select by favorable results.
5. Is manual upstream DNA/rDNA round-trip and independent projection parity at the chosen release confirmed? Other agents should append reproducible test records, not overwrite this proposal.
6. What is the current corpus coverage for each numbered step in each country and AI26? Request an authorized fresh aggregate-only audit and record dataset identifiers, date, denominators, failure/abstention separately. No live access or private records used here.
7. Does the visualization evidence drill-down expose the observed statement, relation type, review status and source span for every accepted network edge? Report missing links and privacy restrictions; no public deployment without Jeeves.
8. Where different agents disagree about scope, identity, relation or source evidence, document alternative readings and adjudication; never rewrite Tomi's drafts.

**Coordination note:** This proposal does not claim that implementation work is finished, close issues #52/#69 again, or require agents to modify software. Future independent audits should append dated evidence with commit or issue pointers and clearly identify superseded measurements. All authorship remains with Tomi.
