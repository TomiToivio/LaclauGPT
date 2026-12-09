---
document: docs/DNA_FEATURE_PARITY_ASSESSMENT.md
status: research assessment — no implementation
issue: "#266"
upstream: https://github.com/leifeld-lab/dna
upstream_commit: df42fa7bf7cd
upstream_date: 2026-08-26
upstream_licence: "Java: none declared; rDNA: GPL-3"
accessed: 2026-12-09
owner: Tomi Toivio
---

# DNA / rDNA: feature inventory, parity gaps and the licence wall

Assessment for #266. DNA (Discourse Network Analyzer) is Philip Leifeld's tool for discourse network
analysis: a Java desktop application for coding *actor–concept statements* in documents, plus export and
analysis of the resulting two-mode networks; rDNA is the R package that analyses a DNA project from R.

Read at commit `df42fa7bf7cd` (2026-08-26). **Licence finding first, because it constrains everything else:
the Java application ships with no licence file at all, and the R package is GPL-3.** See §5.

**Bottom line:** our `discourse_network` package already implements the core of DNA (binary actor–concept
statements, projections, windows, communities). What it does not have is the *analysis* half — polarization,
concept backbones, phase transitions, scaling — and those are the parts with real methodological weight. None
of DNA's code may be copied; the measures must either be re-implemented from the literature or reached
through file/R interop, and both need Tomi's approval and a citation.

## 1. What DNA is, in files

| Concern | Path |
|---|---|
| Project file, coding model | `dna/src/main/java/model/`: `Document.java`, `Statement.java`, `StatementType.java`, `Value.java`, `Coder.java`, `CoderRelation.java`, `Entity.java`, `TableDocument.java`, `Regex.java`, `Color.java` |
| SQLite persistence of a `.dna` project | `dna/src/main/java/sql/` |
| GUI coding surface, review, network export | `dna/src/main/java/gui/` (incl. `NetworkExporter.java` with `.csv`, `.dl`, `.graphml`) |
| Analysis and export engine | `dna/src/main/java/dna/export/`: `Exporter.java`, `Matrix.java`, `DataFrame.java`, `Polarization.java`, `PolarizationResult.java`, `PolarizationResultTimeSeries.java`, `SimulatedAnnealingBackboneResult.java`, `NestedBackboneResult.java`, `BarplotResult.java`, `ExportStatement.java` |
| R package | `rDNA/rDNA/` (version 3.1.2, `DESCRIPTION` dated 2026-07-26), `R/` with `dna_network.R`, `dna_polarization.R`, `dna_backbone.R`, `dna_phaseTransitions.R`, `dna_scale.R`, `dna_multiclust.R`, `dna_barplot.R`, `rDNA.R` |

Scale: 70 Java source files under `dna/src/main/java`.

## 2. rDNA's public surface

Exported functions found in `rDNA/rDNA/R/`: `dna_init`, `dna_openDatabase`, `dna_addDocuments`,
`dna_addStatement`, `dna_getDocuments`, `dna_getStatements`, `dna_deleteDocuments`, `dna_deleteStatements`,
`dna_getVariables`, `dna_getAttributes`, `dna_setAttributes`, `dna_queryCoders`, `dna_sample`, `dna_network`,
`dna_tidygraph`, `dna_polarization`, `dna_backbone`, `dna_evaluateBackboneSolution`, `dna_phaseTransitions`,
`dna_scale`, `dna_multiclust`, `dna_barplot`, `dna_printDetails`, `dna_api`,
`dna_openConnectionProfile`, `dna_saveConnectionProfile`, `dna_closeDatabase`.

The API is database-first: rDNA opens the `.dna` SQLite project and reads documents, statements, coders and
attributes. There is no in-memory object model to consume, which is why file interop is the only cheap route.

## 3. Feature/parity matrix against our implementation

Our side, baseline first: `LaclauGPT-Data-Analysis/docs/methods/dna_compatibility.md` already documents the
DNA field mapping, agreement semantics and offset handling, and `LaclauGPT-Data-Analysis/scripts/r/rdna_interop.R`
is a **pass-through bridge**: it validates `statement_id, actor_id, concept_id, source_url`, stamps
`producer="rDNA-compatible"` and `interpretation_status="DESCRIPTIVE_ONLY"`, and leaves the rDNA calls to the
researcher. So the R route exists as a file handoff but does not itself compute anything.

