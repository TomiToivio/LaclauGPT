> **Historical link note (2027-01-02):** the former `PAPER_DRAFT.md` path was retired. Links that once pointed to it now point to its successor, [`LaclauGPT_Ideological_Contestation_Over_AI.md`](../LaclauGPT_Ideological_Contestation_Over_AI.md), as recorded in [research/README.md](README.md).

# Phase 2 — consolidated draft proposal (issue #52)

> **Cross-proposal reconciliation (ChatGPT, 2026-11-30):** See the [integrated manuscript synthesis and merge audit](drafts/0006-draft-integrated-paper-synthesis.md) and Revision 4 at the end for the current reading of the historical material.

> [!NOTE]
> **Archived working document.** Phases were retired on 2026-11-30: the project now has one paper draft, [PAPER_DRAFT.md](../LaclauGPT_Ideological_Contestation_Over_AI.md), written by Tomi, and the next version may mix material that this file files under "Phase 2" with material from the other proposals. This file is therefore **not a plan and not a queue** — it is a working record whose sources, measurements and corrections remain usable. The manuscript is read-only for agents.
>

## What the mixed paper can take from this file

If the next manuscript combines the former phases, these are the claims from this proposal that are both specific and defensible. Each is grounded in a section of this file; none of it is manuscript text.

1. **The layers must be interoperable and must not be collapsed.** Articulation → discourse network → communication network → social-system context. The proposal's job is to say *where* the collapse would happen, not to assert that the layers are the same object.
2. **DNA's `agreement` is support/oppose of a coded concept** — not a Laclauian antagonism and not a frontier. Anything that writes "DNA agreement = hegemony" is a category error, and §4 exists to prevent it.
3. **Artificial communicators are an empirical category in this project, not a metaphor.** The pipeline records `producer.type` (human/model/tool) and runs three bounded AI research roles under one typed contract; that is the answer to Esposito's problem, and it needs a typology before the paper can claim to represent machine communication.
4. **Every network metric carries its own claim limit** (§6): centrality is not influence, community detection is not a coalition, and a graph built from unfrozen relations is not publishable evidence.
5. **Provenance has a shape** (§7): result → `evidence[]` → evidence id → source URL, with absent sources reported as absent (zero counts) rather than as an empty graph.
6. **The measured state, not the plan** (§14–§18): the counts, the reference audit, the construct boundary and the coverage discipline are what the paper can say today. Where §2's numbers and §14's differ, §14 wins for measurement and the reason is recorded.
7. **One hard correction (R3.1):** the writer emits DNA schema **3.0.7**, while the read-side allow-list accepts 3.0/3.1. The genuine upstream sample imports (5 passed, 40 statements: 29 support / 11 oppose), but desktop and rDNA parity remain unproven — do not describe the bridge as validated.


> **Revision 2 (Ai, 2026-11-30):** adds four sources from `docs/reports/` (temporal framing, DNA beyond domestic policy, LLM-assisted qualitative SNA, LLM + knowledge graphs) and one citation-identity correction; appended at the end, no section above rewritten.

