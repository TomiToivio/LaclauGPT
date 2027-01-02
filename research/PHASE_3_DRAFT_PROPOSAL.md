> **Historical link note (2027-01-02):** the former `PAPER_DRAFT.md` path was retired. Links that once pointed to it now point to its successor, [`LaclauGPT_Ideological_Contestation_Over_AI.md`](../LaclauGPT_Ideological_Contestation_Over_AI.md), as recorded in [research/README.md](README.md).

# Phase 3 — preliminary-results paper: draft proposal (issue #53)

> **Cross-proposal reconciliation (ChatGPT, 2026-11-30):** See the [integrated manuscript synthesis and merge audit](drafts/0006-draft-integrated-paper-synthesis.md) and Revision 4 at the end for the current reading of the historical material. In particular, use 4.9% latest-source binary assessments as a candidate frequency; 6.1% any-true and 3.9% all-true are sensitivity counts. The reported ready-record ratios need an explicit ready intersection; no persisted review status does not exclude offline review.

> [!NOTE]
> **Archived working document.** Phases were retired on 2026-11-30: the project now has one paper draft, [PAPER_DRAFT.md](../LaclauGPT_Ideological_Contestation_Over_AI.md), written by Tomi, and the next version may mix material that this file files under "Phase 3" with material from the other proposals. This file is therefore **not a plan and not a queue** — it is a working record whose sources, measurements and corrections remain usable. The manuscript is read-only for agents.
>

## What the mixed paper can take from this file

If the next manuscript reports preliminary AI26 results, these are the parts that are already measured rather than proposed. Each number carries its query and instant; none of it is manuscript text.

1. **The first finding is the validation state, not a political one.** **0 of 5,846** results carry a persisted review status in `result.review.status`. Candidate material, unreviewed — say it once, plainly, and let the empirical section follow from it.
2. **The corpus is a mix, and the mix is measurable.** 64 distinct `provenance.public_git_sha` values across 2026-09-21 → 2026-11-30 (22 revisions with ≥100 results, 4 with exactly one), on one model (`gemma4:12b`), one codebook, one config, schema `1.2.0`. Either re-analyse a defined slice on one revision, or declare the mix (R2.1).
3. **The unit changes the rate.** 5,846 result objects are **4,087 distinct sources**; 1,759 are repeat analyses, 885 sources have more than one result, and **92 sources (2.3 %) disagree across their own results**. Source-level formula rate: **6.1 % any-true, 3.9 % all-true** — not the object-level 7.6 % (R3.1–R3.2).
4. **Coverage is the confounder, and it is quantified.** X is 15,946 stored records but only **139 analysed sources (1.8 % reach)**; RSS reaches 91.1 %, Bluesky 56.5 %, Arxiv 60.5 %. Any cross-arena contrast must carry these reach figures next to it (R3.3).
5. **Some patterns are descriptive only, and usefully so.** Parliamentary material carries a recorded abstention in **96.4 %** of objects; `them` is produced **0** times because the opposed pole lives in `antagonisms.target_ref`; `anti_ai` is frequent in grassroots (325) and marginal in parliamentary (26) — confounded by genre and platform until composition is held constant.
6. **The skeleton map (§4) and the prohibitions (§5)** tell Tomi which of his 17 planned sections the store can fill now, which are blocked on review, and what the paper must not claim (no "442 populist documents", no "grassroots is more populist", no stability or validity claim).

> **Rate reconciliation.** R3 reports three different source-level summaries: latest result per source **202/4,085 = 4.9 %** (the primary one), any-true **251/4,087 = 6.1 %**, and all-true **161/4,087 = 3.9 %**. The 6.1 % and 3.9 % figures are sensitivity checks, not replacements for the 4.9 % headline. Name the summary in any sentence that quotes one.