The implementation under assessment: `LaclauGPT-Data-Analysis/src/laclaugpt_data_analysis/discourse_network/{models,network}.py`,
`ai26_dna_graph_input.py`, `portable_exchange.py` (`write_graphml`, `read_graphml`),
`analytical_strategies/discourse_network_analysis/`, and the tests
`test_dna_interop.py`, `test_dna_native_compatibility.py`, `test_dna_statement_coding.py`,
`test_discourse_network.py`.

| DNA capability | Where it lives upstream | Ours | Status |
|---|---|---|---|
| Document + statement model (actor, concept, qualifier, date, coder) | `model/Document.java`, `Statement.java`, `Value.java` | `DiscourseStatement` with `ConceptType` (`policy_claim`, `frame`, `signifier`, `imaginary`, `issue_position`, `concept`, `other`), `Stance`, `AgreementStatus`, `ValidationStatus`, `EvidenceSpan` | **parity, ours richer in evidence and review** |
| Statement types / variables per project | `StatementType.java`, `dna_getVariables` | `ConceptType` enum, codebook entries | **partial** — DNA allows arbitrary typed variables; ours is a fixed vocabulary |
| Agreement / disagreement coding | `Value.java` semantics | `Stance` (`support`, `oppose`, `neutral`, `mixed`, `unknown`) | **parity** |
| Coder identity and coder relations | `Coder.java`, `CoderRelation.java`, `dna_queryCoders` | `Producer`, `HumanReview.reviewer` | **partial** — no explicit coder relation model |
| Binary actor×concept matrix | `Exporter.computeTwoModeMatrix()` | `network.py::dna_binary_actor_concept`, `actor_concept_matrix` | **parity** |
| Actor and concept projections | `Exporter.computeResults()` | `dna_actor_projection`, `dna_concept_projection` | **parity** |
| Time windows / slices | `Exporter.computeTimeWindowMatrices()`, `computeKernelSmoothedTimeSlices()` | `fixed_windows()` | **partial** — no kernel smoothing, no per-window normalisation |
| Distance matrices, normalisation | `computeDistanceMatrix()`, `normalizeMatrixResultsToOne()` | — | **gap** |
| GraphML / CSV / DL network export | `gui/NetworkExporter.java` | `portable_exchange.write_graphml` | **parity** (export); no `.dl` |
| Community detection / clustering | `Polarization` clusters, `dna_multiclust` | `community_assignments()` | **partial** |
| **Polarization (index over time)** | `Polarization.java` (genetic algorithm, `PolarizationResultTimeSeries`) | — | **gap** |
| **Concept backbone** (simulated annealing) | `SimulatedAnnealingBackboneResult.java`, `dna_backbone`, `dna_evaluateBackboneSolution`, `NestedBackboneResult` | — | **gap** |
| **Phase transitions** | `dna_phaseTransitions` | — | **gap** |
| **Multidimensional scaling of positions** | `dna_scale` | — | **gap** |
| Concept barplot | `dna_barplot`, `BarplotResult` | dashboard (different object) | **gap, low priority** |
| Document sampling | `dna_sample` | study configs (manual) | **gap, low priority** |
| GUI coding with coder review | `gui/` | review states without a coding UI | **gap, deliberate** |

## 4. Decisions

| Decision | Applies to | Reason |
|---|---|---|
| **interop** | statement/document/coder CSV in and out | the only licence-safe path; format is simple (document key, actor, concept, value, date, coder) |
| **interop (optional, external)** | rDNA analyses | call `Rscript` against a user-installed rDNA with an exported CSV, read back a CSV/JSON result; never a dependency of our tests. `scripts/r/rdna_interop.R` is the existing bridge and currently only passes the statement table through — a wrapper that runs `dna_polarization()`/`dna_backbone()` would be a new script, not a modification of that contract |
| **reimplement** | polarization, backbone, phase transitions, scaling | measures are published and citable; code is not reusable |
| **reject** | Java GUI, `.dna` SQLite project file format | undocumented internal schema; reading it would be reverse engineering, not interop |
| **reject** | copying any Java or R source | see §5 |
| **keep separate** | Laclauian equivalence/antagonism vs DNA's actor–concept network | an edge in DNA means "actor stated a concept with a value", nothing more |

The last row is the one that matters scientifically. A DNA edge is a *coding relation*, not an
articulation; a dense DNA network says actors talk about the same concepts, not that their demands are
equivalent. Any figure produced from a DNA-derived graph must name its edge semantics in the caption
(`docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md` already requires a `GraphProjection` record; that record is
where the sentence belongs).

## 5. Licence finding (the hard constraint)