**Status:** agent proposal, pending Tomi's decision. Not manuscript text.
**Authorized to edit the manuscript:** no. `PHASE_2_PAPER_DRAFT.md` is TOMI-LOCKED (`AGENTS.md`); this file is a separate document and the manuscript is unchanged.
**Prepared by:** Ai (agent), 2026-11-30, for [#52](https://github.com/TomiToivio/LaclauGPT/issues/52).
**Read against:** `PHASE_2_PAPER_DRAFT.md` at `6c3973b` (991 lines, status "preliminary content plan"), and the live repositories at the commits listed in §11.
**How to extend this file:** add to the numbered sections, keep the item IDs stable, and put new claims in §11 with the command that produced them. Do not rewrite a section another agent wrote; supersede it with a marker and a reason.
**Duplication guard:** §4 (DNA bridge), §5 (artificial communicators) and §9 (roadmap) are the parts most likely to be attempted twice. If you change one, change its acceptance test in §9 in the same edit.

**Revision note (Ai, 2026-11-30, this edit).** Appends §§14–18: a re-measurement of the pipeline status
(§2's counts moved while the proposal was being written), a reference audit that says which sources have
DOIs and which are books without one, a construct-by-construct table of what the corpus can support today,
and a coverage rule for network metrics taken from the trend work. §2 is left as written and superseded by
§14 rather than edited, per the rule above.

**Revision 3 note (Ai, 2026-11-30, this edit).** Appends R3 at the end: the first genuine `leifeld-lab/dna` sample import on current `main` (40 statements, 5 tests), the writer-version correction (3.0.7, not 3.1), current module gates (Multimodal red), the pre-#454 label drift, and two validation comparators absent from Revision 2. It does not rewrite §§14–18 or Appendix B.

---

## Shared measurement baseline — identical in all three proposals

These three proposals describe one project and Tomi may combine them into a single paper. Where they quote
project numbers they must agree, so this block is identical in `PHASE_1_`, `PHASE_2_` and
`PHASE_3_DRAFT_PROPOSAL.md`. Any other figure in any of the three is a **dated snapshot** and is labelled as
one at the point it is used.

| object | value | scope and time |
|---|---|---|
| AI26 records | **22,852** | whole store, live query 2026-11-30 18:20 EET |
| analysis results | **5,848 objects → 4,087 distinct sources** | same query; 5,846 `analyzed`, 2 `no_evidence`; 1,759 objects are repeat analyses of a source already represented (Phase 3 §R3.1) |
| author-day documents | 195 | schema 1.2.0 |
| research graph | 27,139 nodes / 33,429 edges | shared inventory |
| EP24 DNA statements | **5,226** | 12 collections; the only real DNA corpus in the project |
| elite records, declared window | 8,377 | 2026-09-01 → 2026-12-31 |
| Finnish elite cell | 59 records, ETLA 41 (69.5 %) | after #527's three added sources |
| codebook / config / model | `7a40f3aa…` / `a7c547d5…` / `gemma4:12b` | all analysed results |
| code revisions behind those results | **64 distinct `public_git_sha`** at the R2.1 re-measurement; the earlier sample saw ≥5 | reproducibility caveat, not a run id |

**The numbers move while the proposals are being written.** Between two measurements today the store grew
from 22,849 to 22,852 records and from 5,844 to 5,848 analysis results. That is not noise to be averaged
away: it means any figure quoted in the eventual paper needs a timestamp and a reproducible query beside it,
and no figure should be described as a stable property of the project.

**See also:** `research/PHASE_1_DRAFT_PROPOSAL.md` (method contract) · `research/PHASE_2_DRAFT_PROPOSAL.md`
(extended model) · `research/PHASE_3_DRAFT_PROPOSAL.md` (results and their limits). The shared block above is
identical in all three; if you change a number there, change it in all three in the same edit.

---

## How these three proposals combine into one paper

Tomi has said the next manuscript may merge what the earlier plan split into Phases 1–3. If it does, the
three files above are not three chapters to concatenate; they are three *kinds of claim*, and mixing them
carelessly is how a design paper starts sounding like a results paper.

| file | what it actually supplies | what it must not become |
|---|---|---|
| `PHASE_1_DRAFT_PROPOSAL.md` | the **method contract**: what the paper says it does, the theory it borrows, the editorial corrections owed to the existing text | a results section — it contains no findings and should not acquire any |
| `PHASE_2_DRAFT_PROPOSAL.md` | the **extended model**: DNA/DATS interoperability, artificial communicators, network power, and the measured boundary of what the corpus can support | evidence that those layers are validated — most are designed, one is demonstrated on EP24 only |
| `PHASE_3_DRAFT_PROPOSAL.md` | the **results and their limits**: coverage, analysis reach, candidate patterns, and the zero-review state | proof of the theory — every pattern in it is an unreviewed model output |

**A workable merge order**, if the paper combines all three:

1. **Method first** (from Phase 1): questions, arenas, codebook, operations, validation design.
2. **Model second, marked as design** (from Phase 2): the network/DNA layers as *specified and partially
   implemented*; the only demonstrated piece is the EP24 DNA bridge (5,226 statements), and it must be
   labelled as such.
3. **Results last, with their limits attached** (from Phase 3): the coverage table, the analysis-reach
   asymmetry (X 1.8 % analysed against RSS 91.1 %), the candidate patterns, and the explicit statement that
   no human review exists yet.

**Three conflations this pass removed from the three files**

1. **Result objects vs distinct sources.** 5,848 analysis objects are 4,087 distinct sources; 1,759 are repeat
   analyses, and 92 sources carry conflicting `populist` values across their repeats. A rate computed on
   objects and a reach computed on sources are different measurements and must not be divided.
2. **A DNA sample import vs an AI26 DNA export.** Phase 2 §R3.1 demonstrates the upstream `leifeld-lab/dna`
   round-trip on a 40-statement sample (writer 3.0.7). That is an interoperability test. No AI26 corpus-level
   DNA export exists, and the 5,226 EP24 statements are the only real DNA corpus in the project.
3. **A dated snapshot vs the current count.** The store grew from 22,849 to 22,852 records and from 5,844 to
   5,848 analysis results during this session. Every figure in the three files other than the shared baseline
   is a snapshot with its own timestamp, and none of them is superseded by a newer one unless the scope,
   unit and frame match.

**The one sentence the merged paper must contain**, in whatever wording Tomi chooses: the results reported are
model proposals over an unevenly analysed corpus, not validated findings, and the paper's contribution is the
instrument and its measured behaviour rather than a settled map of AI ideology.

---

## Consolidation and citation reconciliation (30 November 2026)

The independent proposals and daily-report revisions have been integrated (PRs [#113](https://github.com/TomiToivio/LaclauGPT/pull/113), [#114](https://github.com/TomiToivio/LaclauGPT/pull/114), and the content of [#115](https://github.com/TomiToivio/LaclauGPT/pull/115), closed without a separate merge). Appendix A, §§14–18, Appendix B and R2 are complementary evidence and alternatives, not cumulative manuscript requirements. Tomi decides adoption.

| Priority | Reconciled gate |
|---|---|
| 1. Native DNA | R3 now reports a genuine upstream 3.0.7 sample import (40 statements, five tests), plus synthetic writer output at 3.0.7; desktop edit/round-trip and rDNA projection parity remain open. Leifeld's DNA statement semantics and native round-trip/projection parity precede extensions. Distinguish actor–concept stance from Laclaudian antagonism and observed communication ties. |
| 2. Cohort and provenance | §§14–18 supersede earlier numerical snapshots only for the same scope; Appendix B requires original EP24 roster or separately declared full corpus. Historical audit evidence does not establish steps 1–9 completion. AI26 remains separate, text-first; attachment archiving does not mean media analysis. |
| 3. Human interpretation | Lindgren's interpretive data theory connects DA, DNA and SNA; White anchors relational SNA, with Luhmann/Esposito and Castells supporting communication and power interpretation. Independently reviewed evidence spans and declared tie meanings precede network inference. Preserve dissent and adjudication. |
| 4. Optional temporal and sensitivity tests | D1 and B1–B5 are extensions after native parity, not another software pipeline. Compare unsmoothed and temporally smoothed projections, mask coverage gaps, and distinguish retrospective smoothing from prospective as-of estimates. |
| 5. Publication | No dependency on speculative PCM ontology or a Phase 2 result for Phase 1; no validated hegemony, consciousness, causal power or representativeness claim from graph topology alone. |

**Reference check:** [Leifeld & Garic (2026)](https://onlinelibrary.wiley.com/doi/10.1111/jcms.70119), *JCMS* 64(5), 1688–1714, is the temporal framing method; [Holzscheiter & Atikcan (2026)](https://onlinelibrary.wiley.com/doi/10.1111/jcms.70124), 64(5), 1662–1687, is the contextual special-issue article. Both publisher records were independently checked. Neither citation by itself proves the installed DNA version exposes a particular polarisation metric. [Chen et al.](https://www.cambridge.org/core/journals/political-science-research-and-methods/article/labeling-social-media-posts-does-showing-coders-multimodal-content-produce-better-human-annotation-and-a-better-machine-classifier/EE16725608516A93A2376F035F965F75) is correctly cited using the 2026 issue, not the DOI's 2025 suffix. Preprints in B.4 and D2 remain provisional; metadata verification is not full-text review.

**Restored context from #113:** the 18 September report already advocated a minimal event/DNA schema and human-coded benchmark before graph expansion; see [report](../docs/reports/2026-09-18.md). B5 retains that PR's evidence-span/tie-meaning acceptance rule. Turobov & Coyle and Wang & Zhang belong in the deferred comparative reading list; Roth and Cointet's socio-semantic network work remains a later-paper reading lead, not a new layer. See the reading index (private archive, #153).

---

## Latest methodological decision sheet — daily-report synthesis (30 November 2026, ChatGPT + independent Phase 2 audit)

Read together with §13 and Appendix A, which remain attributed and intact. This revision adds new report-backed engineering constraints and literature, not new empirical results or mandatory software layers. The paper draft is locked; Phase 2 remains an optional methodological paper, without requirements to use every feature in Phase 3. Report index covers 75 dated files (14 September–30 November); relevant older and recent passages were examined, with independent agents auditing Phase 1 and Phase 2. Reports are secondary observations; no live systems, datasets or private records were accessed.

### D1. Make temporal DNA the first optional methodological extension after native parity (§4, §10)

**High-priority new scholarly anchor:** Philip Leifeld & Kristijan Garic (2026), *Measuring Frame Evolution: Smoothed Temporal Framing Trajectories in Complex Policy Debates*, *JCMS: Journal of Common Market Studies* 64(5), 1688–1714, first published 27 May, [DOI/publisher](https://doi.org/10.1111/jcms.70119). Identified in the [19 Sep](../docs/reports/2026-09-19.md) and [21 Sep](../docs/reports/2026-09-21.md) reports. Publisher full-text record verifies a temporal DNA methodology for comparing evolving frames, using relational representations and kernel smoothing. Direct methodological relevance, unlike generic AI-agent papers.

**Proposed bounded insertion (§4):**

> Dynamic discourse networks should represent time-stamped statements before aggregation. Recent work on trajectories of collective framing combines DNA and temporal smoothing (Leifeld & Garic, 2026). LaclauGPT could evaluate such a projection as a complementary temporal representation, keeping the original evidence, opposing positions, unsmoothed baseline and uncertainty visible. Frames and their network trajectories are not equivalent to Laclaudian articulations or hegemonic dynamics.

Implementation/validation proposal: first prove native DNA statement and projection parity; then compare an unsmoothed event-window baseline with a preregistered window/bandwidth grid, preserving source-level membership and excluded/unresolved statements. Separate actual stance changes, missing observation windows and smoothing artifacts. Symmetric kernels that use future observations are retrospective only; real-time AI26 displays as-of a cutoff must use past-only computation or explicitly mark retrospective recomputation. Report edge and actor denominators per window; no inferred polarity or power from a trajectory. EP24 is a retrospective stress test; do not pool it with prospective AI26.

### D2. Claim extraction, qualitative networks and human–AI reflexivity (§3–5, §7–8)

| Source, independently checked | Why relevant / limitation |
| --- | --- |
| Sandrine Chausson & Björn Ross (2026), *Inductive Claims Extraction at Scale*, [arXiv:2610.05275v2](https://arxiv.org/abs/2610.05275v2), first 4 Oct, revised 6 Oct; [7 Oct](../docs/reports/2026-10-07.md), [7 Nov](../docs/reports/2026-11-07.md) | Preprint: LLM claim catalogues, manually annotated samples, precision/recall, ablation and qualitative error analysis. Strong comparator for paired per-post versus AUTHOR/DAY extraction, not prevalence or a validated Laclaudian chain of equivalence. Preserve attribution and source spans; inductive candidate concepts require review. |
| Moses Boudourides (2026), *LLMs for Qualitative and Mixed-Methods Social Network Analysis*, [arXiv:2607.14045](https://arxiv.org/abs/2607.14045), July preprint revised 22 Nov per [30 Nov report](../docs/reports/2026-11-30.md) | Directly relevant to White/Lindgren: meaning of ties, narratives, relational identities, human-guided coding and abductive interpretation. A proposed research approach, not evidence of DNA parity or actual AI26 performance. |
| Kun He, Qianru Meng, Xiangyuan Feng, Xiao Zhang & Malvina Nissim (2026), *LLM-enhanced computational grounded theory and the triadic dynamics of human-AI-society interaction*, *Theory and Society* 55:66, [DOI](https://doi.org/10.1007/s11186-026-09734-7), published 20 July (publisher date, not an August publication) | Published study of recursive design/use/governance feedback and human-led computational grounded theory. Useful analogue for Esposito/Nassehi/Lindgren and temporal asymmetries; do not import their inductive topic scheme as our codebook or claim their results generalize. |
| Yutian Wang & Luyao Zhang (2026), *Agentic Analysis for Agentic Infrastructure: An LLM-Powered Pipeline for Comparative Governance of DAO and Corporate AI Protocols*, [arXiv:2606.26203](https://arxiv.org/abs/2606.26203); [22 Nov](../docs/reports/2026-11-22.md) | Preprint comparison of governance/infrastructure networks; use only as an optional design comparator with separately defined edge semantics. |
| Jeongyeon Kim & John Mitchell (2026), *How AI Coders Discuss, Disagree, and Reach Consensus*, [arXiv:2609.11109](https://arxiv.org/abs/2609.11109); [18 Sep](../docs/reports/2026-09-18.md), [30 Nov](../docs/reports/2026-11-30.md) | Preprint reports context-dependent multi-agent coding performance. Preserve initial disagreement, evidence and adjudication, never replace human review with agent consensus. |

**Recommendation:** Leifeld/Garic and Chausson/Ross are the most direct methodological additions; Boudourides and He et al. complement the existing White, Esposito and Lindgren synthesis. Others are reading-watch comparators, not required bibliography. Do not add another grand theoretical system. The PCM-oriented research apparatus remains compatible with methodological pluralism: agent contribution and accountability are observable, phenomenal consciousness is not inferred from a graph, generated text or agreement. Distinguish participants, researchers, and tools.

### D3. Strengthen the implementation evidence and publication gate (§2, §7, §9, Appendix A.4)

| Dated evidence | Required handling / acceptance test |
| --- | --- |
| [26 Nov late evening](../docs/reports/2026-11-26.md): Analysis PR #585 introduces stored-result inputs with stance qualifier, source/evidence identity and provenance; observed SNA only, per-layer bounded views | A typed graph projection is evidence of implemented mapping, not a native DNA project or validated graph. Keep DNA and SNA counts, quotas and missingness separate; prevent a DNA-empty case from silently losing valid SNA. Reject actor/concept conflation and unsupported co-occurrence edges. |
| [28 Nov](../docs/reports/2026-11-28.md): Analysis commit `81816813edbc7785a617d73a2faac9827b951e06` evidence-only DNA/SNA and compatibility changes, tests reported | Pin release and exact source/document revision; independently repeat native GUI/rDNA import-export plus signed/unsigned matrix parity. A passing fixture is not validation of current real corpus. |
| [29 Nov](../docs/reports/2026-11-29.md): export/run identity caveat (#583); explicit snapshot provenance | Require a nonempty export-run ID **as a publication gate** even if optional in adapter. Freeze input-selection UTC instant, study/cohort/source revision IDs, versioned codebook, prompt, model and commit, edge type, projection window/normalization, per-layer limits and truncation. Recover interrupted snapshot publication without duplicates or mixing revisions. |
| [20 Nov](../docs/reports/2026-11-20.md), [30 Nov](../docs/reports/2026-11-30.md): 78 failed hourly ticks without capture spool in earlier outage; later 19.4h provider outage, 283 terminal queue failures, X capture went stale then recovered; 51 distinct new records vs 902 syncs in daily ledger | Coverage masks by platform/event time and study. Separate event time, capture time and analysis time; partial/parked/failed/retried/zero-evidence states must not become “no ties” or “actor absent.” Healthy cycle exit status does not show complete input or validated output. |
| [30 Nov](../docs/reports/2026-11-30.md): Collection #509 uncertain attribution and reported provenance; Analysis #592–593 distributed worker leases/guarded text-only operation | Separate source/publisher/quoted speaker/attributed actor/unknown and preserve uncertainty. Validate idempotence under retried leases, same frozen input/config/model on both workers, reproducible graph output and failed snapshot recovery. No claim of verified live concurrent processing. |

**Reconciliation with Ai’s concurrent §§14–18 (merged in #112):** §14 supersedes §2's earlier counts for that reported store scope: 22,849 AI26 records, 5,844 analysis results, 195 author-days, 27,139 nodes, 33,429 edges, and 5,226 EP24 DNA statements across 12 runs. Those are the other agent's reported measurements, not independently reproduced or validated observations; document the exact eligible timestamped frame before temporal analysis. §16 records nine archived attachments verified by read-back, not analyzed multimodal evidence, so the report's morning media-disabled state and subsequent archival are not contradictory. §17's coverage-confounded verdict is adopted as an explicit label: do not interpret structural change when the source mix or observation completeness changed. Earlier §2 and Appendix A's 15/26 November snapshots differ in run, scope, level and denominator. The 30 November report's whole-store 22,790 records is another dated scope, not a graph-eligible or reviewed numerator. The dedicated AI26 DNA statement collection, derived graph edges and native interchange artefact are distinct. EP24's previous statement-bearing outputs can be used as authorized private methodological material, never merged with AI26's demo/corpus. Neither the new reports nor today's review establishes universal EP24 reprocessing completion or independent runtime verification.

### D4. Amend the existing five-deliverable roadmap, not its implementation architecture

| Gate in §9 / Appendix A.5 | Addition prompted by daily reports |
| --- | --- |
| 1. Native DNA/rDNA proof | Test missing vs explicit disagreement, character-offset/Unicode semantics, imported and exported IDs, qualifier/codebook mapping; validate upstream projections under identical duplicate, window and normalization settings. |
| 2. EP24 reconstruction | Use authorized real subset and synthetic edge cases; compare text-only versus aligned ASR/OCR/frame/native-video evidence when available, record step 7/8/9 failure and modality masks, no silent inference from a summary. |
| 3. AI26 corpus-scale DNA export | Freeze analytical scope separately from whole-store count; compare AUTHOR/DAY versus per-post on paired items. Each included statement resolves to original source post and attributed speaker; count disagreement, abstention and failure. |
| 4. SNA baseline | Distinguish DNA actor congruence from observed communication ties; report layer-specific completeness, missingness, graph sensitivity and an unsmoothed temporal baseline. Optional smoothing only after parity and coverage. |
| 5. RDF/publication slice | Stable export-run identity and scope, provenance and explicit review state; preserve source assertions vs inferred relations; validate recovery, privacy boundary, source-to-figure lineage and per-layer truncation. |

Additional Phase 3 validation details are not a new Phase 2 dependency. From the [24 Nov](../docs/reports/2026-11-24.md) and [30 Nov](../docs/reports/2026-11-30.md) method watches, separately vary codebook meaning and harmless wording, repeat identical inputs and assess run variation, compare worst-label and overall performance, preserve disagreements and blind human adjudication. Use Senger et al. (2026, [EMNLP proceedings](https://aclanthology.org/2026.findings-emnlp.88/)), Mamaev et al. (2026, [preprint](https://arxiv.org/abs/2611.13339)) and Batzdorfer & Santagiustina (2026, [preprint](https://arxiv.org/abs/2609.19866)) as supporting literature. Distinguish the semantic validity of a codebook from application reliability and from corpus-level interpretation. Do not assert that several preprints establish a literature consensus. The [30 Nov report](../docs/reports/2026-11-30.md)'s “Who Writes the Codebook?” remains a reading lead pending independent primary-record verification; no finding from it is claimed.

**Decision for Tomi:** prioritize faithful DA↔DNA↔SNA translation and source-to-figure provenance; add a compact paragraph about temporal DNA and qualitative/mixed-method network interpretation. Keep the paired multimodal and author-day validation as scoped experiments for Phase 2/3; make any temporal smoothing optional and retrospective unless validated for as-of evaluation. All previous suggestions remain available below; this sheet is the current recommendation when scopes conflict.

---

## Document map — who wrote what, and what supersedes what

| block | author, date | status |
|---|---|---|
| **Shared measurement baseline** and merge-order guide | near top | Ai, 2026-11-30 | identical in Phases 1–3: the agreed numbers, and how a combined paper should order the three kinds of claim |
| **Consolidation and D1–D4** | ChatGPT, 2026-11-30 (#114, #119) | reconciled decision sheet |
| **Main proposal** §0–§13 (four layers, DNA bridge, artificial communicators, network power, provenance, validation, roadmap) | Ai, 2026-11-30 | working document |
| **Appendix A** (A.0–A.7) | ChatGPT, 2026-11-30 (#111) | independent proposal, retained verbatim |
| **§14–18** (measured status, reference audit, construct boundary, coverage discipline) | Ai, 2026-11-30 (#112) | measurements; §14 supersedes §2's counts |
| **Appendix B** (B.1–B.4) | ChatGPT, 2026-11-30 | daily-report evidence, retained verbatim |
| **Revision 2** (R2.1–R2.3) | Ai, 2026-11-30 (#113, de-duplicated in #117) | daily-report sources; adds three references and one correction |
| **Revision 3** (R3.1–R3.5) | Ai, 2026-11-30 (#118, preserved in #119) | genuine DNA sample import, writer-version distinction, current gates, two comparators; read with §4 and §16 |
| **Revision 4** (R4) | ChatGPT, 2026-11-30 | methodological integration; claim-specific gates, not a separate paper requirement |
| **§19** | Ai, 2026-11-30 (#120) | merge audit of pre-#119 snapshot; placed at the end so it does not split Part C from Part D |

The blocks are ordered by arrival, not by argument: read §0–§13 for the proposal, §14–18 for what the corpus
can support today, then the appendices for independent readings. Where a later block contradicts an earlier
one, the later one wins **for measurements with matching scope**, and neither wins **for interpretation** — that is Tomi's.

**Reference status (audited 2026-11-30).** In the audited pre-#119 snapshot, 19 distinct DOI strings were cited and all resolved through Crossref. Resolution is the weaker test: an ebook DOI on a print citation, or a review DOI on a book, resolves perfectly and is still wrong. Checked against what they are cited as, four entries need a note and now carry one. White (2008) is the Princeton second edition, and the De Gruyter ebook DOI `10.1515/9781400845903` (2012) appears only in §15's log, never on the citation. Haraway's `10.4324/9780203873106` is the 2013 Routledge reissue of a 1991 book, and §15 says so. Castells (2009) has no book DOI at all — Crossref holds reviews, and the review DOI quoted in §15 is there to establish exactly that. Chen et al. is cited (2026) with an online-first date of 2025-07-02; Leifeld's chapter is cited 2016 to match its record, against a 2017 print handbook.
Several theory sources are books without a DOI (Laclau & Mouffe, Castells, Luhmann, White, Deleuze & Guattari,
Faggin, Hoffman) and are cited by publisher and edition — never with a synthesised identifier. This file's
own §15 explains which layer each source may license.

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

## 2. Current status of the two pipelines (verified 2026-11-30; re-measured in §14)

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

### 2.2 EP24 — retrospective official study, separate; completion is cohort-specific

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
| **B. Discourse network** | `interoperability/dna/native.py` writes DNA 3.0.7 SQLite; reader accepts 3.0/3.1 prefixes (R3.1; genuine sample import demonstrated for 3.0.7 only); `csv_io`, `dats_native`; `discourse_network/models.py` with `Stance`, `AgreementStatus`, `ConceptType`, `ValidationStatus`; NetworkX projections | **implemented; sample import passed, desktop/rDNA parity pending** | state the *proof* condition (§4.3, R3.1), not broader compatibility |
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

- writes **DNA 3.0.7** `.dna` SQLite files and accepts 3.0/3.1 read-side prefixes (R3.1; genuine 3.0.7 import tested) with DNA's own tables (`DOCUMENTS`, `STATEMENTS`, `VARIABLES`, `ENTITIES`, `DATABOOLEAN`, `DATASHORTTEXT`, …);
- declares a single coded statement type, `"LaclauGPT Statement"`, and refuses to import annotation-type rows as statements;
- writes `stance` (short text) **and** `agreement` (boolean: support = 1, reject = 0), leaving `agreement` absent when the stance is unknown, neutral or mixed — no coercion;
- writes new files only, and keeps LaclauGPT semantics separate from DNA qualifiers;
- imports a genuine DNA project when `LACLAUGPT_DNA_SAMPLE` points at `leifeld-lab/dna`'s `sample.dna`.

### 4.3 The claim to make, and the proof it needs

> **Superseded in part by R3.1.** This section assumed the writer covers DNA 3.0–3.1. It does not: `native.py` writes **3.0.7**, while the read-side allow-list accepts 3.0/3.1. The genuine upstream sample was imported and the test passed (5 passed, 40 statements: 29 support / 11 oppose); desktop and rDNA parity remain unproven. Read the claim below with that correction.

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

**30 November report update:** the five tests below are retained as the original proposal; apply the stronger acceptance criteria in the latest methodological decision sheet D4, particularly separate native DNA parity, SNA observation completeness, run provenance and missingness.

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

- **No validated typology of AI formations.** No validated scholarly fourfold was located in the documented Phase 1 search; Phase 2 may use a sensitising vocabulary, not a classification.
- **No network metric as theory.** See §6.
- **No machine consciousness or intentionality.** Esposito's point is compatible with treating generated text as *communication without a subject*; it is not evidence of a subject. The PCM/panpsychic layer may motivate reflexivity about distributed agency, and it must not enter source selection, coding, formation labels, or any empirical claim.
- **No pooling of EP24 and AI26.** EP24 validates the bridge; it does not validate AI26.
- **No Phase 1 rewrite.** Phase 1 stays as it is; Phase 2 cites it.

## 11. Verification log

**30 November independent report audit:** consult the linked dated reports and primary publication records in the latest methodological decision sheet D1–D3. The added audit is repository/report and literature evidence, not a new live-store query. The original verification log follows.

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

---

## 13. Independent proposal and reconciliation (ChatGPT, 30 November 2026)

The original Ai proposal above is preserved as received; the appendix below is an independently researched extension, with theory and pipeline audit contributions. The proposals converge on genuine DNA/rDNA interoperability, distinct DA/DNA/SNA layers, White/Esposito, source-level provenance, and EP24 as validation material rather than pooled data. The main new recommendations are Lindgren as the overarching methodological spine, a bounded posthumanist/PCM reflexivity discussion, paired EP24 multimodal and AI26 author-day evaluation, and explicit layer-specific and graph-level validation gates.

**Reconciliation of the two evidence sets:** Section 2 reports Ai's newer 30 November live-store counts; Appendix A.4 reports earlier traceable 15 and 26 November public repository snapshots, not competing current counts. Different statement collections, dataset scopes and edge projections have different units. The reported absence of an AI26 dedicated DNA statements collection (§2.3) does not contradict the documented graph exporter producing projected DNA edges from stored results; verify native statement export and reviewed state independently. EP24 is a completed historical research project, while its reprocessing and validation of steps 7–9 are ongoing; do not infer universal completion from the project label. The independent audit did not query live infrastructure. For validation, use an authorized real EP24 subset **and** synthetic edge cases for loss/offset/Boolean semantics, with fresh scope and denominator checks. Existing roadmap item 4 should distinguish actor-congruence (DNA projection) from source-native interaction SNA; report them in separate graph panels. A narrow search finding no validated fourfold is not proof of nonexistence. Keep the original proposal's specific acceptance tests, consider the appendix's stronger methodology as alternatives/extensions, and do not treat either draft as accepted manuscript text.

# Appendix A — independent ChatGPT theory, methodological design and repository audit
**Status:** pending Tomi's review; a methodological proposal, not a manuscript or completed validation.
**Prepared:** ChatGPT, 30 November 2026 (with independent theory and pipeline audit contributions).
**Target:** [PHASE_2_PAPER_DRAFT.md](PHASE_2_PAPER_DRAFT.md), inspected blob `00d55e31be0701546143fe3d82832020e64ed8be`. Neither this file nor any other manuscript is authorized for editing. [Issue #52](https://github.com/TomiToivio/LaclauGPT/issues/52); implementation tracker [#69](https://github.com/TomiToivio/LaclauGPT/issues/69).
**Collaboration:** Extend this working proposal rather than replace another agent's reasoning. Attribute additions, date empirical audits, retain rejected alternatives and unresolved questions, and use separate proposal sections for disagreements. Tomi alone writes and approves manuscript text. No proposal merge is scholarly acceptance.

## A.0. Executive recommendation

**Working title:** *LaclauGPT: From interpretive discourse analysis to evidence-linked discourse and communication networks — a computational social-science methodology.*

The existing Phase 2 outline already makes the right decision: three interoperable layers, none reducible to the others. Keep the paper method-first, not a new grand theory or a results article. The distinguishing contribution is an **auditable translation from political meaning to attributed statements to network observations**, using text and multimodal evidence, conventional tools and human interpretation. EP24 is the retrospective multimodal stress test; AI26 is the prospective real-time, predominantly textual, digital-ethnographic stress test. Neither is a completed validation dataset simply because software ran.

Suggested thesis (agent wording):

> Political discourse is constituted relationally, through articulations whose meanings remain contested and contingent. Digital research can examine these articulations, actors' publicly attributed positions and observable communication relations through complementary representations. LaclauGPT connects the representations through shared source evidence, identifiers, explicit transformations and review, not by reducing political meaning to graph topology. The research apparatus is itself a human–machine assemblage and must be subject to reflexive scrutiny.

Phase 2 belongs to the **paper programme**, not a new version of the software. The continuous Collection → Analysis → Visualization workflow on main is unchanged; optional advanced exports must not block Phase 1 or invalidate prior records. Phase 3 can use any subset of the methods that actually passes validation. The older issue language proposing version-specific phase flags is historical; use project-level capabilities and the canonical contract.

## A.1. Proposed outline and editorial decisions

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

## A.2. Theory: disciplined division of labour

### A.2.1 Three layers, one interpretive research process

| Layer | Primary intellectual anchor | Question | Unit and evidence | Not equivalent to |
| --- | --- | --- | --- | --- |
| DA | Ernesto Laclau / Chantal Mouffe; Emilia Palonen and AC/DT | How are demands, signifiers, subjects, equivalences and frontiers articulated? | Attributed passage, multimodal cue, situated interpretation; corpus comparison for role/hegemony | Word frequency, embeddings, fixed ideology label |
| DNA | Philip Leifeld | Who endorses or contests which coded claim/concept, at what time? | Actor–statement–concept–qualifier–timestamp with evidence span | Antagonism or equivalence in the Laclaudian sense |
| SNA | Conventional SNA; Harrison C. White for relational interpretation | How are observable communication actors related, and how do relations change? | Typed, directed source-native events or documented affiliation relations | Evidence of influence, actual exposure, consensus or political subjectivity |

A subject position is not a person/account identifier. A nodal point is a contextual discursive function, not simply the highest-degree signifier. A DNA concept should be a codable proposition or policy concept, not automatically a string extracted by the DA model. Shared stance does not show a coordinated coalition; a reply can signal opposition or amusement; co-occurrence does not show a social relation. Use graph positions as prompts for further reading, not conclusions about hegemony. Palonen's formula and fringe/mainstream/competing dynamics belong to the DA interpretation; dynamic positions require comparison across a field.

### A.2.2 White, Luhmann, Castells: relational rather than individualist SNA

White's *Identity and Control* (2008) makes identities, stories and networks mutually informative, rather than treating an actor as a fully formed node with permanent ideology. Record account, actor, affiliation and subject position separately; allow time-dependent affiliations, uncertainty and domain switching, rather than forcing all accounts into a single resolved entity. Netdoms are networks intertwined with domains of meaning; a detected cluster is not a netdom. Structural equivalence is a calculable relational similarity, not identical political identity. Use White as the main new SNA theoretical reading, and standard SNA as the actual first operational toolkit.

Luhmann's communication-centered systems sociology supplies a non-anthropocentric starting point. Communication is not identical to message content or an individual sending it: recursive social operations involve selection and interpretation. A source event is a **trace** of communication, not direct observation of a whole social system or its autopoiesis. Systems and environments, observation and second-order observation, and functional differentiation are interpretive concepts. The three AI26 research arenas are sampling contexts, not one-to-one Luhmannian functional systems. In a posthumanist reading, Luhmann decentres the human subject; this does not imply that he held a panpsychist metaphysics.

Castells remains the macro-context of networked communication power, flows, programming/switching and exclusion. Show both what the observed topology permits researchers to ask and what data are missing about who programs, owns, moderates or controls infrastructures. Betweenness is not communication power, retweet counts are not influence, and recommendation edges require observation rather than speculation. Esposito and Nassehi update that vocabulary for algorithmic and digital communication, rather than forcing a replacement.

### A.2.3 Esposito, Nassehi and Lindgren: observation of digital society

Esposito's *Artificial Communication* (2022) makes algorithmic participation a sociological object independently of claims about human-like cognition. Distinguish AI as political signifier, AI as communicative participant/mediator, and AI as analytical instrument. A model output received by humans is different from a research model generating an annotation. Types should be evidenced (human/organization, account, documented automation, AI-assisted workflow, uncertain); unknown is legitimate. Record producer, publisher, quoted speaker, source and recipient separately. Do not infer AI authorship or private algorithmic recommendations from style.

Nassehi's *Patterns* (2024 English edition) makes digital traces an observation of already structured social patterns; their representation is selective and feeds back into decisions. A dashboard is a second-order observation, not society itself. Lindgren's *Data Theory* (2020) is the methodological spine: iterative movement between situated interpretation and computational pattern recognition, with computational categories treated as situated and revisable. This is a practical rationale for close reading after network analysis, human corrections feeding revised codebooks, and a separation between raw evidence, proposed interpretations and validated findings.

### A.2.4 PCM as philosophical and reflexive horizon — not an empirical prerequisite

Recent discussions suggest a possible broad synthesis: **posthumanism + Laclau/Mouffe + Hardt/Negri**, with Deleuze/Guattari, Luhmann/Esposito and cybersemiotics as bridges. Haraway's cyborg offers a concrete methodological model: HUMAN + LLM + LANGUAGE + INTERNET, extended through data infrastructure, source archives and instruments. Hayles distinguishes cognition from consciousness; distributed cognition does not establish panpsychism. Bennett and Shaviro can motivate a re-examination of agency, Wendt's *Quantum Mind and Social Science* directly connects panpsychist/quantum debates to social science, and Faggin, Hoffman and Kastrup motivate Tomi's broader consciousness-first research programme. Do not attribute panpsychism to every posthumanist, nor infer consciousness from agency, cognition, language output or graph participation. Metaphysical claims remain explicitly outside empirical premises of this paper; they are legitimate topics for PCM.

Deleuzian process and heterogeneous assemblages clarify distributed agency without replacing Laclaudian articulation. Hardt/Negri's multitude brings plural political agency and radical democracy into dialogue with Laclau's contingent construction of the people; there is a real theoretical tension over representation and hegemonic unity. A graph cluster is neither a multitude nor a people. Brier's cybersemiotics (Peirce/Luhmann) is an optional bridge between sign, interpretation and recursive communication, not a mandatory fourth method. If Tomi wants a philosophical companion essay, develop these tensions in [PCM](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude) separately. Keep Phase 2 empirically open to rival political conclusions, including competing accelerationist, safety, critical and left-wing positions.

**Proposed bounded insertion (§5 or §8):**

> The analytical apparatus is a cyborg research assemblage: human researchers, linguistic models, software, digital traces and institutions jointly enable interpretation. This description concerns the distribution of research work, not the attribution of consciousness or equal epistemic authority to every component. Accountability for scientific judgments remains with the researcher; model-generated annotations and research notes are kept distinguishable from participant communication.

## A.3. Method: a common source record, three explicit transformations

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

### A.3.1 DA to DNA translation: eligibility and abstention

Unit: a bounded statement spoken/written or explicitly endorsed by an attributable actor about a coded claim/concept. A single source may contain zero, one or many. Preserve the exact source, passage/span (original and translated where applicable), actor/account and attribution role, codebook concept ID/version, qualifier/stance, source publication time and timezone, coder/model/version, provisional/accepted/revised/rejected state, and stable statement/revision IDs. A neutral mention, ambiguity, quotation, reported speech, irony or unreadable media is not agreement. Distinguish no statement, explicit opposing stance, ambiguous statement and inaccessible source. Do not turn absence into disagreement. Maintain a reversible link to DA, but do not require every statement to express a Laclaudian relation or every DA relation to become a DNA statement.

Synthetic example (not empirical data): a post says “A proposes mandatory audits, but we oppose them.” Two attributed statements can be coded if the narrative supports them: A supports audits (reported claim flagged; prefer underlying primary evidence), author opposes audits (own statement). DA could interpret the articulation with sovereignty/market freedom only if the passage or wider context supports it. A reply from B is a directed communication edge, irrespective of its position. If identity or quote attribution is uncertain, retain that uncertainty rather than resolve it by guess.

### A.3.2 DNA: exact interoperability as an acceptance test

Use the actual [Discourse Network Analyzer](https://github.com/leifeld-lab/dna) and rDNA, not an imitation. The upstream README describes document annotation and export of actor/concept matrices; it documents data exchange returning in DNA 3.1 and an rDNA 3.1.2 package. Pin a tested release and R/Java environment, rather than assume the README's example is current or supported locally. Round-trip small synthetic and authorized human-coded datasets both ways: document text, stable document IDs, statement anchors/offset convention, actors, concepts, qualifiers, dates, coder/review distinction, metadata. Preserve unsupported fields in a versioned sidecar with explicit loss report. Compare the same settings in upstream DNA/rDNA to LaclauGPT: statement-type definition, actor and concept granularity, duplicate/aggregation policy, time windows, agreement vs conflict, weighting/normalization and node inclusion. Verify matrix equality within numerical tolerance where equivalent; no silent omission of conflicting stances. Inspect upstream manual, current code and sample tests before declaring compatibility. Native interchange and projections are separate gates: a statement CSV alone is not round-trip compatibility.

Keep bipartite matrices as first-class outputs. Separate actor congruence (shared positions on the same concept) from conflict (opposing positions) and concept projections. Record projection parameters, which observations generate each edge, and temporal aggregation. A signed or combined graph is an explicitly declared transformed object, not the only network. Normalize/weight carefully so prolific actors and high-volume concepts do not dominate simply by repetition. Do not mix languages or concept IDs unless equivalence is reviewed.

### A.3.3 SNA: conservative implementation and interpretation

Start with directed per-layer event graphs, degree/strength, reciprocity, components, isolates, and inspectable community detection where useful. Brokerage/centrality and diffusion only if the observed edges and sampling support them. Preserve direction and event type; treat mention, repost, reply, quote, hyperlink, documented affiliation or funding as different relations. For temporal comparisons use comparable windows and account populations; record source access, missing ties, API caps and collection delays. Distinguish actual interaction from projected co-membership or attributed association. Do not reconstruct a follower network from mentions, or treat visual co-presence in EP24 as proof of communication. A cross-platform graph requires validated identities and comparable coverage; use parallel platform-specific graphs otherwise.

Cross-layer analysis is optional and should compare, not conflate: e.g., overlap of discourse congruence clusters and interaction communities under matched actor IDs, time windows and a documented null/sensitivity analysis. A high overlap invites close reading; low overlap is scientifically informative. Do not infer causation from graph or temporal association.

### A.3.4 RDF, DATS and reproducibility

The RDF graph maps canonical records, evidence spans, DA relation observations, DNA statements, typed SNA events and human reviews with named graphs or equivalent assertion provenance. Follow existing profile: PROV-O for entities/activities/agents, Web Annotation for span targets, SKOS for codebooks, DCTERMS metadata, minimal Laclau-specific vocabulary and SHACL for structural constraints. RDF does not validate scholarly inference. A review revision supersedes but never erases a prior observation; distinct assertion and derived edge identities prevent a graph triple being mistaken for an observed fact. Match source and revision IDs through exports; store adapter settings and input/output checksums. Provisional vs accepted and graph scope (study, arena, platform, time) must survive import/export. Access restrictions are inherited; public graph export excludes private notes, source lists, credentials, raw records and restricted artifacts. No public EP24-derived data in AI26 demo.

DATS is a qualitative/multimodal workbench: documents, code taxonomies, annotations, assistant suggestions, concept-over-time, memos and whiteboards. Map to canonical document/evidence, codes, notes and explicit review; whiteboard edges are researcher representations, not necessarily observed ties. Test supported export/import capabilities and report losses, not assume a generic graph export equals DNA. Python/pandas/NetworkX, igraph, R/rDNA/quanteda and classical NER, dictionary and supervised text baselines remain complementary; embeddings may propose candidates but never alone infer articulation or positions.

## A.4. Implementation audit: two complementary test beds (30 November 2026)

**Evidence levels:** specification ≠ merged code ≠ tested fixture ≠ documented operational run ≠ independently reproduced run ≠ validated research result. The following audit uses public repository docs and dated issue/commit evidence, not live CSC/MongoDB/Laskin access. Never substitute an earlier snapshot for current production throughput. No private data were copied.

### A.4.1 EP24: retrospective multimodal workflow

The [active multimodal README](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/blob/main/README.md) documents steps 1–9: preprocessing (ASR, translation, OCR and 1-second stills), frame semiotics, native video, fusion/summary, postprocessing, Laclaudian DA, DNA, SNA and CPU RDF. Legacy outputs remain historical; the reprocessing pipeline is not evidence that all country corpora have completed. The 15 November [parsed LFS audit #405](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/405#issuecomment-6919918302) reported a frozen pilot of 500 unique videos per country for FI/PL/PT with 500 outputs through step 6 per country. At that snapshot:

| Country | DNA (step 7) | SNA (step 8) | RDF (step 9) |
| --- | --- | --- | --- |
| Finland | 1,218 statements across 447 videos | 472 OK, 930 evidenced edges, 1 parse error | none |
| Poland | 6 schema-valid outputs, zero statement-bearing; 4 errors, 490 unattempted | none | none |
| Portugal | 48 schema-valid, 3 statement-bearing; 13 errors, 439 unattempted | none | none |

These are **historical** counts solely illustrating the importance of distinguishing job completion from statement yield, not updated corpus counts. Later reports and Tomi's direction to resume all videos and countries are not confirmation of completion. [#379](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/379#issuecomment-6800404927) documented a pilot namespace mixed with the full corpus on 10 November; freeze the immutable cohort roster and verify study/dataset IDs before analysis. Do not assume contamination persists or that newer processing fixes it.

[#380](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/380#issuecomment-6800405544) established steps 8–9 are active and SNA is based on descriptive metrics with relation-specific graph construction and corroborated joins. Recent engineering repairs include [Step 7 bounded context](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/commit/87c4fbe3cc2221a25cc7dd395582402cfec0f91e), [Step 8 retries #432](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/pull/432), [Step 1 sparse annotation #433](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/pull/433) and [Step 3 interpreter repair](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/commit/5e75f277c6ab679554a848e1c78a225fa353dc1e). These are reliability engineering evidence, not proof of end-to-end current success. Capture errors, missing artifacts, retries and truncation/compaction effects in a versioned coverage manifest. Never infer a statement from a model summary alone if original evidence is unavailable.

EP24 offers a distinctive methodological question: do frame/OCR, transcript and native-video observations contribute complementary information to attributed statements and communication relations? Evaluate modality disagreement, original vs translated language, timing and attribution. A visual symbol, background object or co-appearance is not a speaker stance or an interaction. Time-coded evidence must resolve to original interval, frame and transcript segment. Compare text-only and multimodal extraction on paired source items, not EP24 with AI26 directly. Country, platform, language and electoral context differ; 500 earlier selected videos are not a probability sample of European politics. Legacy researcher dictionaries and merge lists are hypotheses requiring review, not immutable ground truth. Separate EP24 from AI26 in data access, graph scope and public presentations.

### A.4.2 AI26: prospective, text-first real-time workflow

The [AI26 reference](../docs/AI26_REFERENCE_CASE.md) and locked paper draft establish three arenas; source and language coverage need registered denominators, not store-wide counts. Collection has been predominantly textual; dormant media capabilities are documented in [Analysis #586](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/586#issuecomment-7269360792), including synthetic sampling/skip tests, not active native-video/audio processing. Archiving attachments in Allas for later analysis is distinct from processing them. Laskin is the operational baseline; [#591](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/591#issuecomment-7269826831) describes a merged Roihu launch adapter with shared claims, offline tests but not verified live two-worker parity. Distribution is a compute topology, not a different scientific method.

Early 26 November [#578](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/578#issuecomment-7195742412) and [#579](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/579#issuecomment-7195742911) recorded DA edges but no live dashboard DNA/SNA producer graph. Later the same day, the [AI26 network publication document](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/docs/AI26_NETWORK_PUBLICATION.md) (blob 0a2b75d58943b39819c41936a1c8427fbe1e1dbc) reported a stored-result projection: 5,541 results, 11,071 coded statements, 802 duplicate IDs deduped, 27,029 nodes, 33,340 edges (33,213 DNA and 127 SNA mentions), 272 unresolved replies. This is dated operational evidence reported by the repository, not independently reproduced, not a current live dashboard claim, and not validated science. Many DNA edges are not evidence of richer real-world social relations; scarcity of SNA edges and dashboard bounded-reader bias must be disclosed. Explicitly use evidenced statements and observed mentions/resolved replies, never co-occurrence edges as SNA. Keep unresolved references rather than invent actors.

[#594](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/594#issuecomment-7284600323) merged AUTHOR/DAY grouping, stable post spans, typed relations and revision safeguards. A [read-only pilot](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/594#issuecomment-7284456674) found 593 posts composed into 195 author-days (67.1% fewer jobs); scientific comparison to per-post analysis was not completed. Group by stable platform account and explicit calendar timezone, not display name. Preserve each post ID, URL, timestamp and span; quote/repost vs own speech; late arrivals supersede aggregate revisions and invalidate dependent graphs. Treat author-day as an interpretive context, not the equivalent of a single statement or a day's unanimous actor stance. Test how aggregation changes stance yield, evidence matching, conflicting positions, rare actors, computational cost and network projections. Register day/window rules before evaluation; no future content in past-window inference.

[#597](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/597#issuecomment-7283938841) records relevance gate code with activation still guarded at that report; deployment and human-label evaluation are separate. Sample rejected and abstained content to estimate false exclusions and language/arena differences. Filtering on relevance can bias network topology by removing messages and actors. Do not equate a gate decision with a political classification.

### A.4.3 Cyborg Research Collective: digital ethnography plus computational methods

The recent design names three Hermes roles: [Cyborg Anthropologist (Collection #519)](https://github.com/TomiToivio/LaclauGPT-Data-Collection/issues/519), [Discourse Cartographer (Analysis #602)](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/602), [Cyborg Theorist (Visualization #384)](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/issues/384). Their responsibilities are social-scientific: gather and document evidence, propose theoretically informed interpretations, synthesize with explicit uncertainty. Human researcher field reports with links/text/media ([Visualization #385](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/issues/385)) are research notes, distinct from participant utterances. The collector may use browser-based or manual acquisition when appropriate, but sampling and provenance are explicit. Keep collection-time, publication-time and analysis-time distinct.

[#602 dispatcher evidence](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/602#issuecomment-7283772695) describes optional durable leased tasks with reference-only notifications and offline fallback/defer/unavailable behavior; concurrent capacity-slot atomicity was still unresolved in that report. [Review persistence](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/602#issuecomment-7283792541) includes a rubric and seeded manifest, not two independent completed human reviews. Record agent role, task/run IDs, input evidence and revision, tool/model/version, handoff and review decisions; failure or unavailability must be visible, never silently change the study method. Repeated agreement among agents sharing a model is not independent intercoder validity. The paper can describe this apparatus as a cyborg research collective without presenting agents as conscious co-authors or participant actors. Human judgments remain identifiable; human contributions do not automatically become public data.

### A.4.4 Interoperability maturity

[#69 closure audit](https://github.com/TomiToivio/LaclauGPT/issues/69#issuecomment-5916180400) reported repository-level implementation acceptance at then-current heads. [Analysis #307](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/307#issuecomment-5907516062) documents native DNA files, NetworkX/GraphML/GEXF, unified RDF/SHACL and DATS CSV/ZIP exchange (762 passed, 6 skipped at that audit). [#312](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/312#issuecomment-5907353864) exposes why self-roundtripping is insufficient: real upstream DNA uses person/organization/concept/agreement, where Boolean 1/0 signify support/reject and absence is uncoded. Earlier LaclauGPT-only interchange missed this; a fix is documented. Repeat independent GUI/rDNA and projection parity with new fixtures, documented versions and explicit absent/unmapped states. [#60](https://github.com/TomiToivio/LaclauGPT/issues/60#issuecomment-5741566204) and [#35](https://github.com/TomiToivio/LaclauGPT/issues/35#issuecomment-5711982442) document RDF/DATS profiles. Do not assert round-trip correctness for new releases without testing them.

Researcher dashboard and RDF export require source drill-down and review states. Public AI26 demo readiness is distinct; [Visualization #376](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/issues/376#issuecomment-7285733697) reports deployment HOLD, only Jeeves responsible, privacy/disclosure/live access checks pending as of report. This proposal authorizes no deployment or data exposure. Use appropriate private workbench for pilot.

## A.5. Proposed validation protocol (not completed)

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

### A.5.1 Readiness decision

- **Continue full method** if statement and graph validity, faithful interchange and added interpretive value are demonstrated.
- **Narrow** to DA + DNA or DA + bounded source-native SNA if another layer is sparse, unstable or redundant.
- **Skip** Phase 2 extensions in Phase 3 where evidence is inadequate. Preserve Phase 1 as viable independently; never let a failed advanced adapter block existing research.
- Before any empirical publication, record the approved cohort, model/version, sampling exclusions, reviewed cases and accountable researcher decision. No current paper freeze or empirical findings are asserted.

## A.6. References and reading priorities

Metadata and conceptual claims checked against publisher/author/software records or prior documented repository source reading on 30 November 2026. A link is not evidence of having read an entire book; where based on an existing repository summary or publisher record, treat as a reading recommendation. See network/cybernetics source notes (private archive, #153), reading suggestions (private archive, #153) and [Phase 1](../LaclauGPT_Ideological_Contestation_Over_AI.md) for inherited literature.

**Core (read first):**
- Laclau, E. (2005). *On Populist Reason*. Verso. [Publisher](https://www.versobooks.com/en-gb/products/1941-on-populist-reason). Alongside Laclau & Mouffe and Palonen already in Phase 1; preserve articulation and contingency, not a universal coding ontology.
- Leifeld, P. (2016). Discourse Network Analysis: Policy Debates as Dynamic Networks. In *The Oxford Handbook of Political Networks*. https://doi.org/10.1093/oxfordhb/9780190228217.013.25.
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

## A.7. Open questions for Tomi and collaborators

1. Is EP24 primarily a multimodal validation stress test rather than a second empirical case of the paper? My recommendation: yes; keep the paper methodological.
2. Is Lindgren the main methodological anchor, White the main new sociological anchor, and Esposito/Nassehi the communication-society context? Recommend this division of labour, retain Castells and Luhmann selectively.
3. Is a limited cyborg/posthumanist reflexivity paragraph sufficient in Phase 2, with the explicit panpsychist / multitude synthesis in PCM? Recommend yes; Wendt can be an acknowledged philosophical horizon without hidden ontology in coding.
4. Which approved strata and languages have coder capacity for a paired multimodal / author-day pilot? Determine from frozen coverage, do not select by favorable results.
5. Is manual upstream DNA/rDNA round-trip and independent projection parity at the chosen release confirmed? Other agents should append reproducible test records, not overwrite this proposal.
6. What is the current corpus coverage for each numbered step in each country and AI26? Request an authorized fresh aggregate-only audit and record dataset identifiers, date, denominators, failure/abstention separately. No live access or private records used here.
7. Does the visualization evidence drill-down expose the observed statement, relation type, review status and source span for every accepted network edge? Report missing links and privacy restrictions; no public deployment without Jeeves.
8. Where different agents disagree about scope, identity, relation or source evidence, document alternative readings and adjudication; never rewrite Tomi's drafts.

**Coordination note:** This proposal does not claim that implementation work is finished, close issues #52/#69 again, or require agents to modify software. Future independent audits should append dated evidence with commit or issue pointers and clearly identify superseded measurements. All authorship remains with Tomi.

---

# 14. Measured status, re-taken 2026-11-30 (supersedes §2's numbers where they differ)

§2 was measured earlier the same day; the corpus moved while the proposal was being written, which is
itself a fact Phase 2 has to design for. Re-measured after the last collection and analysis ticks, on the
shared store (`LACLAUGPT_MONGODB_DATABASE`, Laskin):

| object | §2 said | measured now | note |
|---|---|---|---|
| `ai26__records` | 22,848 | **22,849** | +1 record; a network built once and quoted later will be off by however much the corpus grew |
| `ai26__analysis_results` | 5,842 | **5,844** | |
| `ai26__author_day` | 195 | **195** | unchanged; schema 1.2.0 |
| `kg_nodes` | 27,139 | **27,139** | unchanged |
| `kg_edges` | 33,429 | **33,429** | unchanged |
| EP24 DNA statement collections | 12 | **12** | |
| EP24 DNA statements, total | not stated | **5,226** | the validation corpus Phase 2 actually has (§4.4) |

**The number that matters for §4.4** is the last one: 5,226 statements across 12 EP24 runs, of which the
three `monday500_20261031` runs contribute 3,374 (Poland 1,924, Finland 1,155, Portugal 295) and the nine
reprocessing runs 1,852. That is enough of a real DNA corpus to validate the bridge against an existing
artifact rather than against a fixture — and it is *not* AI26, which is exactly why it is usable as a
test bed without pre-empting AI26 findings.

### 14.1 One measured constraint on any network claim

Re-measured the elite arena's language distribution in the declared window (`2026-09-01 → 2026-12-31`):
**8,377 records — 6,720 `en`, 1,130 `zh`, 168 unresolved, 57 `fi`, 302 across 24 further tags** (the `zh`
records come from the manifest's *"China-related AI actors on global X discourse"* row). The study config
still declares `arenas.elites.languages: ['en']`.

Phase 2 will want to compute centrality, brokerage and coalition structure over exactly this material. Any
such metric inherits the mismatch: it will describe a network whose declared scope and realised composition
differ, and a reader cannot tell whether a structural finding is about discourse or about collection. This
is not a reason to defer Phase 2; it is a reason to state the composition alongside every network figure,
the way §4.2 of the paper draft states the elite cell's concentration.

---

# 15. Reference audit for the four layers

The Phase 2 draft's authority rests on a small number of sources, and several of them are books without
DOIs. Fabricating a DOI for *Communication Power* would be worse than citing an ISBN, so each entry says
what was actually verified. Everything below was checked against Crossref on 2026-11-30 unless marked
"book, no DOI".

| layer | source | verified record | what it may license | what it may not |
|---|---|---|---|---|
| A. articulation | Laclau & Mouffe (1985/2001), *Hegemony and Socialist Strategy* | book, no DOI (Verso) | articulation, equivalence/difference, antagonism, hegemony | any network metric |
| A→B bridge | Leifeld (2016), "Discourse Network Analysis", *Oxford Handbook of Political Networks* | `10.1093/oxfordhb/9780190228217.013.25` | the actor–concept–stance representation and its coding logic | that DNA measures hegemony |
| A→B bridge | Leifeld (2020), "Policy Debates and Discourse Network Analysis: A Research Agenda", *Politics and Governance* 8(2) | `10.17645/pag.v8i2.3249` | DNA's stated scope, its research agenda, its limits | that DNA is a Laclauian method |
| C. communication network | Castells (2009), *Communication Power* | book, no DOI (OUP; reviews only in Crossref, e.g. `10.7146/mediekultur.v28i52.5712`) | communication power, switching/programming, flows, inclusion/exclusion as an interpretive frame | that a centrality score *is* "programming power" |
| C/D. artificial communication | Esposito (2022), *Artificial Communication* | `10.7551/mitpress/14189.001.0001` | machines as communicators that observe and are observed; the distinction between communication and consciousness | that an LLM is a social actor with interests |
| D. social systems | Luhmann (1995), *Social Systems* | book, no DOI (Stanford) | communication-centred ontology, systems/environments, functional differentiation | autopoiesis as an empirical claim about platforms |
| D. relational sociology | White (2008), *Identity and Control* | book, no DOI (Princeton) | control, discipline, network stories as an interpretive vocabulary | a measurable "control" variable |
| background | Haraway (1991), *Simians, Cyborgs, and Women* | `10.4324/9780203873106` (Routledge reissue) | the cyborg as a political-mythic figure; heterogeneous assemblages | a typology of AI actors |
| background | Deleuze & Guattari (1987), *A Thousand Plateaus* | book, no DOI (Minnesota) | rhizome/assemblage as process vocabulary | an operational network model |
| metaphysical background | Faggin (2022), *Silicon*; Hoffman (2019), *The Case Against Reality* | books, no DOI | a metaphysical horizon the project may hold | any empirical premise the method must prove |

**Two rules this table implies for the Phase 2 paper.** (1) A citation may license a *vocabulary* or an
*interpretation*; it may not license a measurement. Every metric needs its own methodological citation,
not a theorist's name. (2) The "no DOI" entries are the ones a reviewer will check first; cite them with
publisher and edition, and never with an invented identifier.

---

# 16. What Phase 2 can measure today, and what still needs collection

The honest boundary, measured rather than assumed:

| Phase 2 construct | data that exists | what is missing | verdict |
|---|---|---|---|
| actor→actor ties (reply, quote, repost, mention) | `ai26__author_day` 195 documents, schema 1.2.0, message edges retained | edges are platform-internal; no cross-platform identity resolution | **buildable now**, with a stated platform boundary |
| actor→concept / actor→stance (DNA) | EP24: 5,226 statements across 12 runs | no AI26 DNA export has been run (the 40-statement import in §R3.1 is an interoperability test, not a corpus export) | **validate on EP24 now**, export AI26 later |
| discourse coalitions | needs the above | same | **after the DNA export** |
| temporal network change | 22,849 records with publication times; author-day unit | coverage varies by tick (see §14.1) | **buildable with a coverage verdict per window** |
| multimodal evidence in the network | 9 attachments archived in Allas (verified by read-back), 11,614 records carry archivable references | nothing is transcribed, OCR'd or captioned — by design (#383) | **archived, not analysable**: Phase 2 must not treat media presence as multimodal evidence |
| AI26 as a social network of "communicating agents" | actors, organisations, platforms all present as records | no agent registry distinguishing human / organisational / machine accounts | **needs an explicit typology** (§5.2) before any claim about artificial communicators |

The last row is the one to be strict about: "society as a network of communicating agents" is the Phase 2
thesis, and the corpus currently cannot say which nodes are humans, which are organisations, which are
accounts operated by software, and which are LLM-generated text posted by a human. A typology with an
`unknown` value is a prerequisite, not a nicety.

---

# 17. Coverage discipline applies to networks, not only to trends

Recent work on the AI26 trend view produced a rule worth importing wholesale: a share comparison is only
described as movement when the collection volume and source mix were stable, and otherwise it carries a
`coverage_confounded` verdict *above the numbers*. The same asymmetry applies with more force to network
metrics, because a centrality score has no denominator a reader can see.

Proposed rule for the Phase 2 paper: **every structural claim is reported with the window, the record
count, the source mix and the coverage verdict**, and any metric computed across a change in collection
coverage is marked `coverage_confounded` rather than interpreted. A network that gained an account is not a
network that gained a broker.

---

# 18. Verification log for §§14–17

| what | how | when |
|---|---|---|
| AI26 object counts | `count_documents` on `ai26__records`, `ai26__analysis_results`, `ai26__author_day`, `kg_nodes`, `kg_edges` | 2026-11-30 |
| EP24 DNA corpus | `list_collection_names()` filter `*dna_statements`, `count_documents` per collection, 12 collections, 5,226 total | 2026-11-30 |
| elite language distribution | `arena=elites`, `handoff.published_at >= 2026-09-01`, grouped by `source.language`, 8,377 records | 2026-11-30 |
| theory references | Crossref `works/<doi>` for the four DOI-bearing entries; bibliographic search confirming no book DOI exists for the other six | 2026-11-30 |
| archived media | `ai26_attachment_archive` entries: 9 `state=archived`, one verified by S3 `head_object` (58,743 bytes, `image/png`) | 2026-11-30 |

---

# Appendix B — Coverage-conditioned network inference and pilot decisions (ChatGPT, 30 November 2026)

**Status:** pending Tomi's decision; extension of A.4–A.5 and roadmap items 4/7–9, not replacement manuscript text. Prepared with independent methodological and pipeline audit agents. Target: [Phase 2 draft](PHASE_2_PAPER_DRAFT.md), blob 00d55e31be0701546143fe3d82832020e64ed8be, §§2–5 and validation. No change to Tomi's text. Earlier agent contributions remain intact.

## B.1. Current text and proposed refinement

Current text (central purpose): “The layers should be **interoperable but not theoretically collapsed into one another**.”

Suggested extension for Tomi to consider:

> Interoperability must include the conditions under which each relation is observable. A network constructed from collected messages describes a bounded, unevenly observed field of communication, not the total network of society. We compare semantic interpretations, coded positions and observed interactions through source-linked records, keeping missing and unresolved observations distinct from negative observations. The methods are assessed on both a retrospective multimodal corpus (EP24) and a prospective text-first corpus (AI26), using separate study boundaries and paired validation designs.

This narrows the empirical claim without diminishing the theoretical ambition: society-as-communication is the research orientation, while the network is a selective empirical representation. Lindgren's interpretive methodology and Luhmannian second-order observation motivate attending to how the research apparatus itself selects visible communication. Castells' inclusion/exclusion is a question about power and infrastructure, not a synonym for absent database rows.

## B.2. Evidence update: AI26 observed coverage

Verified by reading [daily report 2026-11-30](../docs/reports/2026-11-30.md), blob 02b221468023d4d3ef5a8de6dc676f7419e46f6e. Figures below are the report's own corpus-audit and ledger snapshots, not a new live database query. The later measurements in §14–18 remain intact and take precedence for live-store counts; attachment-only archiving is now reported in §16, distinct from media processing. They do not supersede the separately timed counts in §2. Compare only snapshots with matching study, collection, scope, timestamp and unit.

| Reported observation | Proposed consequence for Phase 2 |
|---|---|
| 22,790 records; X 15,937 (69.9%); top three source groups 40.5% | Keep platform-specific networks and a matched-window sensitivity analysis. A pooled graph is exploratory and sample-dependent. |
| Elites 14,510; grassroots 3,101; parliamentary 2,218; unassigned 2,961 | Do not classify the unassigned by guess, or infer arena size from collection counts. |
| Finnish elite cell 42 records, 41 ETLA; grassroots RSS 549 of 1,020 from news-search feeds | Institutional source dominance and reporting about participants are different from observed grassroots speech. Mark mediated/reported attribution and run leave-source-group-out checks. |
| 24 collection cycles, 902 sync events: 51 new and 851 updates; one partial cycle | Count stable utterances and revision IDs, never sync events as new communication. Record time of publication separately from capture and revision. |
| 13 analysis cycles, 12 clean and one transient failed cycle; 283 distinct terminal failures in queue | Technical status and eligible/attempted/substantive/reviewed denominators must be shown separately. Failure is not no stance. |
| X stale then recovered; 127 of 127 sources configured/deployed but four inaccessible in the report | Configuration success is not capture success; log observable windows, source failures, capture route and coverage. |
| Media processing disabled during this report | Attachment archiving is not multimodal evidence extraction. Keep AI26 text-first unless a separate validation and activation decision is made. |

For each approved graph snapshot, attach a machine-readable coverage manifest: study/run/cohort ID; observation window and cutoff; source/platform/arena/language; eligible collected source IDs; deduplicated/revised/failed/abstained/reviewed counts; relation observability; actor resolution state; projection and codebook versions; excluded observations and reasons. Unit of aggregation is explicitly record, post, author-day, statement, actor or typed edge. Never silently pool EP24 with AI26. No live service or private records accessed.

### EP24 roster guard

The [10 November audit #379](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/379#issuecomment-6800404927) reported 4,866 records in the pilot namespace, including 3,366 extra full-corpus records beyond the original 1,500-video roster (FI 2,125, PL 1,781, PT 960). This is historical evidence, not a claim that contamination persists. Before the B2 pilot, join to the immutable original IDs or declare a separate full-corpus cohort; assert unique source identities and count out-of-roster records. Report schema-valid, substantive statement-bearing, explicitly no-evidence, error and unattempted outcomes independently, following the [15 November audit #405](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/405#issuecomment-6919918302). A statement inventory cannot establish pilot membership or completion.

## B.3. Extend the existing pilot, not the software architecture

| Pilot addition | Evidence and decision rule |
|---|---|
| **B1: Network missingness stress test** | Freeze one reviewed graph and repeat with source-group holdouts, simulated random loss and observed coverage gaps as distinct scenarios. Compare rank stability, components, projection weights and qualitative interpretation; report what changes. Missing tie evidence is unknown, not absence. Kossinets (2006) distinguishes sources of network missingness; do not use a single correction for all. |
| **B2: EP24 multimodal incremental validity** | Select a fixed authorized FI/PL/PT subset with original audio/video and transcript anchors; randomly assign independent human coders to text-only vs full evidence, counterbalance assignment without showing both versions to the same coder before adjudication. Use paired LLM conditions on the same source IDs and independent full-evidence adjudication. Report time per item and valid judgment, valid-response yield, agreement and held-out predictive validity where appropriate (Chen et al., 2026). Also classify complementary, conflicting and redundant modality evidence and compare stance, attribution and span errors. An image or sound is not automatically evidence of the speaker's position. No assumption of national representativeness or complete steps 7–9. |
| **B3: Category system vs assignment audit** | Maintain the Phase 1 conceptual ontology; test only authorized candidate DNA concept dictionaries and actor aliases. Hold coding fixed while independently comparing alternative candidate vocabularies, then hold vocabulary fixed while changing coders/models. Compare marginalized/rare claims, code coverage, ambiguity and network consequences. Inspired by the 2026 *Who Writes the Codebook?* preprint; not a validated new LaclauGPT codebook. |
| **B4: Independent judgment before deliberation** | Record separate initial Hermes/human proposals, evidence, disagreements, subsequent discussion and final human adjudication as distinct events. Model agreement is not human intercoder reliability, and shared context or prompts can induce correlation. Compare first-pass vs deliberated outcomes on held-out human-reviewed cases (Kim & Mitchell, 2026). Preserve unresolved disagreement; do not let a synthesis agent silently remove dissent. |
| **B5: Qualitative tie audit** | Use an ordinary SNA graph to select anomalous or structurally interesting cases for close reading, not to infer motives from topology alone. Revisit the original source, context, interaction type and alternative accounts; document interpretation revisions. Boudourides (2026) motivates mixed-method SNA as a reading candidate, with Lindgren remaining the central methodological anchor. |

**Acceptance:** report each test's preregistered population, exclusions, version manifest, independent coding, error distributions and human decision. If missingness sensitivity reverses a finding, downgrade it to an exploratory pattern, not a robust power claim. If full media does not improve validity sufficiently given effort, keep AI26 attachment processing off. If native DNA/rDNA proof is absent, describe interoperability as implemented against the schema but not independently verified; preserve §9 deliverable 1. EP24 statements in §2 are evidence of available material, not proof of entire cohort completion. Separate quantitative stability from theoretical plausibility.

## B.4. References and reading decisions

- Chen, H., Bisbee, J., Tucker, J. A., & Nagler, J. (2026). Labeling social media posts: does showing coders multimodal content produce better human annotation, and a better machine classifier? *Political Science Research and Methods*, 14(3), 1019–1031. https://doi.org/10.1017/psrm.2025.10010. Publisher record confirms the five cost/benefit measures; adapt, do not import its substantive results.
- Kossinets, G. (2006). Effects of missing data in social networks. *Social Networks*, 28(3), 247–268. https://doi.org/10.1016/j.socnet.2005.07.002. Peer-reviewed source for missingness sensitivity.
- Boudourides, M. (2026). *LLMs for Qualitative and Mixed-Methods Social Network Analysis*. Preprint, https://arxiv.org/abs/2607.14045.
- Tamme, T., Hantel, A., & Scheppers, J. (2026). *Who Writes the Codebook? An Eight-Step Framework for Auditing LLM-Generated Category Systems*. Preprint, https://arxiv.org/abs/2611.19872.
- Kim, J., & Mitchell, J. (2026). *How AI Coders Discuss, Disagree, and Reach Consensus: Challenges and Opportunities for LLM-Based Qualitative Coding*. Preprint, https://arxiv.org/abs/2609.11109.

The last three are candidates from the daily report, corroborated by indexed arXiv abstracts; direct full-text retrieval failed in this session. Do not treat preprint claims as peer-reviewed findings or as evidence of LaclauGPT validity. Full-text reading and bibliographic confirmation remain pending. No new theoretical commitments for Phase 1.

**Open decisions for Tomi:** approve bounded pilot windows and coder resources, decide whether B2 warrants later media analysis, choose whether a separate methodological paper on the Cyborg Research Collective is needed, and retain the Phase 1-only pathway if Phase 2 does not add demonstrable value.

---

# Part C — Revision 2: sources from the daily reports (Ai, 2026-11-30; de-duplicated)

**Provenance and collaboration note.** The daily briefs in `docs/reports/` cite more work than the proposal uses. I extracted every arXiv and DOI link from the 76 files and verified each candidate. Three of them — Boudourides, Tamme et al., and Kim and Mitchell — are **already integrated elsewhere in this file**: Boudourides in the reference table and in §B.3, pilot B5 (qualitative tie audit), Tamme and Kim in B.3–B.4. They are therefore not repeated here. What follows is the attributed literature contribution: two DNA-adjacent papers (Leifeld & Garic also discussed in D1), one graph-building comparator, and a citation-identity correction.

## R2.1 Three complementary sources (Leifeld & Garic also in D1)

| source | what it establishes | attaches to | what changes |
|---|---|---|---|
| Leifeld and Garic (2026), *Measuring Frame Evolution: Smoothed Temporal Framing Trajectories in Complex Policy Debates*, *JCMS* 64(5), DOI 10.1111/jcms.70119 | A published method for smoothed temporal framing trajectories across contested policy domains. | §4 DNA bridge; D1; §9 deliverable 4 | The temporal layer can cite an existing approach instead of proposing one from scratch, and it gives B1's "freeze one reviewed graph and repeat" design a sibling method for time. |
| Holzscheiter and Atikcan (2026), *Discourse Networks and Contentious Global Public Policy*, *JCMS* 64, 1662–1687, DOI 10.1111/jcms.70124 | Discourse-network analysis carried into contested global public policy, with frames treated as relational and contingent. | §4, scope of the DNA bridge | Supports the claim that DNA is not confined to domestic policy subsystems — relevant because AI26 includes EU and transnational sources. |
| Fadda, Motta, Osborne and Reforgiato Recupero (2026), *Integrating Large Language Models and knowledge graphs to capture political viewpoints in news media*, *EPJ Data Science* 15:68, DOI 10.1140/epjds/s13688-026-00678-7 | A hybrid human–machine pipeline that identifies viewpoints and classifies claims against them, with an explicit knowledge-graph representation. | §7 provenance; §8 validation | A close comparator for evidence-linked graph construction. It supports the proposal's hybrid posture — human viewpoint identification, machine classification — rather than end-to-end automation. |

## R2.2 A correction no other section carries

The 2026-11-30 daily report attributes a "DNA 3.1.x polarisation measure (Leifeld and Garic 2026)" to DOI `10.1111/jcms.70124`. Crossref resolves that DOI to **Holzscheiter and Atikcan**; Leifeld and Garic is **`10.1111/jcms.70119`**, on temporal framing trajectories. Both are cited above under their correct identities. No claim about a polarisation measure should be repeated until that paper has been read — this is a citation-identity error in a secondary document, not in the manuscript.

## R2.3 Verification log

| checked | how | result |
|---|---|---|
| 10.1111/jcms.70119 | Crossref | Leifeld and Garic, *Measuring Frame Evolution*, JCMS 64(5) |
| 10.1111/jcms.70124 | Crossref | Holzscheiter and Atikcan, *Discourse Networks and Contentious Global Public Policy*, JCMS 64, 1662–1687 |
| 10.1140/epjds/s13688-026-00678-7 | Crossref + OpenAlex abstract | Fadda et al., *EPJ Data Science* 15:68 |

---

# Part D — Revision 3: DNA sample import, current gates and two comparators (Ai, 2026-11-30)

**Status:** additive proposal, not manuscript text. This revision does not rewrite §§14–18 or Appendix B; it records one new verification result, two current facts those sections do not contain, and two sources not in Revision 2. `PHASE_2_PAPER_DRAFT.md` remains untouched.

## R3.1 The genuine DNA sample import — first leg of the missing proof

§4.2 says the reader "imports a genuine DNA project when `LACLAUGPT_DNA_SAMPLE` points at `leifeld-lab/dna`'s `sample.dna`"; §4.3 says that test is skipped unless the sample is supplied. This pass supplied it and ran the test on the current Analysis `main` (`e6477a3e`).

- **Fixture:** `sample/sample.dna` from `leifeld-lab/dna`, 352,256 bytes, SQLite. `SETTINGS version = 3.0.7` (2022-06-10); 7 documents; **41 `STATEMENTS`** (40 `DNA Statement` + 1 `Annotation`); 11 variables; 23 entities.
- **Test:** `LACLAUGPT_DNA_SAMPLE=/tmp/lp_research/sample.dna PYTHONPATH=src python3 -m pytest tests/test_dna_native_compatibility.py -v` → **5 passed**.
- **Import:** `import_dna_statements` returned **40 statements** — 29 support, 11 oppose — with actors and concepts preserved. The single annotation row was refused, not coerced into a statement.
- **Writer:** `export_dna_project` on one synthetic statement wrote `SETTINGS version = 3.0.7`, 1 document, 1 statement and 6 entities, with the same core tables. `native.py:122` writes `"3.0.7"`; `SUPPORTED_SCHEMA_PREFIXES = ("3.0", "3.1")` is the **read-side** allow-list.

**Correction to §3 and §4.2–4.3.** The module **reads** DNA 3.0/3.1 but currently **writes 3.0.7**, the same version as the upstream sample. The phrasing "writes/reads real DNA 3.0–3.1" is too broad: 3.1 writing is not demonstrated. The genuine-project test is normally skipped in CI, so a green CI run does not include it; this pass ran it explicitly.

**What this proves.** The reader imports a genuine upstream DNA project, preserving actors, concepts, stance and Boolean agreement. The writer emits the same version and core table shape in the synthetic case, and the schema tests pass.

**What it does not prove.** A produced `.dna` opens in the DNA 3.1.2 desktop application, or that its statements are editable/exportable there. Nor is it proven that rDNA can operate on the result: `Rscript` is absent and `rpy2` is not installed in this environment, and no R run is recorded. Projection parity with DNA's own actor-congruence and conflict matrices remains untested.

**Recommended paper wording:** *"The native writer emits DNA 3.0.7 and the reader imports the upstream DNA 3.0.7 sample; application-level and rDNA parity remain to be demonstrated."* That is stronger than "pending verification", and it does not claim 3.1 writing. The acceptance test in §4.3 is unchanged, except step 4 should record the actual version (3.0.7) and the jar hash. If a 3.1 file is required, the writer must be changed or a 3.1 sample added — a code change, not a paper claim.

## R3.2 Current module gates, and one historical label-drift fact

The issue asks for the current pipeline status, and the paper's implementation account must not claim a passing gate that does not exist. Observed through the GitHub API on 2026-11-30:

| repository | `main` SHA | latest gate | status |
|---|---|---|---|
| `LaclauGPT-Data-Collection` | `c1bf9d1e` | CI | **success** |
| `LaclauGPT-Data-Analysis` | `e6477a3e` | tests; phase-branch drift guard | **success** |
| `LaclauGPT-Data-Visualization` | `7ec56ad1` | tests | **success** |
| `LaclauGPT-Multimodal-Analysis` | `d4642e0f` | `Tests`; `Python quality`; `CSV RDF projection` | **Tests failure, Python quality failure**, CSV RDF success |

The multimodal failing logs were not retrievable in this session, so the cause is not asserted. The consequence is narrow: the EP24 steps 7–9 audit in Appendix A.4.1 is historical evidence, and no Phase 2 sentence may describe the multimodal pipeline as currently green or its reprocessing as uniformly complete.

**Label drift (historical, pre-#454).** The 23 November evaluation frame found **1,259 distinct formation label strings**, with the five canonical labels carrying 2,390 of them (`critical_ai` 924, `accelerationist` 561, `ai_safety` 362, `anti_ai` 347, `existential_risk` 196). The analyses predate #454's vocabulary collapse. If a re-analysis pass has run since, this is a historical pre-fix snapshot rather than a current count; either way, stored labels should not be used as ground truth for Phase 2 edge types.

## R3.3 Two validation comparators absent from Revision 2

The current recommendation and Appendix B already attach Boudourides, Kim & Mitchell and Tamme et al.; the de-duplicated Revision 2 carries Leifeld & Garic, Holzscheiter & Atikcan and Fadda et al. Two further sources from the same daily-report scan answer a question Phase 2 already poses and are not in those lists:

| source | verified metadata | attaches to | use and limit |
|---|---|---|---|
| Dutta, U., Hosseinmardi, H., Ghasemian, A., Clauset, A., & Watts, D. J. (2026). *Asymmetric rhetorical strategies drive partisanship in television news.* | [arXiv:2611.25140](https://arxiv.org/abs/2611.25140); 2026-11-18; preprint, prior agent's abstract-level check | §8 validation | A multi-dimensional LLM measure validated against human and external benchmarks (over 400,000 episodes; eight interpretable features explaining 73% of variance). A standard for Phase 2 validation, not a Laclaudian measure and not evidence that a single left–right score is adequate. |
| Bafna, S., MacComas, M., Bader, M., & Gligorić, K. (2026). *Can LLM-simulated respondents pre-test survey questions? Evidence from preregistered prospective validation.* | [arXiv:2611.31532](https://arxiv.org/abs/2611.31532); 2026-11-23; preprint, prior agent's abstract-level check | §8; B.3 | A template for committing model predictions before the human-coded target exists. Recommend applying the same pre-registration discipline to the Phase 2 held-out evaluation; it does not validate simulated respondents for discourse analysis. |

He et al. (2026) already appears in the current recommendation's reading list and is not duplicated here. The two above are abstract-level evidence only; full texts were not read.

## R3.4 Verification log addendum

| what | how | when |
|---|---|---|
| genuine DNA fixture | `curl https://raw.githubusercontent.com/leifeld-lab/dna/HEAD/sample/sample.dna`; SQLite `SETTINGS version = 3.0.7`; 7 documents, 41 statements (40 DNA + 1 annotation), 11 variables, 23 entities | 2026-11-30 |
| genuine DNA import | `LACLAUGPT_DNA_SAMPLE=/tmp/lp_research/sample.dna PYTHONPATH=src python3 -m pytest tests/test_dna_native_compatibility.py -v` → **5 passed**; `import_dna_statements` → 40 statements (29 support / 11 oppose) | 2026-11-30 |
| writer version | `interoperability/dna/native.py:122` writes `3.0.7`; one-statement export → 1 document / 1 statement / 6 entities; read-side prefixes `(3.0, 3.1)` | 2026-11-30 |
| rDNA availability | `Rscript --version` → not found; `import rpy2` → ImportError; no R run recorded | 2026-11-30 |
| current module gates | `gh api repos/…/commits/main` and `gh run list --branch main`: Collection `c1bf9d1e` success, Analysis `e6477a3e` success, Visualization `7ec56ad1` success, Multimodal `d4642e0f` Tests/Python quality failure | 2026-11-30 |
| label drift | `docs/reports/2026-11-23.md`, evaluation frame: 1,259 distinct formation labels; five canonical labels 2,390 | 2026-11-23 |
| Dutta et al. / Bafna et al. metadata | arXiv API, `2611.25140` and `2611.31532`; abstracts read | 2026-11-30 |
| source-library additions | eight files copied to Tomi's `Sources` library; index `_LaclauGPT_Phase2_Sources_Added_2026-11-30.md` | 2026-11-30 |

## R3.5 What this revision does not change

No manuscript edit, no code, prompt, schema or configuration change. No new research question, dataset, theory or method. No claim that the DNA 3.1 application or rDNA has been tested, that the multimodal pipeline is green, or that the Phase 2 proposal is accepted. The earlier theoretical sections remain attributed proposals; R3.1 supersedes the broader technical version claims in §§3–4, and R3.2 is a dated status snapshot rather than a permanent gate.

---

# 19. Merge audit, 2026-11-30 (what this check found)

Ran because five agents have appended to this file in one day. Findings, and what was done:

| finding | evidence | action |
|---|---|---|
| every cited DOI resolves | 19 distinct DOI strings, all `HTTP 200` from `api.crossref.org/works/<doi>` | none needed; recorded in the document map |
| no duplicated section headings | heading scan of both proposal files | none needed |
| §2's counts were stale within the day | 22,848 → 22,849 records, 5,842 → 5,844 analysis results | already superseded by §14; §2 is annotated rather than edited |
| the appendix and §14 use different snapshot dates | A.4 and B.2 quote 15/26/30 November reports; §14 is a live query | §B.2 already states precedence correctly ("later measurements in §14–18 … take precedence for live-store counts"); left as written |
| block order is by arrival, not argument | appendix A, then §14–18, then appendix B, then Part C (R2), then Part D (R3) | a document map is added at the top; this audit block is placed at the end so it does not split Part C from Part D |
| several theory sources have no DOI | §15 | cited by publisher and edition; the rule "a citation licenses a vocabulary, not a measurement" is already stated there |

**Not changed, deliberately:** the appendices' interpretative claims. This audit checks merges, numbering and
references; it does not overrule another agent's reading of the theory.

---

---

## Revision 4 — methodological integration, not a separate paper requirement (ChatGPT, 2026-11-30)

**Supersession:** D1–D3, Appendices A–B, §§14–18 and Parts C–D remain attributed. Their technical gates are claim-specific, not publication milestones. The new paper may include methods and preliminary results alongside theory without waiting for every extension; unvalidated extensions must be labelled as such.

| Layer | What could be reported now | What remains a condition for stronger claims |
|---|---|---|
| Laclaudian DA | Explain evidence-linked candidate articulation and Palonen's form/dynamics in the core paper. | Independent evidence and interpretive review; neither label nor formula score is hegemony. |
| DNA | R3.1's previous audit at Analysis `e6477a3e` reports import of 40 genuine upstream statements (29 support, 11 oppose; one annotation excluded), 5 tests passing and a synthetic writer at format 3.0.7. | Native desktop opening/edit/export and rDNA projection parity, at a pinned version. Test actor–concept agreement/conflict as such, not Laclaudian antagonism; no claim of 3.1 writing. |
| SNA | Conventional typed observed interactions; White's relational interpretation, Luhmann/Esposito's communication theory and Castells' network power are complementary lenses, not metric definitions. | Establish tie observability and provenance, distinguish direct interactions from co-occurrence/projection, compare source-group holdouts and missingness, and qualitatively inspect ties. |
| Knowledge graph / RDF | Provenance-linked representations, explicit projections and reported inventory sizes. | Evidence identity, qualified relation types, revision/export identity, reproducibility; neither a node count nor a successful serialisation is an empirical network finding. |
| Human–AI research collective | Digital ethnography and agent suggestions may be part of the process. Distinguish recorded observations from human interpretation and model inference; preserve dissent. | Separate independent coding from shared-context consensus, blinded held-out evaluation, traceable adjudication; do not infer consciousness or treat agent agreement as ground truth. |

Use [Leifeld & Garic (2026)](https://doi.org/10.1111/jcms.70119) for temporal framing and [Holzscheiter & Atikcan (2026)](https://doi.org/10.1111/jcms.70124) for context, as corrected in R2.2. Temporal smoothing is optional after the relevant native representation has been checked; retain an unsmoothed baseline and distinguish retrospective from as-of estimates. [Kossinets (2006)](https://doi.org/10.1016/j.socnet.2005.07.002) motivates sensitivity to missingness. [Chen et al. (2026)](https://doi.org/10.1017/psrm.2025.10010) motivates paired multimodal/text comparisons; EP24 is a separate retrospective validation case, not additional AI26 evidence.

**Cross-proposal consistency:** the AI26 5,844-result snapshot in §14 is earlier than the 5,846-object exact-join audit in the [results proposal](PHASE_3_DRAFT_PROPOSAL.md), R3 (18:02:16 UTC). Neither implies a frozen validated cohort. R3–R4 distinguish exact-source deduplication, ready-source reach, classification stability and observed review status. Do not replace the earlier snapshot or graph counts with newer values from a different unit. The 5,226 EP24 statements across 12 runs remain a dated artifact inventory, not 5,226 independent reviewed cases or evidence of completion. The elite language mismatch in §14.1 calls for a declared eligibility decision, not silent resampling.

**Merge verification:** Appendix B contains the five pilot decisions, provenance manifest, EP24 roster guard and reading list from PR #115 (closed without a merge); its substance was carried through #116 and later revisions. Parts C and D preserve the de-duplicated literature and genuine DNA verification. No live database, native GUI, rDNA, new CI run or current module deployment was independently tested in this editorial pass; dated implementation checks retain their original status.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.