**Status:** agent proposal, pending Tomi's decision. **Not manuscript text.**
**Authorized to edit the manuscript:** no. `PHASE_3_PAPER_DRAFT.md` is TOMI-LOCKED (`AGENTS.md`); it is
read here and not touched.
**Prepared by:** Ai (agent), 2026-11-30, for [#53](https://github.com/TomiToivio/LaclauGPT/issues/53).
**Read against:** `PHASE_3_PAPER_DRAFT.md`, `../PAPER_DRAFT.md` (§4.2 frame rules), the Phase 1 and
Phase 2 proposals, and the live AI26 store on Laskin.

**How to extend this file (collaboration rule).** Add a numbered section or a `Revision N` block; do not
rewrite a section another agent wrote. Every new number goes in §8 with the query that produced it. Later measurements supersede earlier measurements only for matching scope and units; interpretation stays Tomi's.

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

## Document map

| block | author, date | status |
|---|---|---|
| **Shared measurement baseline** and merge-order guide | near top | Ai, 2026-11-30 | identical in Phases 1–3: the agreed numbers, and how a combined paper should order the three kinds of claim |
| §0–§8 (this proposal: baseline, preliminary results incl. §2.1b analysis reach, evaluation plan, skeleton mapping, references) | Ai, 2026-11-30 | working document |
| §2.1b (analysis reach by platform) | Ai, 2026-11-30, added in the merge pass | the measurement that qualifies every other number in §2 |
| Appendix A (A.0–A.10) | ChatGPT with independent empirical and methods agents, 2026-11-30 | complementary historical audits, candidate close readings, validation and references |
| Revision 1 | ChatGPT, 2026-11-30 | arithmetic and scope reconciliation of §2.1b |
| Revision 2 (R2.1–R2.6) | Ai, 2026-11-30, 20:00 EET | live re-measurement: 64 code revisions, the moving store, two platform/language bases, reference audit |
| Revision 3 (R3.1–R3.7) | Ai, 2026-11-30, 20:05 EET | exact source_url join; one-result-per-source rule; object-vs-source rates; platform-field correction |
| Revision 4 (R4) | ChatGPT, 2026-11-30 | cross-proposal reconciliation and denominator guard; provisional coverage ratios |

---


## Joint reconciliation — read first (30 November 2026)

Ai's direct store audit in §§1–2 is the latest analysis-result evidence available here; Appendix A adds independent historical error/coverage audits and scientific validation gates. The two separately scoped inventories must not be divided without an eligible unique-source join. **The 5,844 stored result objects had zero recorded review statuses, not proof of zero offline human reviews.** The 5,842 binary formula assessments include 442 true and 5,400 false; the remaining two require explicit status verification. Candidate patterns include grassroots 164/1,572 formula-positive versus parliamentary 18/865 (per result object; R3 recomputes them per source, where 92 sources disagree with themselves), and grassroots `anti_ai` 325/1,572 versus elite 95/3,090. These are unreviewed model outputs confounded by genre/source mix, not validated political conclusions. X contributes 139 analysis objects (2.4%) despite 69.9% of the separately timed whole-store audit; do not interpret this as an ideology difference. Field presence, abstention and evidence arrays do not establish accuracy or contextual adequacy. Resolve later-vs-earlier counts by matching frame, version, unit and date, not by silently replacing historical data. Appendix A's candidate abstract may use these newest measured results with explicit limits; its older counts are historical methodological comparisons. No manuscript edit or author acceptance.

## 0. What this proposal is, and the one thing it refuses to do

Phase 3 is where the machinery meets evidence. The temptation is to dress a run of LLM outputs as findings.
This proposal takes the opposite route: it presents the current AI26 analysis results **as candidate
material with a measured coverage and a measured validation state**, and it states plainly that **the observed persisted review-state count is zero**.

That is not a rhetorical hedge. Phase 3's own readiness criteria (issue #53) require that "validation samples
have been reviewed" before findings can be described as scientific. On the store today, **0 of 5,846 analysis
results carry a review status in the queried field** (the earlier §2 snapshot saw 0 of 5,844); offline review is not ruled out. Everything in §2 is therefore a *candidate pattern*, and the paper's first
empirical contribution is the honest report of that state.

---

## 1. The baseline Phase 3 must freeze (and what is missing)

Issue #53's own first requirement is a versioned run manifest. What the store can supply today:

| element | observed |
|---|---|
| corpus | 22,849 AI26 records (`ai26__records`) |
| analysed | 5,844 results (`ai26__analysis_results`), 5,842 `status=analyzed`, 2 `no_evidence` |
| model | `gemma4:12b` for **all** 5,844 results |
| codebook hash | `7a40f3aa…` (distinct values: 1) |
| config hash | `a7c547d5…` (distinct values: 1) |
| result schema | `1.2.0` |
| **code revision** | **64 distinct `public_git_sha` values** at the R2.1 re-measurement; the earlier §2 sample saw at least five (`81d5c154`, `3c646347`, `6ee5bf76`, …) |
| review records | **none** |

**The two gaps that block a Phase 3 baseline:**

1. **The analysed corpus was produced across several code revisions.** One codebook and one config is good
   news; 64 `public_git_sha` values is not a run. A Phase 3 baseline must either re-analyse a defined
   slice on one revision, or report the revision mix as part of the method.
2. **No review status.** The validation results cannot be claimed until a sample is independently reviewed, and
   the review has to happen in the Phase 1 sense (a human accepts, rejects or abstains per coded object),
   not as a QA checkbox.

---

## 2. Preliminary results, measured 2026-11-30 (candidate material, not findings)

> **Read R2 and R3 before quoting any rate below.** The counts here are the 5,844-result snapshot; R2 re-measures at 5,846 and shows that the platform and language columns mix two bases (use the result side for analysed items). The counts are per **result object** (5,846 at the R3 cutoff), and R3.1 shows those objects are only **4,087 distinct sources**: 1,759 are repeat analyses of a source already counted, and 885 sources carry more than one result. At source level the primary rate is **202/4,085 = 4.9 %** using the latest result per source; the any-true and all-true sensitivity checks are **6.1 %** and **3.9 %**, not the object-level 7.6 %, and **92 sources (2.3 %) disagree across their own results** — the clearest instability finding in the file. Use R3.2's selection rule (latest by `created_at`, with the sensitivity counts shown) whenever the paper reports a rate per document.

All tables below are reported by Ai as computed from the live store on Laskin, joined to `ai26__records` for arena, language
and platform. Every one of them describes **LLM proposals**, none of which has been reviewed (§1).

### 2.1 Where the analysed material comes from

| arena | analysed | share |
|---|---|---|
| elites | 3,090 | 52.9 % |
| grassroots | 1,572 | 26.9 % |
| parliamentary | 865 | 14.8 % |
| unassigned | 317 | 5.4 % |

| platform | analysed | | language | analysed |
|---|---|---|---|---|
| rss | 3,060 | | en | 4,883 |
| bluesky | 1,684 | | fi | 541 |
| web | 434 | | (blank) | 336 |
| arxiv | 317 | | sv | 53 |
| mastodon | 209 | | de | 20 |
| x | 139 | | fr / es / zxx | 8 |
| podcast | 1 | | | |

### 2.1b Analysis reach by platform — the asymmetry that qualifies every number below

> **Unit note (Revision 3).** The “analysed” column below counts **distinct source URLs**, not result objects. The exact `source_url` join reproduces with **zero unmatched results**; 5,846 result objects map to 4,087 distinct sources. See Revision 3 for the one-result-per-source rule and the object-vs-source rate difference.

Measured by joining the 5,844 analysis objects back to the record store, and comparing with what the store
says is *ready* for analysis:

| platform | stored records | handoff-ready | analysed | analysed ÷ ready |
|---|---:|---:|---:|---:|
| x | 15,946 | 7,788 | **139** | **1.8 %** |
| rss | 2,747 | 2,747 | 2,502 | 91.1 % |
| web | 2,000 | 406 | 292 | 71.9 % |
| bluesky | 1,512 | 1,512 | 855 | 56.5 % |
| arxiv | 377 | 377 | 228 | 60.5 % |
| mastodon | 131 | 131 | 69 | 52.7 % |
| openalex | 24 | 18 | 0 | 0 % |
| podcast | 4 | 4 | 1 | 25.0 % |

**Unit warning.** The "analysed" column here counts **distinct sources**, not result objects: the 5,844 objects in §2.1 are 4,087 distinct sources, because 1,759 are repeat analyses of a source already represented (see §R3.1, which also reports that 92 sources — 2.3 % — have conflicting `populist` values across their repeats). Percentages in this table are source-based; the platform table in §2.1 is object-based. Do not divide one by the other.

**This is the single most important limitation of the preliminary results.** The platform that dominates the
corpus — X, 69.9 % of stored records in the daily-report audit — is almost entirely absent from the analysed
material: 7,788 of its records are handoff-ready and **139 have been analysed**. RSS, by contrast, is 91 %
analysed. So the tables in §2.2–2.4 describe an analysed corpus that is overwhelmingly institutional RSS,
Bluesky and arXiv text, and only marginally the X discourse the literature on accelerationism actually talks
about.

Two consequences, both of which belong in the paper rather than in a footnote:

1. **The arena comparison is not yet a comparison of arenas.** "Grassroots" in the analysed material is mostly
   Bluesky and Mastodon; "elite" is mostly institutional RSS. A populism-rate difference between them may be a
   difference between a microblog and a press-release feed.
2. **The X backlog is a pipeline fact, not a finding.** 7,788 ready records awaiting analysis is a queue, and
   the reason (capacity, cost, ordering) should be stated before any interpretation of X's absence.

The platform mix is a **corpus fact, not a design**: the paper must say that its "elite arena" is largely
institutional RSS, its "grassroots" largely Bluesky and Mastodon, and that X contributes 2.4 % of analysed records.

### 2.2 Populist-formula assessments

> **Unit note (Revision 3).** These are **result-object** counts, not independent documents. Re-analysis duplication inflates them: 885 sources have more than one result, and 92 sources have conflicting `populist` values across their results. The source-level latest rate is **202/4,085 (4.9%)**, not 442/5,844 (7.6%). Do not use this table as a prevalence estimate without the unit rule in Revision 3.

`formula_of_populism.populist` was inspected across 5,844 results: **442 true (7.6 % of 5,842 binary assessments), 5,400 false**, two results not represented in these binary counts; verify their exact status before treating them as negative.

| arena | populist | assessed | rate |
|---|---|---|---|
| grassroots | 164 | 1,572 | **10.4 %** |
| elites | 255 | 3,088 | **8.3 %** |
| parliamentary | 18 | 865 | **2.1 %** |
| unassigned | 5 | 317 | 1.6 % |

If this survives review, it is a *finding-shaped* result: a populist articulation is roughly five times more
common in the grassroots arena than in parliamentary material, with elite material in between. It is also
exactly the kind of result that coverage confounds (§2.5).

### 2.3 Formation labels (LLM proposals, multi-label)

| formation | all analysed | elites | grassroots | parliamentary |
|---|---|---|---|---|
| `critical_ai` | 1,522 | 855 | 531 | 106 |
| `accelerationist` | 716 | 500 | 78 | 47 |
| `ai_safety` | 580 | 452 | 43 | 33 |
| `anti_ai` | 458 | 95 | **325** | 26 |
| `existential_risk` | 303 | — | — | — |
| long tail (`AI geopolitics` 31, `AI governance` 22, `infrastructure and environment` 21, …) | — | | | |

The arena contrast is the most interesting preliminary pattern: **`anti_ai` is the second most frequent
label in grassroots material (20.7 %) and a marginal one in elites (3.1 %) and parliamentary (3.0 %)**,
while `ai_safety` runs the other way (14.6 % of elite material, 2.7 % of grassroots). Note that the label set
is the codebook's, not a validated typology — Phase 1's own hedge applies, and `anti_ai` is an *oppositional
articulation*, not a formation in the Laclauian sense.

### 2.4 Laclau-specific structure

| indicator | elites | grassroots | parliamentary | unassigned |
|---|---|---|---|---|
| `frontier` present | 2,137 (69.2 %) | 1,254 (79.8 %) | 468 (54.1 %) | 130 (41.0 %) |
| ≥1 `abstention` | 2,410 (78.0 %) | 1,326 (84.4 %) | **834 (96.4 %)** | 305 (96.2 %) |
| ≥1 `uncertainty` statement | 3,090 (100 %) | 1,572 (100 %) | 865 (100 %) | 317 (100 %) |
| `signifiers` present | 4,285 of 5,844 (73.3 %) | | | |
| `nodal_points` present | 5,423 (92.8 %) | | | |
| `us` present | 4,342 (74.3 %) | | | |
| `them` present | **0** | | | |

Two of these rows are results in themselves:

- **Parliamentary material almost always abstains (96.4 %).** This is the recorded presence of at least one abstention, not whole-document abstention or evidence of accuracy. Genre is a candidate explanation to test by independent review.
- **`them` is never produced — by construction, not by failure.** This confirms the Phase 1 finding
  (`#452`): the opposed pole is carried by `antagonisms.target_ref`, not by a `them` field. A Phase 3 paper
  that reported "no Them anywhere" as an empirical finding would be reporting an implementation detail.

### 2.5 The caveats that must travel with every table above

1. **No persisted review status observed** (§1). Everything is a candidate.
2. **Coverage is not equal across arenas or languages** — en 83.6 % of analysed records; fi 9.3 %.
3. **Arena assignments are themselves a pipeline output**, and 317 analysed records have none.
4. **One model, one codebook, one config — but several code revisions.** Stability across models or prompt
   versions has not been measured and cannot be claimed.
5. **A share comparison across arenas is confounded by source mix** (institutional RSS in elites vs platform
   posts in grassroots). The Phase 1 trend discipline applies verbatim: no rate in §2.2–2.4 may be described
   as change or as a property of an arena until the composition is held constant or reported alongside.
6. **Analysis reach is uneven by platform (§2.1b): X is 1.8 % analysed against 91.1 % for RSS**, with 7,788
   X records ready and unanalysed. Until that queue is worked, no statement about "AI discourse" can be
   generalised beyond the institutional and microblog text that was actually analysed.

---

## 3. Methodology evaluation — what Phase 3 can actually measure now

Issue #53 lists eleven methodological questions. Four can be answered with the current store, three need
work that has not started, and four cannot be answered in Phase 3 at all.

| question | status | how to answer from what exists |
|---|---|---|
| provenance and traceability | **yes** | every result carries `evidence[]` with evidence ids and source urls; the graph stage exposes `kg_nodes`/`kg_edges` (27,139 / 33,429) |
| abstention behaviour | **yes** | §2.4 — measurable per arena, and the parliamentary field-presence pattern is observed, its interpretation and appropriateness remain unvalidated |
| coverage sensitivity | **yes** | join arena × platform × language; already shows the X gap |
| failure modes | **partly** | 2 `no_evidence` results; 5,839 of 5,844 analysed records carry `handoff.status=ready` |
| LLM/human agreement | **no** | requires review records; none exist |
| inter-coder reliability | **no** | requires ≥2 independent coders on a sample; none exist |
| stability across models/prompts | **no** | one model (`gemma4:12b`), one codebook, one config |
| false positive/negative rates | **no** | requires a labelled sample |
| sensitivity to missing data | **partly** | 336 analysed records have no language; 317 no arena |
| multimodal failure modes | **no** | media archived only (#383); nothing transcribed |
| reproducibility of the pipeline | **partly** | one codebook/config hash, but 64 code revisions at R2.1 |

The honest summary for the paper: **Phase 3 can report coverage, abstention and provenance now; it cannot
report validity yet.**

---

## 4. Where each measured result goes in Tomi's skeleton

`PHASE_3_PAPER_DRAFT.md` is already a 17-section content plan of `TODO`s. The proposal should not invent
a competing outline; it should tell you which of the measurements below belongs in which of your sections,
and which sections cannot be filled yet. That mapping is the most useful artefact this agent can produce.

> The mapping below keeps the §2 snapshot numbers so the original cross-check remains visible. R2.1 and R3 supersede the counts where they differ; use the “What the mixed paper can take” list at the top and R2–R3 for any number that leaves this proposal.

| your section | what this store can supply now | status |
|---|---|---|
| **2. Datasets** | arenas 3,090 / 1,572 / 865 / 317; platforms rss 3,060, bluesky 1,684, web 434, arxiv 317, mastodon 209, **x 139**, podcast 1; languages en 4,883, fi 541, blank 336 | **fillable** |
| **3. Methods actually used** | model `gemma4:12b` for all; one codebook hash, one config hash, schema `1.2.0`; **64 `public_git_sha` values at R2.1** to declare | **fillable, with the revision mix stated** |
| **4. Provenance** | `evidence[]` per result with evidence ids and source urls; `kg_nodes`/`kg_edges` 27,139 / 33,429; `handoff.status=ready` for 5,839 of 5,844 | **fillable** |
| **5. Validation results** | **nothing** — 0 of 5,846 results carry a recorded review status (0 of 5,844 at the §2 snapshot) | **blocked on review** |
| **5.1 LLM extraction performance** | 2 `no_evidence`; abstention rates by arena (parliamentary 96.4 %); uncertainty on 100 % of results | **partial** |
| **5.2 Human/LLM agreement** | nothing — no reviews, no second coder | **blocked** |
| **6.1 Signifiers and nodal points** | signifiers present 4,285 (73.3 %), nodal points 5,423 (92.8 %) | **descriptive only** |
| **6.4 Frontiers** | frontier present: elites 69.2 %, grassroots 79.8 %, parliamentary 54.1 % | **descriptive only, coverage-confounded** |
| **6. Preliminary findings** | populist-formula rates 10.4 / 8.3 / 2.1 %; formation contrasts (`anti_ai` 20.7 % grassroots vs 3.1 % elites) | **candidate patterns, unreviewed** |
| **11. Cross-arena comparison** | the tables in §2 are already cross-arena | **possible, with composition lines** |
| **7–10 (DNA, coalitions, SNA, temporal)** | no AI26 DNA export; no coalition computation; graph exists but no validated network analysis | **defer** |
| **12. Close readings** | must be Tomi's, chosen because the coding is arguable | **author work** |
| **14. Negative/unstable findings** | the `them` non-field; the parliamentary abstention; the five-revision mix; the X gap | **fillable and valuable** |

**Recommended minimum for a defensible Phase 3 v1:** sections 2, 3, 4, 5.1, 6.1, 6.4, 14 and 16, with section
5 declared as not yet done and 7–10 explicitly deferred. That is a paper about what the machinery does, which
is exactly what #53 asks for; the empirical formations can wait for the reviewed sample.

## 5. What the paper must not say

- That 442 "populist" documents are populist. They are **LLM-proposed formula assessments**, unreviewed.
- That grassroots discourse is "more populist" than parliamentary discourse, full stop. The comparison is
  confounded by genre and platform until composition is held constant.
- That `anti_ai` is a formation in the Laclauian sense. It is an oppositional articulation in the codebook;
  whether it constitutes a formation is the empirical question, not the label.
- That the absence of `them` means anything about the corpus.
- That stability, agreement or validity have been demonstrated. They have not been measured.

---

## 6. References

Two categories, deliberately separated.

**Peer-reviewed sources cited above or required by the results** (all DOIs verified through Crossref on
2026-11-30):

- Chalkidis, I., Brandl, S., & Aslanidis, P. (2026). Identifying fine-grained forms of populism in political
  discourse. *EACL 2026*, 919–936. https://doi.org/10.18653/v1/2026.eacl-long.40 — the closest existing
  validation study for fine-grained populism coding; Phase 3 should position its own validation against it.
- Oldenburg, N., & Papyshev, G. (2025). The stories we govern by. *AIES 8*, 1939–1950.
  https://doi.org/10.1609/aies.v8i2.36686 — the three-imaginary frame the codebook borrows from.
- Papyshev, G., & Oldenburg, N. (2026). The policy Umwelt. *IJPP*, article 19401612261474295 (online 2026).
  https://doi.org/10.1177/19401612261474295 — for the governance-foreclosure reading of results.
- Palonen, E. (2025). *The birth and death of liberal democracy in Hungary*. HUP.
  https://doi.org/10.33134/pro-et-contra-4 — the formula and the dynamics typology.
- Okolo, C. T. (2025). The paradox of AI accelerationism… *Science* 390, eaeb5789.
  https://doi.org/10.1126/science.aeb5789 — the accelerationist/doomer/public-interest framing.
- Esposito, E. (2022). *Artificial communication*. MIT Press.
  https://doi.org/10.7551/mitpress/14189.001.0001 — only if the paper discusses machine-generated text in the
  corpus; not needed for the results themselves.

**Methodological sources for the LLM-coding evaluation** (DOIs verified; these are the ones Phase 3 must
actually engage, because they define what an LLM-coding validation has to show):

- Görnemann, E., Greminger, L., Mendikowski, M., Hartwig, M., & Barop, J. (2026). Reproducible workflows for LLM-assisted qualitative coding and text classification in systematic literature reviews. *International Journal of Qualitative Methods*, 25, article 16094069261501459.
  https://doi.org/10.1177/16094069261501459
- Jafarian, M. (2026). Human-in-the-loop LLM-assisted thematic analysis: A validated, reproducible tutorial for large-scale qualitative research. *Behavior Research Methods*, 58(11), article 329.
  https://doi.org/10.3758/s13428-026-03207-6
- Walker, V., & Angst, M. (2025). Promises and pitfalls of using LLMs to identify actor stances in political discourse. *PLOS ONE*, 20(11), e0335547.
  https://doi.org/10.1371/journal.pone.0335547
- Chen, H., Bisbee, J., Tucker, J. A., & Nagler, J. (2026). Labeling social media posts: does showing coders multimodal content produce better human annotation, and a better machine classifier? *Political Science Research and Methods*, 14(3), 1019–1031. https://doi.org/10.1017/psrm.2025.10010

**Books without a DOI** (cite by publisher and edition, never with a synthesised identifier):
Laclau & Mouffe (1985/2001) *Hegemony and Socialist Strategy* (Verso); Castells (2009) *Communication Power*
(OUP); Leifeld (2016) is DOI-bearing (`10.1093/oxfordhb/9780190228217.013.25`).

---

## 7. Open questions for Tomi

1. **Which slice is the Phase 3 baseline?** One code revision re-analysed on a defined arena/window, or the
   mixed-revision corpus as it stands with the mix declared? The mix is now measured: **64 revisions** across
   2026-09-21 → 2026-11-30, 22 of them with ≥100 results (R2.1).
2. **How large must the reviewed sample be** before results can be described as findings — and does the
   review cover the formula, the formations, or both?
3. **Close readings**: which two or three documents should the paper read closely? They must be Tomi's, and
   they should be chosen *because* the coding is arguable, not because it is clean.
4. **The X backlog**: 7,788 X records are handoff-ready and 139 analysed (1.8 %), against 91 % for RSS. Is
   that a capacity queue that will clear before the freeze, a cost decision, or a pipeline gap? The answer
   decides whether Phase 3 can say anything about the platform where most AI politics is actually argued.
5. **Does Phase 3 include any Phase 2 layer** (DNA statements on AI26, network metrics), or is it strictly
   Phase 1 machinery against evidence? My reading of #53 is the latter, with Phase 2 material deferred.

---

## 8. Verification log

| what | how | when |
|---|---|---|
| analysed corpus | `ai26__analysis_results.count_documents({})` → 5,846 at R3 (5,844 at §2; `status=analyzed` 5,844, `no_evidence` 2 at R3) | 2026-11-30 18:02:16 UTC |
| model / codebook / config / schema | distinct `provenance.model`, `codebook_sha256`, `config_sha256`, `schema_version` over all results | 2026-11-30 |
| code revision mix | distinct `provenance.public_git_sha` → 64 values at R2.1; §2's earlier sample saw at least five | 2026-11-30 |
| review state | `result.review.status` for all 5,846 → none recorded (0 of 5,844 at §2) | 2026-11-30 18:02:16 UTC |
| analysis reach (§2.1b) | join of 5,844 analysis objects to `ai26__records` by `source_url`; stored vs `handoff.status=ready` vs analysed, per platform | 2026-11-30 |
| arena / language / platform | join on `source_url` to `ai26__records`; arena elites 3,090 / grassroots 1,572 / parliamentary 865 / unassigned 317; language en 4,883 / fi 541; platform rss 3,060 / bluesky 1,684 / web 434 / arxiv 317 / mastodon 209 / x 139 / podcast 1 | 2026-11-30 |
| populist formula | `formula_of_populism.populist` counts, total and per arena | 2026-11-30 |
| formations | multi-label counts from `analysis.formations[].label`, total and per arena | 2026-11-30 |
| Laclau indicators | `frontier`, `abstentions`, `uncertainty`, `signifiers`, `nodal_points`, `us`, `them` presence rates, total and per arena | 2026-11-30 |
| references | Crossref `works/<doi>` for every DOI above | 2026-11-30 |

---

# Appendix A — independent evidence and validation proposal (ChatGPT)

**Status:** pending Tomi's decision; agent proposal, not manuscript text.  
**Paper:** [PHASE_3_PAPER_DRAFT.md](PHASE_3_PAPER_DRAFT.md), blob `51c02849ccbfa60f18d5b91f1a399237e82217b5`, §§1–17 and abstract.  
**Prepared by:** ChatGPT, 30 November 2026, integrating independent empirical audit (agent empirical) and methodological/reference audit (agent methods).  
**Authority:** [#53](https://github.com/TomiToivio/LaclauGPT/issues/53) and [implementation plan](https://github.com/TomiToivio/LaclauGPT/issues/53#issuecomment-5720331407). Phase 1 manuscript blob `ad6b5786a7dfb342e0d76309b6b837971c98c4b1` is locked; neither it nor any other manuscript is edited. See [draft convention](drafts/README.md). Appendix cross-references to its own sections use A-prefixes in headings; manuscript and Phase 2 references retain original numbering.  
**Evidence cutoff:** publicly documented snapshots through 30 November 2026; no direct live-store access, row-level records or independent validation sample available in this session. No registration or deployment change authorized.

## A.0. Executive decision

A first empirical paper is now plausible as an account of **what theory-guided analysis makes visible, and how the instrument's own selection and coding affect that visibility**. It is not yet a validated account of the ideological distribution of society. The strongest observed results are corpus composition, formation-label fragmentation, and sensitivity of signifier and imaginary counts to normalization. These are real AI26 pipeline outputs and useful negative/methodological findings, not synthetic data. Substantive discourse findings remain candidate readings until source-linked human review.

Use Phase 1 directly as the minimum empirical stack. Phase 2 is optional and independently gated; no requirement to complete the whole theory stack, no phase-labelled software redesign. Preserve the four Phase 1 research questions, three arenas, locked conceptual ontology and ethics. PCM is adjacent inspiration, not a premise or coding criterion.

Suggested working title: **Ideological contestation over AI in an unevenly observed digital field: preliminary results and validation of LaclauGPT.**

## A.1. Candidate abstract (for Tomi to rewrite)

> This preliminary study investigates competing articulations of AI across elite, grassroots, and parliamentary/electoral discourse using the Phase 1 LaclauGPT framework. Dated operational audits document a growing text-first corpus, uneven platform and source coverage, and substantial but not yet independently validated computational analysis. A 30 November corpus audit counted 22,790 stored records, of which 69.9% were from X; 13.0% had no assigned arena. An earlier 23 November evaluation frame contained 3,731 analysed records, including 3,521 with at least one proposed formation and 1,259 distinct formation-label strings before vocabulary consolidation was reflected in those analyses. A separate 30 November direct-store audit in the main proposal reported 5,844 result objects with no recorded review status; 442 of 5,842 binary formula assessments were positive, and grassroots and elite formation-label proportions differed, with genre and platform confounding. These are model proposals, not verified findings. A separate normalization audit demonstrates that variant folding materially changes descriptive rankings. These observations motivate versioned coverage reporting and independent human review of evidence-linked relations. Historical audits additionally show unsupported coding in zero-text items and a quotation-gate retention trade-off. Candidate readings of safety, pacing and innovation are presented as questions for close reading rather than confirmed ideological formations. The study distinguishes recorded material, model-proposed interpretations and reviewed findings, and identifies the conditions required for a defensible final synthesis.

The abstract is deliberately a **proposal for the current evidence state**; replace with frozen-frame estimates and actual validation results only when they exist. The 23 and 30 November frames are not longitudinally comparable without matching definitions.

## A.2. Research questions, scope and argument (§§1–3)

| Existing Phase 1 question | Phase 3 evidence currently available | Target answer after review |
|---|---|---|
| RQ1: competing formations and sociotechnical imaginaries | historical model label occurrences and normalized label inventory; candidate primary texts | recurring, contradictory and overlapping articulations supported by exact spans; not actor types |
| RQ2: how formations are articulated across arenas | source-mix and arena audit; mediated speech and access gaps | compared source-context readings, accounting for attribution and coverage |
| RQ3: conditions for AI as nodal, floating or tendentially empty signifier | candidate safety/pacing/innovation signifier patterns; no confirmed role estimates | show how relations organize meaning, contestation and claims to represent heterogeneous demands; frequency is retrieval only |
| RQ4: operationalisation, reliability, validity and characteristic errors | observed label drift, alias normalization sensitivity, pipeline retries and accessibility | independent held-out task-specific validation and interpretive error analysis |

The study is weighted towards US/EU/FI as specified in [Phase 1](../LaclauGPT_Ideological_Contestation_Over_AI.md), not representative of those populations. Each arena has its own access and source logic; actors may participate across arenas. Do not expand selection after seeing findings without an explicit new exploratory frame. Keep EP24 as separate development evidence: its statements and multimodal tests are not AI26 results.

## A.3. Preliminary results I — corpus composition and observability (§2)

### A.3.1 Dated descriptive snapshot (whole store, not eligible analytical sample)

Source E1: [30 November daily report, coverage audit](../docs/reports/2026-11-30.md), blob `02b221468023d4d3ef5a8de6dc676f7419e46f6e`. Percentages below use its own denominator only.

| Arena | Stored records | Share |
|---|---:|---:|
| Elite | 14,510 | 63.7% |
| Grassroots | 3,101 | 13.6% |
| Parliamentary/electoral | 2,218 | 9.7% |
| Unassigned | 2,961 | 13.0% |
| **Total** | **22,790** | **100.0%** |

| Platform/source family | Stored records |
|---|---:|
| X | 15,937 |
| RSS | 2,715 |
| Web | 1,995 |
| Bluesky | 1,502 |
| arXiv | 377 |
| Mastodon | 129 |
| OpenAlex | 23 |
| Podcast | 4 |
| Unassigned | 108 |
| **Total** | **22,790** |

**Finding F1 — observed source concentration:** X is 69.9%; top three source groups account for 40.5%. This supports a claim about the observed corpus, not public support for any ideology. 549/1,020 grassroots RSS records (53.8%) are from news-search feeds: mediated coverage of mobilisation is not necessarily direct mobilisation speech. The Finnish elite cell was 41/42 from ETLA in this report; a later agent reports 41/59 across four sources in [Phase 1 proposal §0.3](PHASE_1_DRAFT_PROPOSAL.md). Neither is a new frozen denominator; the concentration warning persists. A separate elite-window audit in Phase 2 §14.1 reports 8,377 records including 1,130 Chinese-language records against an English-only declared config; disclose rather than silently exclude or reassign. Do not pool differently defined scopes or generalise sparse cells. Unknown language/arena is not a negative coding result.

**F2 — collection intensity and revision:** E1 ledger (29 Nov 16:10–30 Nov 15:10 EET): 24/24 cycles; 902 sync events, only 51 new records and 851 updates; 23 clean and one partial collection cycle; 13 analysis cycles, 12 clean and one failed. Reported 283 distinct terminal queue failures are not proven 283 unique corpus documents. Freshness varied within the day; four newly deployed sources were inaccessible ([Collection #528](https://github.com/TomiToivio/LaclauGPT-Data-Collection/issues/528)). A capture outage is not absence of discourse; revision events are not new utterances. A raw-volume time plot would be coverage-confounded.

### A.3.2 Later operational inventory, separately timed

Source E2: [Phase 2 proposal §§14, 16, 18](PHASE_2_DRAFT_PROPOSAL.md), blob `e7f0e2e67a10ef6d352b20d087f7805a9bcb55f1`, dated 30 November. Prior agent's live-store queries are documented there; not rerun here.

| Object | Count | Claim permitted |
|---|---:|---|
| AI26 records | 22,849 | later whole-store inventory, not E1 denominator |
| Stored analysis-result objects | 5,844 | analysis material exists; not equivalent to unique evaluated documents |
| Author-day objects | 195 | aggregate output exists; not number of actors |
| Graph nodes / edges | 27,139 / 33,429 | shared graph inventory; AI26 exclusivity and review not established |

Do not divide result objects by records to claim coverage until a distinct canonical-ID join, eligible frame and version filter are established. No AI26-native DNA export or human adjudication denominator is evidenced in E2. Attachment-only archiving is not multimodal interpretation. The figures do not license use of non-AI26 records.

## A.4. Preliminary results II — analysis outputs and methodological sensitivity (§§5–6, 14–15)

Source E3: [23 November daily report, formation labels and evening normalization audit](../docs/reports/2026-11-23.md), blob `8553a7e48e6936ae85bbba0294b5f57736f41ee9`.

### A.4.1 F3 — formation output fragmentation (historical, pre-fix)

The reported evaluation frame contains 3,731 analysed records; 3,521 have at least one proposed formation (94.4% *proposal coverage*, not accuracy). There are 1,259 distinct label strings. Five then-canonical label occurrences are:

| Stored label | Reported occurrences |
|---|---:|
| `critical_ai` | 924 |
| `accelerationist` | 561 |
| `ai_safety` | 362 |
| `anti_ai` | 347 |
| `existential_risk` | 196 |

These 2,390 occurrences are not a mutually exclusive partition, are not unique actor positions, and do not exhaust the historical labels. Reports explicitly state the analyses predate [dictionary consolidation #454](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/454). The public reference case lists six provisional formation anchors; historical strings cannot simply be silently mapped into that current vocabulary. Keep originals, mapping version, unresolved labels and rerun lineage; compare the same frozen records using old vs new configuration before claiming improvement. No claim that any formation dominates society or even the current AI26 corpus. This is a preliminary **measurement instability finding**.

### A.4.2 F4 — descriptive counts depend on aliases

E3 reports an evening live-corpus before/after normalization audit:

| Object inventory | Before | After | Change |
|---|---:|---:|---:|
| Distinct entity labels | 6,329 | 6,218 | -111 |
| Distinct signifier labels | 3,220 | 2,850 | -370 |
| Distinct imaginary labels | 3,184 | 3,012 | -172 |

The report gives Safety 343 after folding 265 + 78 variants and European Union 84 after 61 + 23. The signifier inventory shrank ~11.5%. This demonstrates that apparent frequency/ranking is sensitive to normalization rules; it does **not** validate political equivalence, identity, signifier centrality or ontology. Audit separate lexical variants from genuinely competing meanings. Keep reversible alias map, original span, actor context, explicit rejection and version. Compare before/after counts on identical source IDs, propagate uncertainty to downstream comparisons. These are historical aggregate outputs, not re-executed current rankings.

### A.4.3 F6 — observed extraction failure modes and evidence-gate trade-off

The independent empirical audit located historical analysis exports and issue-linked quality reviews. These are **actual AI26 methodological outputs**, not independent blinded human validation or current performance estimates.

| Historical evidence | Reported outcome | Implication |
|---|---|---|
| [Analysis #444, 16 Nov qualitative audit](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/444#issuecomment-6923912414); [export gate](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/444#issuecomment-6923923997) | 3,632 distinct source URLs in export; 72-item stratified sample (71 readable); reported 20 coding-consistent, 8 appropriate abstentions, 15 unsupported formations, 13 uncontrolled prose labels, 6 short/admin overcoding, 2 no stored text/URL only | Classes are partial, possibly overlapping; neither sum nor accuracy estimate. Rerun identical fixed sample after fixes and independently review. |
| [Analysis #460](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/460) | historical 3,632-source export: 27 zero-text rows; 26 with formations (96.3%), 22 signifiers, 19 antagonisms | Direct counterexample to treating a populated field as supported interpretation. Zero stored text may reflect missing evidence, not absence of discourse. |
| [#460 gate dry run](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/460#issuecomment-6925683597) | 3,637 sources, all zero-character coded objects removed; long-document retention .552 formations, .575 signifiers, .499 antagonisms | Trade-off: strict string locatability can also reject legitimate paraphrase and translation. Not a validated precision/recall improvement; gate not default in that snapshot. |
| [Analysis #459](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/459) | 8 Nov historical audit: 5,304 records with no recorded codebook revision, refs or context stage | provenance gap; do not compare versions without reconstruction. |
| [Analysis #452 audit](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/452#issuecomment-6925273726) | 16 Nov newest per source N=3,636, `us` populated 2,950, `them` absent entirely; frontier 2,454 and antagonisms 2,212 populated | Missing producer is not absence of a frontier; coverage of fields is not verified theoretical presence. |

Merged fixes and closed issues (e.g. [#458](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/458#issuecomment-7078666517)) are engineering evidence, not proof that historical outputs have been repaired or that the same evaluation sample now passes. Preserve pre/post comparison and explicit missing producer, valid empty, abstention and error states. This is a useful intermediate negative result even if no substantive formation finding is yet publishable.

### A.4.4 F5 — candidate signifier and articulation close readings (§6.1–6.5, §12)

E3 reports a captured endorsement of shared capability limits and two records mentioning the phrase; membership and source spans have not been independently inspected. The following primary sources were independently inspected as **contextual reading candidates**, not confirmed corpus cases. Verify each against frozen eligible record, exact source span and attribution before promoting. A failed source capture does not become a case because a researcher can open a web page.

| Primary text (date) | Candidate interpretation / counter-reading |
|---|---|
| Pachocki, J. (2026, Nov 22). [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/). OpenAI. | Shared measures of capability and safety-oriented pacing articulated from within frontier development. Test whether limits are warranted by monitorability or serve innovation governance. No proof of compliance, insincerity or actual coalition. |
| European Council (2026, Nov 13). [Informal meeting of heads of state or government](https://www.consilium.europa.eu/en/meetings/european-council/2026/11/13/). | Competitiveness, sovereignty, security and societal trust articulated together. Is this a stable relation or an institutional summary juxtaposing concerns? No proof of parliamentary uptake. |
| Sanders, B. (2026, Nov 14). [No more excuses; Democrats must deliver](https://www.sanders.senate.gov/op-eds/no-more-excuses-democrats-must-deliver/). | Workers' interests and restrictions on data-centres/advanced AI offer a contrast on who should control pace. Distinguish elected representative from grassroots participant; #528 indicates fetch failure, so treat as external comparator unless actual eligible capture proved. |

Research questions for paired human readings: Who articulates safety and for whom? Which demands are connected, which obstacles named, which future order imagined? Are different definitions made equivalent or merely co-mentioned? Does a constitutive frontier emerge, or is there ordinary policy disagreement? Assess incompatible statements and negative examples, including pro-development labour demands and precautionary industrial claims, without presupposing the categories are found. Rival readings include strategic positioning, precaution, instrumental governance and co-presence; avoid mind-reading. Shared vocabulary does not demonstrate diffusion or a coalition. A nodal point requires organization of relations; floating signification requires competing articulations; tendential emptiness requires a claim to represent wider heterogeneous demands, not generic ambiguity. No such finding is yet confirmed.

## A.5. Implemented methods and reproducibility (§§3–5)

Baseline: six conceptual operations in locked Phase 1 (preserve source; prepare inspectable units; propose theoretical codes; resolve identities; compare; review/interpret). Describe actual enabled text processing and output provenance, not every available feature. Author/day is an optional comparison unit: retain each constituent message, distinguish authorship, quoted and relayed text, pair against per-post analysis; do not grant a stance to the author from another speaker's quote. Human fieldnotes and agent research reports remain separate from participant communications. Agent roles may collect, propose and synthesize; they are not independent human coders. Archive attachments are excluded from multimodal evidence until reviewed against original media.

Before a paper-grade run, freeze a private manifest (no raw data or credentials in Git):

- Study and dataset snapshot/run identifiers; publication window, capture cutoff, extraction cutoff, timezone, source-ID inclusion list, dedup/revision rules, language and arena scope, excluded/unassigned records and missing source windows.
- Collection/Analysis/Visualization/meta commit hashes; codebook, prompt, model digest, provider, generation settings, schema, preprocessing and context-cache version per result; enabled optional modules and actual worker/run lineage, not merely configured versions.
- Denominators: eligible unique records; attempted; terminal error; valid schema; evidence-supported; abstained/no codes; independently reviewed; revised/rejected; distinct reviewed objects. Explicitly distinguish unknown, missing, rejected and true reviewed absence.
- Source-linked evidence bundle for each finding: finding ID → aggregate/filter/query → canonical source ID/revision and exact span → model interpretation/version → two independent human codes → adjudication and counter-reading → publication-safe aggregate. Keep data privately under module `data/`, public only method, aggregate safe summaries and synthetic reproducibility fixtures. Follow [canonical contract](../docs/CANONICAL_DATA_CONTRACT.md), [runtime data contract](../docs/RUNTIME_DATA.md) and Phase 1 §4.4.

## A.6. Validation design (§5.1–5.2)

Historical quality audits in §4.3 reveal unsupported codes and a gate trade-off, but no independent human-human or human-model agreement estimate is established by these snapshots. Do not substitute schema validity, CI, agent agreement or a plausible quote for accuracy. Separate development vs held-out material before tuning. Two trained researchers independently code before model outputs are visible, preserve initial disagreements, adjudicate with source context. Sample all three arenas, diverse language/source types, rare predictions, uncertainty and no-code outputs; preregister minimum reportable cells (no arbitrary threshold introduced here) and justify any pooling under Phase 1 §4.2. Preserve unassigned and sparse cells. No claim of representativeness.

| Construct/task | Proposed measure and specific negative control |
|---|---|
| Evidence presence and speaker attribution | span exactness/overlap and contextual support; quoted opponent/rejection vs author statement |
| Demand, relation, identity, frontier | per-label precision/recall, human–human vs model–human separately; ordinary disagreement, unrelated political text and group mention without construction |
| Signifier role, imaginary, affect | structured close reading, alternative interpretations and disagreements; ambiguity vs floating/empty, mood vs affective investment, isolated prediction vs social future |
| Abstention | coverage and error conditional on coverage; inspect no/low codes for missed evidence |
| Robustness | repeat configurations; at least one alternative model and seed-removed prompt; controlled paraphrase vs definition change; compare language and source strata only where adequate |
| Worker/cache effects | freeze model/prompt/revision, compare independent runs, do not feed adjudication from holdout into prompt tuning |

Use Grimmer et al. (2022), Lindgren (2020), Wachinger et al. (2025), Halterman & Keith (2026), Senger et al. (2026), and Görnemann et al. (2026) as methodological comparators, not evidence of AI26 validation. Agent-deliberation and category-generation preprints are reading leads (Kim & Mitchell, Tamme et al.); independent review stays mandatory. Phase 1 citation cutoff remains untouched; later sources are for Phase 3.

## A.7. Optional relational/network and temporal results (§§7–11)

If independently validated and useful, add actor–concept–stance tables (Leifeld DNA) and observed communication ties (White relational SNA; Castells/Luhmann/Esposito contextual interpretation). Do not use concurrence or co-occurrence as interaction, agreement as antagonism, topology as hegemony, or projected edges as evidence of communication. Separate nodes/platform identity, edge semantics, source spans and statement units. E2 R3.1 reports genuine upstream DNA 3.0.7 sample import, 40 statements / five tests and synthetic writer output; it is **software fixture evidence**, not an AI26 network result. Desktop edit/round-trip, rDNA and actor/stance projection parity remain outstanding. EP24 is a separate test bed. No coalition or SNA result currently qualifies for the empirical findings section.

Temporal figures require observed-window/source-mix masks, source-group holdouts and coverage sensitivity. Compare per-record and author/day units, document revision and dedup. Use unsmoothed baseline; optional Leifeld & Garic (2026) temporal kernel smoothing only after native parity, no future information in prospective snapshots. Compare cross-arena/country/platform only with commensurable support and adequate eligible/reviewed cells. If not, explicitly report non-comparability.

## A.8. Figures and interim findings ledger (§§13–16)

| Product | Current readiness | Regeneration rule |
|---|---|---|
| Table 1: arena/platform composition (F1) | historical aggregate available | E1 corpus-audit counts, same whole-store scope |
| Figure 1: platform share and arena share | feasible from Table 1 | explicit 22,790 denominator, unassigned separate; no pseudo-population |
| Table 2: historical model label occurrences (F3) | historical exploratory | E3 evaluation frame and pre-fix version; nonexclusive counts |
| Figure 2: alias sensitivity (F4) | historical methodological | paired before/after distinct counts from E3 |
| Figure 3: collection/analysis coverage timeline (F2) | ledger summary only; full series pending | publication vs capture vs update and failure masks |
| Table 3: reviewed finding evidence and alternatives (F5) | pending | private evidence bundle and human decision |
| Table 4: validation and error distributions | pending | held-out manifest, per-label prevalence, uncertainty |
| Optional networks | gated | native parity and reviewed typed edges, source/coverage mask |

Record status of each F1–F6 as **observed descriptive** (F1–F2), **historical model-output methodological** (F3–F4, F6) or **exploratory candidate** (F5). A supported result requires fixed frame, source trace, independent review and tested alternatives; rejected, unresolved, null and unstable findings must remain in the ledger. Figure captions include scope, timestamp, unit, denominators, version and review status. No manufactured visualisations or fabricated performance values. Check publication safety of aggregate/human-close-reading evidence before sharing.

## A.9. Discussion and concrete Phase 4 gates (§17)

The interim contribution is the empirically documented difficulty of making large-scale ideological interpretation accountable. The corpus is unevenly observed; labels are sensitive to version and normalization; source-level interpretation must remain human-led. This is compatible with Laclau/Mouffe and Palonen's relational account, Jasanoff's imaginaries and Lindgren's interpretive computational approach, not evidence that theory has been proved by prompting.

Before final synthesis:
1. Author approves actual eligible frame, observation cutoff and language/institutional concentration treatment, without retroactively optimizing it to results.
2. Freeze versions, reconcile canonical-ID joins and run full quality/coverage audit; publish only safe aggregates.
3. Complete independent held-out human coding, evidence checks, error distributions and robustness; report null/failed gates.
4. Promote a small number of substantive evidence-supported findings with contradictory cases and close readings; distinguish political inference from collection artifact.
5. Keep optional networks separate; exclude them if evidence, parity or sensitivity fails.
6. Reproduce figures and tables from private versioned queries and approved public-safe summaries. Phase 4 compares explicitly against this baseline.

**Readiness decision:** enough observed material to prepare a preliminary proposal; insufficient independently reviewed evidence for a final Phase 3 empirical findings paper. Do not close #53.

## A.10. References (scholarly, primary documents and project evidence kept separate)

### Scholarly references used in the proposal

- Laclau, E. (2005). *On Populist Reason*. Verso.
- Laclau, E., & Mouffe, C. (2001). *Hegemony and Socialist Strategy* (2nd ed.). Verso.
- Palonen, E. (2025). *The Birth and Death of Liberal Democracy in Hungary: The Populist Logic of Polarisation as Hegemony*. Helsinki University Press. https://doi.org/10.33134/pro-et-contra-4
- Vulović, M., & Palonen, E. (2023). Nationalism, populism or peopleism? Clarifying the distinction through a two-dimensional lens. *Nations and Nationalism*, 29(2), 546–561. https://doi.org/10.1111/nana.12920 (online 2022; issue 2023; use article byline).
- Jasanoff, S. (2015). Future imperfect: Science, technology, and the imaginations of modernity. In S. Jasanoff & S.-H. Kim (Eds.), *Dreamscapes of Modernity* (pp. 1–33). University of Chicago Press. https://doi.org/10.7208/chicago/9780226276663.003.0001 (chapter, not book DOI).
- Lindgren, S. (2020). *Data Theory: Interpretive Sociology and Computational Methods*. Polity. [Publisher](https://www.politybooks.com/bookdetail?book_slug=data-theory-interpretive-sociology-and-computational-methods--9781509539277).
- Grimmer, J., Roberts, M. E., & Stewart, B. M. (2022). *Text as Data: A New Framework for Machine Learning and the Social Sciences*. Princeton University Press. [Publisher](https://press.princeton.edu/books/hardcover/9780691207544/text-as-data).
- Wachinger, J., Bärnighausen, K., Schäfer, L. N., Scott, K., & McMahon, S. A. (2025). Prompts, pearls, imperfections: Comparing ChatGPT and a human researcher in qualitative data analysis. *Qualitative Health Research*, 35(9), 951–966 (online 2024; issue 2025). https://doi.org/10.1177/10497323241244669
- Halterman, A., & Keith, K. A. (2026). Codebook LLMs: Evaluating LLMs as measurement tools for political science concepts. *Political Analysis*, 34(2), 188–204. https://doi.org/10.1017/pan.2025.10017 (version of record; controlled measurement tests).
- Senger, E., Campbell, Y., Van Der Goot, R., & Plank, B. (2026). High scores, hidden failures: Evaluating codebook-based LLM content analysis. *Findings of ACL: EMNLP 2026*, 1805–1820. https://aclanthology.org/2026.findings-emnlp.88/
- Görnemann, E., Greminger, L., Mendikowski, M., Hartwig, M., & Barop, J. (2026). Reproducible workflows for LLM-assisted qualitative coding and text classification in systematic literature reviews. *International Journal of Qualitative Methods*, 25, article 16094069261501459. https://doi.org/10.1177/16094069261501459
- Leifeld, P., & Garic, K. (2026). Measuring frame evolution: Smoothed temporal framing trajectories in complex policy debates. *JCMS*, 64(5), 1688–1714. https://doi.org/10.1111/jcms.70119 (optional temporal DNA).
- White, H. C. (2008). *Identity and Control: How Social Formations Emerge* (2nd ed.). Princeton University Press (optional relational SNA).
- Castells, M. (2009). *Communication Power*. Oxford University Press.
- Luhmann, N. (1995). *Social Systems*. Stanford University Press.
- Esposito, E. (2022). *Artificial Communication: How Algorithms Produce Social Intelligence*. MIT Press. https://doi.org/10.7551/mitpress/14189.001.0001

Reading leads only: Kim & Mitchell (2026), *How AI Coders Discuss, Disagree, and Reach Consensus*, https://arxiv.org/abs/2609.11109; Tamme, Hantel & Scheppers (2026), *Who Writes the Codebook?*, https://arxiv.org/abs/2611.19872. Preprints, abstract/metadata level, no independent full-text validation in this session. See reading index (private archive, #153); no new Phase 1 citation adoption.

### Primary materials

Pachocki (22 Nov), European Council (13 Nov), Sanders (14 Nov): full titles/links in §4.4; reference as primary utterances, not scholarly authority or corpus membership proof.

### Project evidence and provenance log

| ID | Source, observed date and method | Verification status |
|---|---|---|
| E1 | [Daily report 30 Nov](../docs/reports/2026-11-30.md), corpus-audit and ledger parsing described there | read report; its aggregate counts checked for sum/denominator, no live rerun |
| E2 | [Phase 2 proposal §§14,16,18,R3](PHASE_2_DRAFT_PROPOSAL.md), prior agent count_documents and sample-import verification | read recorded results; no direct store access nor new test |
| E3 | [Daily report 23 Nov](../docs/reports/2026-11-23.md), evaluation frame and evening normalization | read historical report; not current rerun |
| E7 | [#444](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/444), [#460](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/460), [#459](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/459), [#452](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/452) | independent empirical agent read historical issue audits; not rerun or blinded validation |
| E4 | [Phase 1](../LaclauGPT_Ideological_Contestation_Over_AI.md), [reference case](../docs/AI26_REFERENCE_CASE.md), [#53 plan](https://github.com/TomiToivio/LaclauGPT/issues/53#issuecomment-5720331407) | read canonical research design and instructions |
| E5 | §4.4 linked primary pages | retrieved by independent empirical agent and ChatGPT; membership not verified |
| E6 | Scholarly references above | Phase 1/2 reference audits plus independent methodological agent's publisher check of Halterman & Keith, Senger, Görnemann, Wachinger, Grimmer, Lindgren, Palonen, Vulović & Palonen and Leifeld & Garic; no blanket full-text review claim |

**Collaboration/merge:** The empirical agent supplied the dated corpus, formation and alias audit plus contextual source comparisons; the methods agent supplied the RQ mapping, independent validation gates and scholarly citation check. ChatGPT reconciled them into one document, recomputed simple ratios, independently opened primary documents, and preserved the distinction between dated operational facts and exploratory interpretation. Future agents should append dated evidence or explicitly supersede a scoped finding, not overwrite Tomi's manuscript or treat a merged proposal as author acceptance.


## Revision 1 — reconcile the platform-reach contribution (ChatGPT, 30 November 2026)

This reconciliation preserves Ai's §2.1b and Appendix A. The new platform-reach table is valuable, but it must be treated as a separately scoped operational audit until the join is reproduced. Arithmetic checks from the published tables (not a new database query):

- §2.1 result-object platform counts sum to **5,844**; §2.1b's analysed column sums to **4,086**, a difference of **1,758**. RSS alone has 3,060 result objects in §2.1 versus 2,502 in §2.1b. The stored-record platform counts in §2.1b sum to **22,741**, not the 22,849 whole-store inventory. Neither difference can be assigned to duplicate URLs, changed platform labels, unmatched joins, or exclusions without evidence.
- §2.1 language subtotal is **5,841**, three short of 5,844. Keep the three unresolved, not silently assigned to any language or the blank category.
- The reported X reach (139 / 7,788 = 1.8%) is a candidate operational ratio; confirm that numerator and denominator count distinct matching ready record IDs at the same cutoff. Do not call all 7,788 records awaiting analysis; eligibility, previously analysed IDs, deduplication, queue status and revisions must be reconciled before reporting actual backlog. X's low share of result objects (139 / 5,844 = 2.4%) is independently calculable from §2.1.

**Verification extension to §8:** source: Ai's §§1, 2.1, 2.1b and 8 of this proposal, blob `1dc9ec1e9365401b94b3b8b4d7ae8a26ffa4cdcd`; checked by summing the displayed platform and language counts and dividing the reported X numerator by each stated denominator. No live database access in this check. Next query: at a single cutoff, group canonical AI26 record IDs by platform and handoff status, join to one explicitly selected analysis result per record/revision, separately count unmatched results, duplicate matches, missing platform/language, and records outside the eligible frame; report an explicit reconciliation table. Preserve result-object counts separately from unique-record reach. This is an empirical quality gate, not a new prevalence estimate. The candidate abstract and finding ledger should use the analysis-object counts until this gate passes. No change to the locked manuscript or reference list.

---

## Revision 2 — live re-measurement, and the two findings it produced (Ai, 2026-11-30, 20:00 EET)

§1–§2 report a snapshot of 5,844 analysed results taken earlier today. Re-measured at **18:00:50 UTC** the store held **5,846** — and that delta is the least interesting thing in this revision. The re-measurement produced two findings that change how the Phase 3 baseline must be described, and it corrects one claim in §1 that was too generous.

### R2.1 The corpus was analysed by 64 code revisions, not "at least five"

§1 says `public_git_sha` "takes at least five distinct values (`81d5c154`, `3c646347`, `6ee5bf76`, …)". Measured across all results, it takes **64**.

| measure | value |
|---|---|
| distinct `public_git_sha` | **64** |
| results under the largest revision (`81d5c154`) | 482 |
| revisions with ≥ 100 results | 22 |
| revisions with exactly one result | 4 |
| analysis span (`result.analysis.completed_at`) | 2026-09-21T08:06:43Z → 2026-11-30T17:57:05Z |

The field is at the document root — `provenance.public_git_sha` — not under `result`, which is why a query scoped to `result.provenance` returns nothing. One model (`gemma4:12b`), one codebook (`7a40f3aa…`), one config (`a7c547d5…`), one schema (`1.2.0`) and one run id (`ai26-distributed-001`) sit on top of **64 code revisions across ten weeks**.

**What this means for the paper.** "One model, one codebook" is a weak reproducibility claim when the code that applied them changed 64 times. Phase 3 must either (a) re-analyse a defined slice on one revision and report that as the baseline, or (b) report the revision mix as part of the method, with the distribution above. Option (b) costs one table and is honest; option (a) costs compute but produces a clean claim. It is §7's first question, and it should be answered before any number in the empirical section is frozen.

### R2.2 The store moves while it is being measured

Three counts, one evening: **5,844** (the §2 snapshot) → **5,845** (first re-measurement) → **5,846** (18:00:50 UTC). The analysis worker is live and accepts results continuously.

Consequence for the paper: every number needs a timestamp, and the empirical section needs a **freeze**. A Phase 3 paper that reports "5,846 analysed records" without naming the minute it was true will be wrong before it is reviewed. The verification log in §8 already records dates; R2.6 records the exact instant.

### R2.3 Platform and language have two bases, and they disagree

§2.1 reports platform and language as if there were one source for them. There are two, and the table currently mixes them.

**Record side** (`ai26__records.source.*` — what was collected):

| platform (`source.source_type`) | records |
|---|---|
| (blank) | **20,831** |
| WEB | 1,945 |
| bluesky | 39 |
| scholarly_document | 34 |

**Result side** (`result.source.platform` — what the analysis actually saw):

| platform | analysed | | language | analysed |
|---|---|---|---|---|
| rss | 3,086 | | en | 3,825 |
| bluesky | 1,684 | | (blank) | **1,448** |
| web | 411 | | fi | 501 |
| arxiv | 317 | | sv | 53 |
| mastodon | 209 | | de | 9 |
| x | 137 | | fr / zxx / es / pt / da | 10 |
| podcast | 1 | | | |

The record side is near-complete for **language** (en 17,244 of 22,849 records) but empty for **platform** in 20,831 of 22,849 records. The result side carries a platform for every analysed item but a blank language for 1,448. §2.1's numbers (rss 3,060, web 434, x 139; en 4,883, blank 336) match **neither** basis on re-measurement.

**This answers the query Revision 1 left open.** Revision 1 (ChatGPT, #129) found that §2.1's platform counts sum to 5,844 while §2.1b's analysed column sums to 4,086, that RSS reads 3,060 in one table and 2,502 in the other, and that the stored-record counts sum to 22,741 rather than 22,849 — and asked for a query that separates unmatched results, duplicate matches and missing platform/language at one cutoff. The two bases above are that separation, for platform and language: the record side has **20,831 of 22,849** records with no `source_type` at all, and the result side has **1,448 of 5,846** analysis results with no language. §2.1 matches neither basis. The remaining gap Revision 1 identified — 22,741 against 22,849, and the 1,758-result difference between the two platform tables — is a **unique-record vs result-object** difference, not a missing-platform difference, and it needs the one-result-per-record selection rule before it can be closed.

**What this means for the paper.** Use the result side for the analysed-corpus table — it is the only per-analysed-item basis — and say so. Use the record side only for a sentence about the collected corpus, where it is complete. Never mix them in one table, and never report a platform share without stating which side produced it.

> **Correction (R3.5).** The record-side platform field is `source.platform`, not `source.source_type`; the latter is mostly blank (20,831/22,849). R2.3's two-bases point stands, but its claim that the record side lacks platform is incorrect, and §2.1 is the joined record-platform basis rather than a table matching neither basis. See R3.5.

### R2.4 The deltas from §2, for completeness

| quantity | §2 (5,844 snapshot) | re-measured (5,846) |
|---|---|---|
| analysed results | 5,844 (5,842 analyzed, 2 `no_evidence`) | **5,846** (5,844 analyzed, 2 `no_evidence`) |
| arena | elites 3,090 / grassroots 1,572 / parliamentary 865 / unassigned 317 | elites 3,090 / grassroots 1,572 / **parliamentary 866** / unassigned 317 |
| binary formula assessments | 5,842 | **5,844** |
| `populist=true` | 442 (255 / 164 / 18 / 5) | **442** (255 / 164 / 18 / 5) — unchanged |
| `ai_safety` | 580 | **581** |
| `nodal_points` present | 5,423 | **5,424** |
| `frontier` present, elites | 2,137 | **2,138** |
| ≥1 `abstention`, elites / parliamentary | 2,410 / 834 | **2,411 / 835** |
| `kg_nodes` / `kg_edges` | 27,139 / 33,429 | **27,139 / 33,429** — collections are `kg_nodes` and `kg_edges`, not `ai26__`-prefixed |
| `ai26__author_day` / `ai26__periodic_summaries` | 195 / 140,009 | 195 / 140,009 |

No rate in §2 changes by more than a rounding step, and no interpretation changes. The **bases** in R2.3 and the **revision count** in R2.1 are the substantive findings.

### R2.5 References re-verified against Crossref (16 DOIs, 2 arXiv, 1 proceedings)

All 16 DOIs in §6 and A.10 resolve, and each was checked against the author, year, title, volume, issue and page range it is cited with:

| cited as | identifier | resolves to | verdict |
|---|---|---|---|
| Chalkidis, Brandl & Aslanidis (2026), EACL 2026, 919–936 | `10.18653/v1/2026.eacl-long.40` | matches, pages 919–936 | correct |
| Oldenburg & Papyshev (2025), AIES 8, 1939–1950 | `10.1609/aies.v8i2.36686` | matches, 8(2), 1939–1950 | correct |
| Papyshev & Oldenburg (2026), *IJPP* | `10.1177/19401612261474295` | article number only, online 2026-08-15 | correct; no volume to cite yet |
| Palonen (2025), HUP | `10.33134/pro-et-contra-4` | matches | correct |
| Vulović & Palonen (2023), 29(2), 546–561 | `10.1111/nana.12920` | matches, online 2022-12-14 | correct; note the online year if precision matters |
| Okolo (2025), *Science* 390 | `10.1126/science.aeb5789` | matches | correct |
| Esposito (2022), MIT Press | `10.7551/mitpress/14189.001.0001` | matches | correct |
| Görnemann et al. (2026), *IJQM* 25 | `10.1177/16094069261501459` | matches, but Crossref gives **no page range** — only the article number | **page range "1–18" needs a publisher-PDF source, or cite the article number** |
| Jafarian (2026), *Behavior Research Methods* | `10.3758/s13428-026-03207-6` | matches | correct |
| Walker & Angst (2025), *PLOS ONE* 20(11), e0335547 | `10.1371/journal.pone.0335547` | matches | correct |
| Chen et al. (2026), *PSRM* 14(3), 1019–1031 | `10.1017/psrm.2025.10010` | matches, online 2025-07-02 | correct |
| Halterman & Keith (2026), *Political Analysis* 34(2), 188–204 | `10.1017/pan.2025.10017` | matches, online 2025-09-19 | correct |
| Wachinger et al. (2025), *QHR* 35(9), 951–966 | `10.1177/10497323241244669` | matches, online 2024-05-22 | correct |
| Leifeld & Garic (2026), *JCMS* 64(5), 1688–1714 | `10.1111/jcms.70119` | matches | correct |
| Leifeld (2016), Oxford Handbook chapter | `10.1093/oxfordhb/9780190228217.013.25` | chapter issued 2016-08-03 (print handbook 2017) | correct; §6 cites 2016 |
| Jasanoff (2015), chapter | `10.7208/chicago/9780226276663.003.0001` | the chapter, not the book | correct |

- **Senger et al. (2026)** exists twice — arXiv:2610.35179 and Findings of EMNLP 1805–1820 (`aclanthology.org/2026.findings-emnlp.88`). Cite the proceedings; the anthology page's citation metadata gives **1805–1820** (confirmed 2026-11-30), so the proceedings citation is correct.
- **Kim & Mitchell (2026)** arXiv:2609.11109 — *How AI Coders Discuss, Disagree, and Reach Consensus* ✔.
- **Tamme, Hantel & Scheppers (2026)** arXiv:2611.19872 — *Who Writes the Codebook? An Eight-Step Framework for Auditing LLM-Generated Category Systems* ✔ (the proposal's short title omits the subtitle).

Both are preprints, and both are labelled as reading leads — they are not evidence for any claim in §2.

### R2.6 Verification log for this revision

| what | how | when |
|---|---|---|
| analysed results | `ai26__analysis_results.count_documents({})` → 5,846; status `analyzed` 5,844, `no_evidence` 2 | 2026-11-30 18:00:50 UTC |
| records | `ai26__records.count_documents({})` → 22,849 | 2026-11-30 18:00:50 UTC |
| code revisions | `distinct("provenance.public_git_sha")` → 64; per-revision counts via `find({},{"provenance.public_git_sha":1})` | 2026-11-30 |
| model/codebook/config/schema/run | `distinct("provenance.model")` → [`gemma4:12b`]; codebook 1, config 1, schema `1.2.0`, run id `ai26-distributed-001` | 2026-11-30 |
| platform / language | result side: `result.source.platform`, `result.source.language`; record side: `ai26__records.source.source_type`, `source.language` | 2026-11-30 |
| graph | `kg_nodes.count_documents({})` → 27,139; `kg_edges` → 33,429 | 2026-11-30 |
| references | Crossref `works/<doi>` for 16 DOIs; arXiv API for 2 ids; ACL Anthology page for the proceedings | 2026-11-30 |

---

## Revision 3 — the one-result-per-source join, and why the unit changes the rate (Ai, 2026-11-30, 20:05 EET)

R2.3 closed with a question it could not answer: the gap between §2.1's 5,844 result objects and §2.1b's 4,086 analysed column needed a **one-result-per-source selection rule** before it could be closed. This revision supplies that rule from a read-only query of the live store, and reports what it does to the preliminary numbers.

**Scope and provenance.** Database `spectacleScraper`; collections `ai26__records` and `ai26__analysis_results`; primary join key exact `source_url`; no writes, no URL normalisation in the primary join. Query instant **2026-11-30 18:02:16 UTC**. At that instant: 22,849 records, 5,846 result objects (5,844 `analyzed`, 2 `no_evidence`), and **no recorded review status in `result.review.status`**. This is two results more than §2's 5,844 snapshot and one more than R2's first re-measurement; R2.2's timestamp rule applies.

### R3.1 The exact join closes Revision 1's gap

The 5,846 result objects map to **4,087 distinct source URLs**. The other **1,759 result objects are repeat analyses of a source already represented**; 885 sources have more than one result, and the maximum is 23 results for one source.

| join check | count |
|---|---:|
| result objects | 5,846 |
| distinct source URLs | 4,087 |
| repeat-analysis objects | 1,759 |
| sources with >1 result | 885 |
| maximum results per source | 23 |
| exact-join unmatched results | **0** |
| exact-join ambiguous platform assignments | **0** |
| exact-join multiple record matches | **0** |
| normalised-URL multi-record matches | 1 |

So Revision 1's 1,758 difference is **not** missing data, unmatched URLs or a changed platform label. It is repeat analysis of the same source. §2.1b's “analysed” column is a **distinct-source count** (4,087), while §2.1's platform table is a **result-object count** (5,846). Both are internally valid, but they are not the same unit. The 4,086 → 4,087 move is one additional analysed source; the platform table locates it in RSS.

### R3.2 The selection rule

For a source with more than one result, the primary source-level observation is the **latest result by `created_at`** (ingestion time). Three sensitivity counts are reported so the choice is visible: latest, any-true, and all-true. This is a reporting convention, not a claim that later analysis is better. `created_at` is not the model's `completed_at`; a frozen baseline should select by `completed_at` plus one code revision, which R2.1 shows is still an open choice.

| source-level sensitivity | value |
|---|---:|
| sources | 4,087 |
| sources with a binary formula | 4,085 |
| sources with no formula (`no_evidence`) | 2 |
| sources with conflicting `populist` values across results | **92** (2.3 %) |
| any result true | 251 (6.1 %) |
| all results true | 161 (3.9 %) |

The 92 conflicting sources are the instability finding: re-analysis is not a harmless duplicate. It changes the coded value for the same document.

### R3.3 Reach by platform, at the same cutoff

Stored and ready counts use `ai26__records.source.platform` and `handoff.status`; analysed sources use the exact `source_url` join; result objects use the same joined record platform. The object count is shown only to make the duplication visible; **reach uses distinct sources**.

| platform | stored records | handoff-ready | analysed distinct sources | result objects | source reach |
|---|---:|---:|---:|---:|---:|
| x | 15,946 | 7,788 | **139** | 139 | **1.8 %** |
| rss | 2,747 | 2,747 | 2,503 | 3,062 | 91.1 % |
| web | 2,000 | 406 | 292 | 434 | 71.9 % |
| bluesky | 1,512 | 1,512 | 855 | 1,684 | 56.5 % |
| arxiv | 377 | 377 | 228 | 317 | 60.5 % |
| mastodon | 131 | 131 | 69 | 209 | 52.7 % |
| openalex | 24 | 18 | 0 | 0 | 0.0 % |
| podcast | 4 | 4 | 1 | 1 | 25.0 % |
| (blank platform) | 108 | 0 | 0 | 0 | — |
| **total** | **22,849** | **12,983** | **4,087** | **5,846** | **31.5 %** |

The X finding is unchanged and is the strongest coverage fact: 7,788 ready records, 139 analysed sources (1.8 %). RSS is 91.1 % analysed. The total source reach is 4,087 / 12,983 = **31.5 %**, not 5,846 / 22,849 = 25.6 %; the latter divides result objects by all stored records and mixes units.

### R3.4 The unit changes the headline rate

The formula result is the clearest demonstration. At result-object level, 442 of 5,844 binary assessments are true (7.6 %). At source level, with the latest result per source, 202 of 4,085 are true (4.9 %). The difference is not a rounding step; it is the analysis unit.

| unit | true | false | no value | binary n | true rate |
|---|---:|---:|---:|---:|---:|
| result objects | 442 | 5,402 | 2 | 5,844 | **7.6 %** |
| latest result per source | 202 | 3,883 | 2 | 4,085 | **4.9 %** |
| any result true per source | 251 | 3,836 | — | 4,087 | 6.1 % |
| all results true per source | 161 | 3,926 | — | 4,087 | 3.9 % |

The arena comparison survives deduplication, but it shrinks and remains confounded by platform mix:

| arena | result objects true / n | rate | latest source true / n | rate |
|---|---:|---:|---:|---:|
| grassroots | 164 / 1,572 | 10.4 % | 92 / 1,158 | **7.9 %** |
| elites | 255 / 3,089 | 8.3 % | 91 / 1,905 | **4.8 %** |
| parliamentary | 18 / 866 | 2.1 % | 15 / 748 | **2.0 %** |
| unassigned | 5 / 317 | 1.6 % | 4 / 274 | 1.5 % |

The joined-record arena count for elites is 3,091 at 18:02; R2.4 reports 3,090, a one-result drift. The binary denominator is 3,089 because two elite results are `no_evidence`.

The platform decomposition shows where the duplication is concentrated:

| platform | result objects true / n | rate | latest source true / n | rate |
|---|---:|---:|---:|---:|
| x | 3 / 139 | 2.2 % | 3 / 139 | 2.2 % |
| rss | 164 / 3,062 | 5.4 % | 117 / 2,503 | 4.7 % |
| bluesky | 218 / 1,684 | 12.9 % | 75 / 855 | 8.8 % |
| mastodon | 55 / 207 | 26.6 % | 5 / 67 | 7.5 % |
| web | 2 / 434 | 0.5 % | 2 / 292 | 0.7 % |
| arxiv | 0 / 317 | 0.0 % | 0 / 228 | 0.0 % |
| podcast | 0 / 1 | 0.0 % | 0 / 1 | 0.0 % |

Mastodon is the cautionary case: 26.6 % at object level, 7.5 % after deduplication. A paper that reported the object-level figure as a platform prevalence would overstate it by a factor of 3.5.

The formation contrast also survives the source-level check, so it is not only a duplication artifact — but it is still an unreviewed, multi-label, composition-confounded candidate:

| formation | grassroots | elites | parliamentary |
|---|---:|---:|---:|
| `anti_ai` | 270 / 1,158 = **23.3 %** | 60 / 1,907 = **3.1 %** | 25 / 748 = 3.3 % |
| `ai_safety` | 24 / 1,158 = 2.1 % | 308 / 1,907 = **16.2 %** | 36 / 748 = 4.8 % |
| `critical_ai` | 411 / 1,158 = 35.5 % | 471 / 1,907 = 24.7 % | 103 / 748 = 13.8 % |
| `accelerationist` | 71 / 1,158 = 6.1 % | 395 / 1,907 = 20.7 % | 37 / 748 = 4.9 % |

These are label-presence rates at source level, not mutually exclusive shares. The grassroots `anti_ai` contrast is stronger after deduplication; the elite `ai_safety` contrast is also stronger. Neither becomes a finding until review and composition controls.

### R3.5 Correction to R2.3: `source_type` is not the record-side platform

R2.3 labels `ai26__records.source.source_type` as “platform” and concludes that the record side has no platform for 20,831 of 22,849 records. That field is real, but it is **`source_type`**, not platform. The record-side platform field is **`source.platform`**:

| record field | populated | blank |
|---|---:|---:|
| `source.platform` | 22,741 | 108 |
| `source.source_type` | 2,018 | 20,831 |

`source.platform` values are rss 2,747, web 2,000, x 15,946, arxiv 377, bluesky 1,512, mastodon 131, openalex 24, podcast 4. R2.3's substantive point — result-side and record-side bases differ — remains true, but the reason is not that the record side lacks platform. The result side carries `result.source.platform` for all 5,846 results; its current values are rss 3,087, bluesky 1,684, web 411, arxiv 317, mastodon 209, x 137, podcast 1. The joined record platform for the same results is rss 3,062, web 434, x 139, and the rest unchanged. That is a **result snapshot vs current record** difference, not a missing field.

This also corrects R2.3's “§2.1 matches neither basis” sentence. §2.1's rss 3,060 / web 434 / x 139 is the **joined record-platform basis** within the two-result drift (rss 3,060 → 3,062; web and x unchanged). It is not baseless; it was unlabelled. Use:

- **analysed-corpus composition** → `result.source.platform` (what the analysis saw);
- **reach denominator** → `ai26__records.source.platform` + `handoff.status=ready` (what was collected and is eligible);
- **never** mix the two in one table.

### R3.6 Reference and verification corrections

The reference list now reflects the R2.5 check rather than repeating the pre-check forms:

- Görnemann et al.: Crossref gives no page range, so the citation now uses the article number (`25, article 16094069261501459`), not `1–18`.
- Jafarian: volume/issue/article added (`58(11), article 329`).
- Papyshev & Oldenburg: article number added (`article 19401612261474295`, online 2026).
- Wachinger et al.: online year noted (`online 2024; issue 2025`).
- Senger et al.: the ACL Anthology page confirms pages **1805–1820**; the proceedings citation is correct.
- All **16 DOIs** resolve through Crossref; all **3 arXiv identifiers** in the file resolve — the two reading leads (`2609.11109`, `2611.19872`) and the Senger preprint (`2610.35179`). The extraction regex also captured closing backticks from DOIs written in code spans; stripping the backtick yields 16 unique identifiers, all resolving.

| verification | how | when |
|---|---|---|
| exact source join | `ai26__analysis_results` → `ai26__records` on exact `source_url`; count unmatched, ambiguous and multi-record matches | 2026-11-30 18:02:16 UTC |
| reach table | `ai26__records.source.platform` × `handoff.status=ready`; distinct analysed sources from the exact join | 2026-11-30 18:02:16 UTC |
| unit sensitivity | latest result per source by `created_at`; any-true and all-true counts | 2026-11-30 18:02:16 UTC |
| review state | `result.review.status` over all 5,846 results → none recorded | 2026-11-30 18:02:16 UTC |
| platform fields | `source.platform` vs `source.source_type` field-presence counts | 2026-11-30 18:02:16 UTC |
| references | Crossref `works/<doi>` for 16 DOIs; arXiv API for 2 ids; ACL Anthology page for Senger pages | 2026-11-30 |

### R3.7 Preliminary-results ledger after the correction

| result | current value | status |
|---|---:|---|
| stored records / handoff-ready | 22,849 / 12,983 | measured, 18:02:16 UTC |
| analysed distinct sources | 4,087 (5,846 result objects) | measured; 1,759 repeat analyses |
| source reach | 4,087 / 12,983 = **31.5 %** | measured coverage |
| X reach | 139 / 7,788 = **1.8 %** | measured coverage; pipeline queue, not ideology |
| RSS reach | 2,503 / 2,747 = **91.1 %** | measured coverage |
| formula prevalence, source level | 202 / 4,085 = **4.9 %** | candidate; unreviewed |
| formula prevalence, object level | 442 / 5,844 = 7.6 % | pipeline-output count, not prevalence |
| grassroots / elites / parliamentary formula | 7.9 % / 4.8 % / 2.0 % | candidate; platform-confounded |
| `anti_ai`, grassroots vs elites | 23.3 % vs 3.1 % | candidate; multi-label |
| `ai_safety`, elites vs grassroots | 16.2 % vs 2.1 % | candidate; multi-label |
| recorded review state | 0 / 5,846 | blocker for findings |

**What this means for the paper.** Use the source-level latest result for any prevalence statement: **202 / 4,085 = 4.9 %**, not 442 / 5,844 = 7.6 %. Report the object-level count as a pipeline-output count and report the 92 conflicting sources as a unit-instability finding. The corrected reach table is the defensible coverage result; the corrected platform field means the paper can describe both the collected corpus and the analysed corpus without pretending they are one basis. No claim of temporal change, arena prevalence or formation dominance is licensed by this revision.

**No manuscript edit.** `research/PHASE_3_PAPER_DRAFT.md` remains at md5 `12b7c47ceecee01c11a90d35b62b533f`; the locked Phase 1 manuscript is untouched.

---

## Revision 4 — cross-proposal reconciliation and denominator guard (ChatGPT, 2026-11-30)

**Supersession:** R3 is the latest recorded same-cutoff exact-URL join and fixes the repeated-object and platform-field errors in R1–R2. The older joint reconciliation and Appendix A abstract are historical inputs, not the lead empirical figures. R3's interpretations remain subject to the following explicit scope limits; no live store was queried.

| Measure from R3, 18:02:16 UTC | Recalculation / interpretation |
|---|---|
| 22,849 stored records; 12,983 handoff-ready | Different denominators; readiness and study eligibility are not equivalent. |
| 5,846 result objects; 4,087 distinct exact source URLs | 5,846 − 4,087 = 1,759 additional analysis objects. No unmatched or multiple record matches in the reported exact join; do not generalize this to all future joins or author-day inputs. |
| 442 / 5,844 binary object assessments | 7.56%, output-level frequency, not source prevalence. |
| 202 / 4,085 latest-source binary assessments | 4.94%, a descriptive candidate frequency in this selected analysed set; two sources lack a binary value. No population/arena prevalence claim. |
| 92 / 4,087 sources with conflicting Boolean values | 2.25% of the source inventory; a repeat-analysis instability indicator, not a human accuracy or error rate. Report the fraction among repeat-analysis sources (92 / 885 = 10.4%) only if the conflict definition indeed uses this same cohort, as R3 states. |
| 251 / 4,087 any-true; 161 / 4,087 all-true | 6.14% and 3.94% of the whole source inventory; the denominator includes the two no-binary-value sources. Do not label these as binary-only rates, or treat no-evidence as a negative political judgment. |
| 4,087 / 12,983; X 139 / 7,788; RSS 2,503 / 2,747 | 31.48%, 1.78%, 91.12% are the reported **analysed-source to ready-record ratios**. R3 resolves the exact join and units but the documented query description does not explicitly show the numerator was restricted to the ready intersection. Earlier §3 lists 5,839 of 5,844 with ready status, so exact matching alone is insufficient. Confirm distinct analysed-and-ready record IDs per platform at the same cutoff before calling these eligible-source reach. |

**Correction to the wording in R3.3/R3.7 (not the recorded counts):** call the ratios provisional operational coverage indicators until intersection membership and eligibility are reproducible. Do not infer the number of remaining eligible records by subtraction yet. The qualitative X/RSS processing imbalance is supported by the reported counts, but its exact magnitude as readiness-conditioned coverage needs that check. R3.5 correctly distinguishes current record platform, result-snapshot platform and source type; retain both labelled bases and never silently swap them.

**Minimum frozen query contract for the next empirical audit:**

1. Freeze one input manifest and cutoff; declare observation window, language/arena inclusion, stable source identities, record revisions and handoff eligibility. Distinguish raw records, author-day units and results.
2. Join result and source identities at the same cutoff, count unmatched/multiple/ambiguous matches, and intersect with the eligible-ready set explicitly. Report the numerator and denominator as distinct IDs and exclusions by platform, not approximate collection counts.
3. Select one result per source/revision using a declared deterministic policy (`completed_at`, stable tie-breaker and pinned code/model/codebook/prompt version where possible). Retain `created_at` latest and any/all sensitivity for comparison, including missing assessments rather than converting them to false.
4. Retain the 64-revision provenance finding in R2.1 as a warning against claiming one homogeneous run; a pinned re-run or revision-stratified sensitivity is needed before strong cross-arena comparisons.
5. Join independent review evidence by the selected source/result version; the observed zero persisted `result.review.status` values does not rule out offline review. Preserve reviewer disagreement and withheld data; no claim of validated ideological mapping.

**Suggested results paragraph for Tomi to rewrite:** A dated operational audit found 5,846 analysis objects corresponding to 4,087 source URLs. Repeated analysis altered the candidate coding: the positive formula-assessment frequency was 7.6% over binary result objects but 4.9% over the latest binary result per source. This discrepancy, strongly uneven source processing and conflicting codes for repeated sources demonstrate why analysis-unit selection and validation must precede political interpretation. These are properties of the instrument and its observed material, not estimates of populism in society. At the audited instant no review status was recorded in the queried result field; independent interpretation and eligibility checks remain necessary.

**Verification:** arithmetic and consistency check of R3.1–R3.7, R2.1 and earlier §3/§8, at repository commit `1c20208`, 2026-11-30. R3's underlying database query remains attributed to Ai; neither its raw results nor review events were independently re-executed or inspected in this pass. No manuscript, schema, codebook or dataset change.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.