| Component | Evidence | Consequence |
|---|---|---|
| Java DNA | no `LICENSE`, `COPYING`, `NOTICE` or licence header found at repository root or in `dna/` at `df42fa7bf7cd`; `dna/build.gradle:24` only mentions overwriting bundled third-party licence files when building the fat jar | **All rights reserved by default.** No code may be copied, adapted or vendored. Only interop through files and through documented behaviour. |
| rDNA | `rDNA/rDNA/DESCRIPTION:51` → `License: GPL-3 \| file LICENSE` | GPL-3. Copying any of it into a CC0-1.0 repository would force that combined work to GPL-3, which contradicts this project's licensing. **Interop only.** |
| Our repositories | `LICENSE` = CC0-1.0 | no GPL-3 code may be linked or embedded; a subprocess call to an independently installed R package is not linking, but the analysis output must be treated as external |

If Tomi ever wants the measures *inside* our package, they must be written from the published descriptions
(Leifeld's polarization and backbone papers, cited in DNA's own `bibliography/` directory) and reviewed as
our own implementation. That is a scientific decision, not an engineering one, and it is why §8 keeps those
tickets separate.

## 6. Semantics that must be stated before any measure is implemented

For every DNA-derived measure, the documentation must state:

1. **Unit** — statement, document, actor, or actor-day; DNA counts statements by default.
2. **Denominator** — the number of statements, of documents, or of actors; a polarization figure means
   nothing without it.
3. **Edge semantics** — actor–concept agreement/opposition, co-occurrence, or projection; and whether
   "agreement" is within-document or across documents.
4. **Time window** — length, alignment (calendar month vs rolling), and how statements with no date are
   handled.
5. **Missingness** — an absent concept is not a neutral stance; DNA's own coding distinguishes abstention
   from absence, and our `AgreementStatus` enum (`coded`, `ambiguous`, `not_applicable`, `abstain`) already
   carries the vocabulary.
6. **Sensitivity** — at least one alternative window length, reported.

No figure may claim to measure Laclauian antagonism on the strength of a DNA measure.

## 7. Test plan (synthetic, cross-tool)

| Test | Fixture | Assertion |
|---|---|---|
| CSV round trip | 3 documents, 4 actors, 5 concepts, 20 statements | import → export → identical rows and values |
| Matrix parity | same fixture | our binary matrix equals a hand-computed matrix |
| Projection parity | same fixture | actor-projection values equal hand computation |
| Window parity | statements across 6 months, 3 windows | per-window counts equal hand computation |
| Polarization | fixture with two perfectly opposed camps and one mixed | measure takes its extreme values; documented bounds |
| Polarization monotonicity | progressively more overlap between camps | measure moves monotonically |
| Backbone | small bipartite graph with one dominant concept | backbone retains the dominant concept, drops the rare one |
| Round-trip with rDNA (optional, skipped by default) | exported CSV + installed rDNA | our matrix equals `dna_network()` output; **skipped** and reported as unverified when R or rDNA is absent |
| GraphML conformance | `write_graphml` output | readable by `read_graphml` with identical nodes/edges/attributes |

The rDNA comparison is deliberately optional and marked unverified when unavailable: an unrun test must
never be reported as a passing one.

## 8. Proposed incremental tickets

| # | Ticket | Size | Notes |
|---|---|---|---|
| A | DNA statement/document/coder CSV import + export, with round-trip tests | M | licence-safe, immediately useful |
| B | Explicit coder identity and coder-relation fields in `DiscourseStatement` | S | closes the partial gap; needed for agreement work in #265 |
| C | Polarization measure, implemented from the literature with a citation and bound tests | M | scientific decision; needs Tomi's approval of the definition |
| D | Concept backbone (simulated annealing) with a small-graph correctness test | M | as above |
| E | Phase transitions / MDS scaling evaluation (research spike, no implementation) | S | decide whether they answer a question we actually have |
| F | Optional external rDNA runner (`Rscript`, user-installed) documented as unverified-by-default | S | interop, not a dependency |

A and B are prerequisites for anything else; C and D are the scientifically interesting ones and must not
be rushed. E may well conclude "reject as not our question", which is a perfectly good outcome.

## 9. What this document does not claim

- DNA and rDNA were not installed or run. Every claim about them is from source at `df42fa7bf7cd`.
- The absence of a Java licence file is a finding about the repository at that commit, not a legal opinion;
  it is the reason for a conservative decision, not a substitute for Tomi's own judgement.
- No claim is made that our projections are numerically identical to DNA's; the test plan exists precisely
  because they might not be.
---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT. The tickets proposed here are proposals and require
human approval of scope before any implementation.
