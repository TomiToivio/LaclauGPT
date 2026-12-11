# DMAGT — Discursive-Material Assemblage Graph Theory: research roadmap
## Annotated bibliography, concept crosswalk and technology decision matrix (issue #331)

**Status: planning proposal. Nothing here is approved, implemented or required.**
No core prompt, schema, codebook, routing rule or deployment changes follow from
this document. This is the research-planning increment for LaclauGPT #331 and the
owner interest threads of 2026-12-11; it coordinates with #190, #200, #284, #293,
#297 and #329. Experimental Stage 3 remains optional. Existing Stage 0–2 outputs
and the December core freeze (#149) are preserved.

---

## 1. The five owner threads, stated as research questions

### Thread A — Wittgenstein/Rorty pragmatics + LLM + Symbolic AI + Discourse Graphs

**Owner ask:** LLMs + Symbolic AI + Discourse Graphs as agent tools, human queries,
visualization; check Laclau's interest in Wittgenstein and Rorty; search tools
combining logical queries and graph databases.

**LaclauGPT already contains the correct constraint.** `docs/proposals/NEURO_SYMBOLIC_CYBERNETIC_QUANTUM.md`
(#284) states the Wittgenstein constraint properly: *meaning is use* (PI §43),
*family resemblance* (§§66–77), *rule-following* (§201), *no private rule / no
meta-language*. A symbolic layer is therefore an **audit layer**, never the
authority on meaning. It checks internal consistency, span-traceability and
reproducibility; authority stays with evidence plus human adjudication. That
document already specifies three layers (LLM proposes, knowledge graph stores,
symbolic rules validate) with an RQ, input/output contracts, metrics and failure
criteria. DMAGT should follow that same discipline; the pragmatics pillar is
already drafted there and must be reused, not rewritten.

**Rorty adds a caveat.** Rorty's contingency and irony (Rorty 1989, cited in #331)
implies no vocabulary — including graph schema, ontology or formal logic — is the
"final" vocabulary. The graph is a vocabulary we choose for our purposes, revisable
in use. This is a methodological stance, not a license for relativism about
evidence: provenance and reproducibility stay binding.

**Tool search — logical queries + graph databases (verified):**

- FalkorDB GraphRAG SDK: hybrid pipeline combining vector search, full-text search
  and relationship expansion, with optional text-to-Cypher for counts and
  aggregates.[8] This is the pragmatically cheapest entry point for natural
  language → graph query on the existing FalkorDB stack under evaluation.
- SPARQL-LLM (2025): real-time SPARQL query generation from natural language using
  lightweight metadata from SPARQL endpoints and prompt enrichment — outperforms
  iterative KG-traversal agent approaches in the paper's evaluation.[9]
- Zhang et al. survey (2020): the standard map of neural, symbolic and
  neural-symbolic reasoning on knowledge graphs; use it to benchmark which hybrid
  strategy (e.g. differentiable rules, graph neural networks, rule learners) fits
  discourse validation rather than re-inventing a combination.[10]
- Discourse Graphs (Protocol Labs ecosystem): a tool and schema for turning
  research claims, evidence and questions into collaborative graphs; each node is
  a question, claim or evidence note, with support/oppose edges and multi-claim
  coexistence.[7] Distinct from LaclauGPT's political-discourse graphs; the #331
  body itself warns to keep research-argument graphs separate from discourse
  formations.

**Decision for later, not now:** SWI-Prolog vs clingo ASP vs Z3 (issue #331 table
says "choose one initially"). The existing #284 proposal leans Datalog/Prolog-style
for invariant validation; that is the front-runner but not yet committed.

### Thread B — Saussure and structuralism, validated by LLM structuralism

**Owner ask:** Saussure + Structuralism validated by LLM Structuralism; Word2Vec
and embeddings to study meaning; NLP tools like spaCy; scientific and technical
references; start from arXiv 2410.13065v1; use Heiskala's *Semiotic Sociology* as
background.

**Verified anchors:**

- Vromen (2024), *Language Models as Semiotic Machines*: reconceptualizes LLMs as
  semiotic machines rather than cognitive models; word2vec operates inside
  Saussure's framework of language as a relational system of signs; the
  distribution-over-contexts view aligns with post-structuralist meaning; the
  prompt + attention mechanism keeps semantic value open to new contexts.[1]
- Kozlowski (2026), *Computational structuralism* (Theory & Society 55:35, open
  access): LLM success is a proof of concept for structuralism — fully relational
  models with no external referents can generate contextually appropriate
  discourse; proposes that discourses can be modeled as systems of transformations
  over relationally defined elements, distilling "the latent forms that render
  content meaningful."[3]
- Word-embedding foundations review (PMC): word embeddings operationalize core
  premises of structural linguistics; the space between word vectors captures
  semantic information (e.g. woman − man differences); contextualized vs
  non-contextualized embeddings trained on similar corpora often perform
  similarly, "validating structuralist visions of coherence"; but critiques of
  coherence and purely relational meaning apply — multimodal embeddings capture
  different information, and less than 5% of a word's contextual meaning is
  explained by a single vector.[6]
- Heiskala 2021, *Semiotic Sociology*: already registered in-repo at
  `docs/glossary-sources/heiskala-2021-semiotic-sociology.md`. Use it as the
  sociological frame: signs in social practice, meaning conventions, the
  interplay of meaning and social structures — the bridge from Saussure to
  institutional/social analysis that LaclauGPT's Stage 2 needs.

**Suggested NLP stack (technical plan, not installed):** spaCy for Finnish
inflection/compound morphology and dependency parsing; sentence-transformers or
contextual embeddings for surface similarity; scikit-learn embeddings for
correspondence analysis and opposition vectors; explicit separation between
statistical similarity (retrieval aid) and Laclauian roles (equivalence/difference
are *contextual signed relations*, never cosines alone). This matches the existing
#331 minimal-graph-semantics rule: "chains of equivalence/difference: contextual
signed relations, not simple co-occurrence."

### Thread C — Platonic Representation Hypothesis + DMAGT

**Owner ask:** LLMs show meaning is relational (Saussure) AND that intelligence
develops toward an ideal form; how to use the theory of Platonic Forms with
LaclauGPT; this "also validates" Jung and Kastrup; how to operationalize; source
arXiv 2405.07987.

**The source, precisely:** Huh et al. (2024), *The Platonic Representation
Hypothesis*: representations in AI models are converging — over time, across
domains and modalities, neural networks measure distance between datapoints more
and more alike, hypothesized to drive toward a shared statistical model of
reality "akin to Plato's concept of an ideal reality"; the paper discusses
selective pressures, limitations and counterexamples.[2]

**How to use it with LaclauGPT — and how not to.**

- **Allowed, valuable:** PRH is an empirical convergence claim about learned
  representations. It is directly usable as a *hypothesis* about discourse data:
  different models/prompts should converge on the same relational structure of
  signifier opposition and articulation, testable precisely as the #331 benchmark
  (stability across models/prompts/languages) and the #833 gold-set design
  prescribe. That is operational: measure representational agreement across
  models, languages and prompts; report distributions, not a single score.
- **Bounded by the paper itself:** PRH says "akin to Plato's ideal reality" — a
  metaphor with stated limitations and counterexamples, not a proof of any
  metaphysical Form. The paper's own caution is the ceiling on what the citation
  may claim.
- **Jung/Kastrup:** Sameness of pattern across models is *not* evidence of
  archetypes or a universal mind; that inference is a philosophical leap the
  source does not make. These can be registered as interpretive hypotheses in the
  Stage 3 backlog with explicit falsification criteria, exactly as #284's quantum
  agenda is held: "compare competing frameworks rather than presuppose the label."
  If we claim PRH "validates" Jung, we must also record what would disconfirm it —
  otherwise it is not a research claim.
- **Rorty guard again:** convergence is an empirical tendency of our trained
  systems, not the discovery of the final vocabulary. The graph is a tool; the
  ideal representation is a limit concept we may approach, not possess.

### Thread D — Spencer-Brown's Laws of Form as a bridge

**Owner ask:** Laws of Form as a bridge between Laclau, Deleuze, Luhmann; how to
use with Discourse Graphs.

**Verified anchors:** Luhmann's use of Spencer-Brown concentrates on chapters 1, 2
and 11 of *Laws of Form* (distinction, indication, re-entry), omitting the algebra
(emerald chapter "Theory, Society, and George Spencer-Brown"); a computational
experiment exists (Nextjournal) implementing parts of LoF with Luhmann's
sociology. #284's planning already records the constraint set: distinction is not
automatically antagonism, unmarked is not empirical absence, a graph cycle is not
autopoiesis, and "no claim that these theories have been validated as a package."

**How to use (bounded, as the issue demands):** the primary formal object of LoF
is the distinction — mark/unmark, with re-entry. That is formally the same shape
as Laclau's frontier construction (inside/outside of a discourse formation) and
Luhmann's system/environment. A DMAGT graph can attach to each edge a *distinction
operator*: which side of the boundary the relation observes from. This is a
**bounded experiment, not an equivalence** (the issue body states exactly this).
Concretely: a small prototype could express frontier edges as LoF-style crossings
and test whether the formal notation adds explanatory power over a plain signed
graph — with the failure criterion that if the notation changes nothing about
downstream inference, it is decoration and should be dropped. It is a candidate
notation inside the symbolic/GOFAI layer (#284's audit layer), not a new database
or mandatory service.

### Thread E — Cybernetics, systems theory, network science, graph theory

**Owner ask:** use cybernetics/systems/network science/graph theory with
discursive-material assemblage graphs; the thread points again to arXiv 2405.07987
(covered in Thread C).

**Verified anchors already in #331's own bibliography:** Brier's cybersemiotics
(Peircean triad + Luhmann's communication as the transdisciplinary foundation);
Ashby, von Foerster, Maturana & Varela, Bateson; Esposito's artificial
communication; Kivelä et al. multilayer networks; Leifeld's Discourse Network
Analysis; Butts' relational event framework; Wasserman & Faust and Breiger.

**Planned, evaluated, not installed:** NetworkX/igraph/Leidenalg for bipartite
actor-concept signed graphs; multilayer/higher-order representations only when a
research question demands them (avoid hypergraphs until justified — issue
language); temporal network statistics (relational events, dynamic coalitions)
compared against permutation/null models; feedback/recurrence measurement with
explicit bias checks (Brier's cybersemiotics is the theory anchor for treating
communication as recursive observation rather than one-way signal flow).

---

## 2. Concept crosswalk (theory → graph schema)

Reuse the existing 39-term crosswalk (`docs/ONTOLOGY_CROSSWALK.md`, `schemas/
ontology_crosswalk.v1.yaml`): 12 terms mapped to external vocabularies, 27 local
with stated reason, 5 explicit non-equivalences, CI-verified. DMAGT adds no new
ontology classes casually; every new term must argue against the existing purpose
table (skos, prov, oa, time, geosparql, dcterms, schema, rdf/rdfs/owl/xsd).

| Thread | Theoretical object | Existing / proposed graph element | Rule |
|---|---|---|---|
| A | Articulation (Laclau) | typed relation via existing `Articulation` local term | contextual, evidence-linked, not co-occurrence |
| A | Claim/evidence (Discourse Graphs) | node kinds question/claim/evidence with support/oppose | kept distinct from Laclauian discourse formations; reuse Discourse Graph schema where it fits, do not merge vocabularies |
| B | Signifier (Saussure) | `Signifier` per #228 minimal Stage 1 definition; form/kind/evidence/situated meaning | no new ontology class; embedding similarity is retrieval aid, not role |
| B | Equivalence/difference chains | signed contextual relations | never cosines alone; evidence of articulation required |
| C | Convergence/ideal representation | analysis-time measurement over embeddings (representational agreement) | hypothesis, not entity in the graph; report distributions |
| D | Distinction/frontier (LoF) | optional boundary/distinction operator on edges | bounded experiment; frontier edge ≠ antagonism by default; drop if no inference value |
| E | Communication event (Brier/Luhmann) | typed event node with observer position | distinguish communication from persons; recursion measured, not assumed |
| E | Material infrastructure | schema.org / dcterms resources + PROV | discursive-material knot: relations to artifacts carry provenance, no causal inference from edges |

## 3. Verified bibliography for this increment

- [1] Vromen, Elad (2024). *Language Models as Semiotic Machines: Reconceptualizing
  AI Language Systems through Structuralist and Post-Structuralist Theories of
  Language*. arXiv:2410.13065v1.
- [2] Huh, Minyoung; Cheung, Brian; Wang, Tongzhou; Isola, Phillip (2024). *The
  Platonic Representation Hypothesis*. arXiv:2405.07987 (v5, July 2024).
- [3] Kozlowski, Austin C. (2026). *Computational structuralism: Toward a formal
  theory of meaning in the age of digital intelligence*. Theory and Society 55:35.
  DOI 10.1007/s11186-026-09685-z (open access).
- [4] Zeldes, Amir; Aoyama, Tatsuya; Liu, Yang Janet; Peng, Siyao; Das, Debopam;
  Gessler, Luke (2025). *eRST: A Signaled Graph Theory of Discourse Relations and
  Organization*. Computational Linguistics 51(1):23–72. DOI 10.1162/coli_a_00538.
- [5] Mácha, Jakub (forthcoming). *Sign First, Truth Lost: Large Language Models
  and the Limits of Structuralism*. Ai and Innovation. (Critical counterpoint:
  LLMs attain attentional/syntactic/semantic unity but nothing secures
  propositional unity; hallucination and semantic drift follow — structuralism
  leaves truth-relevance unaccounted for). **Include in the tensions section of
  the DMAGT theory note; the synthesis is not established.**
- [6] *Theoretical foundations and limits of word embeddings: what types of
  meaning can they capture?* PMC11565583. (Operationalizes structural linguistics
  with embeddings; documents both validation and limits of coherence.)
- [7] Discourse Graphs — https://discoursegraphs.com/ (tool/schema: questions,
  claims, evidence nodes; support/oppose edges; collaborative synthesis).
- [8] FalkorDB GraphRAG SDK — https://docs.falkordb.com/genai-tools/graphrag-sdk
  (hybrid vector + full-text + relationship expansion, optional text-to-Cypher).
- [9] *SPARQL-LLM: Real-Time SPARQL Query Generation from Natural Language
  Questions* (arXiv:2512.14277v2, 2025).
- [10] Zhang et al. (2020). *Neural, Symbolic and Neural-Symbolic Reasoning on
  Knowledge Graphs*. arXiv:2010.05446.

Also in-repo, already registered: Heiskala 2021 (semiotic sociology),
`docs/glossary-sources/heiskala-2021-semiotic-sociology.md`; #228 Saussurean
signifier operational definition; #284 neuro-symbolic/cybernetic/quantum proposal
including its Wittgenstein constraint; #259/293 39-term ontology crosswalk;
#297 architecture decision (Processing vs Analysis).

## 4. Technology decision matrix (candidates, not commitments)

| Need | Candidates | Lean | Why |
|---|---|---|---|
| Graph backend | FalkorDB; Neo4j; Oxigraph | FalkorDB (benchmark before selecting, per #331) | existing FalkorDB stack; GraphRAG SDK natural-language querying[8] |
| RDF/OWL layer | RDFLib, pySHACL, JSON-LD, SPARQL | RDFLib + pySHACL (no new service) | existing schema profile and validator in repo |
| Symbolic validation | SWI-Prolog; clingo ASP; Z3 | Prolog/Datalog-style per #284; choose one initially | audit layer invariants per #284 |
| NL → graph query | text2Cypher; SPARQL-LLM[9] | SPARQL-LLM-style or FalkorDB SDK | human queries without graph expertise |
| Embeddings/structuralism | spaCy; sentence-transformers; scikit-learn | spaCy for FI morphology + transformers for similarity | Thread B plan |
| SNA/network | NetworkX; igraph; Leidenalg | NetworkX first | per #331, no new mandatory deps |
| Visualization/editing | existing Streamlit admin; Cytoscape.js; Gephi export | existing admin first; evaluate Cytoscape.js for interactive editing | owner asks for "good visualizations and user-friendly editing" — requirement to scope in a later, separate increment |

## 5. Open questions for Tomi (owner decisions, not agent choices)

1. **Thread C framing:** May the convergence claim be registered in the Stage 3
   backlog as a hypothesis with explicit falsification criteria (recommended), with
   Jung/Kastrup held as interpretive comparisons — or do you want it stronger than
   the source supports?
2. **Wiki-shaped visualization:** "good visualizations + user-friendly editing of
   graphs" is a real UX workstream (Cytoscape.js vs Streamlit admin rework). Is
   that in December scope or a post-freeze increment in the #329 consolidation?
3. **Symbolic engine:** confirm SWI-Prolog-style invariants as the initial choice
   (per #284) so the benchmark can be scoped.
4. **Semiotic Sociology use:** confirm Heiskala is the primary sociological bridge
   for Thread B (vs. Kozlowski's computational structuralism as primary — or both,
   assigned different jobs).

LaclauGPT

## Sources

[1] https://arxiv.org/html/2410.13065v1 — Vromen — Language Models as Semiotic Machines (2024)
[2] https://arxiv.org/abs/2405.07987 — Huh et al. — The Platonic Representation Hypothesis (2024)
[3] https://link.springer.com/article/10.1007/s11186-026-09685-z — Kozlowski — Computational structuralism (Theor Soc 2026)
[4] https://aclanthology.org/2025.cl-1.3 — Zeldes et al. — eRST: A Signaled Graph Theory of Discourse Relations (CL 2025)
[5] https://philarchive.org/rec/MCHSFT — Mácha — Sign First, Truth Lost (critical counterpoint)
[6] https://pmc.ncbi.nlm.nih.gov/articles/PMC11565583 — Theoretical foundations and limits of word embeddings (structural linguistics operationalization)
[7] https://discoursegraphs.com — Discourse Graphs — collaborative knowledge synthesis tool
[8] https://docs.falkordb.com/genai-tools/graphrag-sdk — FalkorDB GraphRAG SDK
[9] https://arxiv.org/html/2512.14277v2 — SPARQL-LLM: Real-Time SPARQL Query Generation from Natural Language (2025)
[10] https://arxiv.org/pdf/2010.05446 — Zhang et al. — Neural, Symbolic and Neural-Symbolic Reasoning on Knowledge Graphs (2020)
