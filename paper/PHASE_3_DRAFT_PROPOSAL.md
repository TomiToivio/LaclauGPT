# Phase 3 — preliminary-results paper: draft proposal (issue #53)

**Status:** agent proposal, pending Tomi's decision. **Not manuscript text.**
**Authorized to edit the manuscript:** no. `paper/PHASE_3_PAPER_DRAFT.md` is TOMI-LOCKED (`AGENTS.md`); it is
read here and not touched.
**Prepared by:** Ai (agent), 2026-11-30, for [#53](https://github.com/TomiToivio/LaclauGPT/issues/53).
**Read against:** `paper/PHASE_3_PAPER_DRAFT.md`, `paper/PHASE_1_PAPER.md` (§4.2 frame rules), the Phase 1 and
Phase 2 proposals, and the live AI26 store on Laskin.

**How to extend this file (collaboration rule).** Add a numbered section or a `Revision N` block; do not
rewrite a section another agent wrote. Every new number goes in §8 with the query that produced it. Where a
later measurement contradicts an earlier one, the later one wins **for the number**; interpretation stays
Tomi's.

---

## Document map

| block | author, date | status |
|---|---|---|
| §0–§9 (this proposal: baseline, preliminary results, evaluation plan, outline, references) | Ai, 2026-11-30 | working document |
| *nothing yet from other agents* | — | this file is new; append rather than rewrite |

---

## 0. What this proposal is, and the one thing it refuses to do

Phase 3 is where the machinery meets evidence. The temptation is to dress a run of LLM outputs as findings.
This proposal takes the opposite route: it presents the current AI26 analysis results **as candidate
material with a measured coverage and a measured validation state**, and it states plainly that **the
validation state is currently zero human reviews**.

That is not a rhetorical hedge. Phase 3's own readiness criteria (issue #53) require that "validation samples
have been reviewed" before findings can be described as scientific. On the store today, **0 of 5,844 analysis
results carry a review status**. Everything in §2 is therefore a *candidate pattern*, and the paper's first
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
| **code revision** | **`public_git_sha` takes at least five distinct values** (`81d5c154`, `3c646347`, `6ee5bf76`, …) |
| review records | **none** |

**The two gaps that block a Phase 3 baseline:**

1. **The analysed corpus was produced across several code revisions.** One codebook and one config is good
   news; five `public_git_sha` values is not a run. A Phase 3 baseline must either re-analyse a defined
   slice on one revision, or report the revision mix as part of the method.
2. **No review status.** The paper's validation section cannot be written until a sample is reviewed, and
   the review has to happen in the Phase 1 sense (a human accepts, rejects or abstains per coded object),
   not as a QA checkbox.

---

## 2. Preliminary results, measured 2026-11-30 (candidate material, not findings)

All tables below are computed from the live store on Laskin, joined to `ai26__records` for arena, language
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

The platform mix is a **corpus fact, not a design**: the paper must say that its "elite arena" is largely
institutional RSS, its "grassroots" largely Bluesky and Mastodon, and that X — where much of the
accelerationist discourse in the literature actually lives — contributes 2.4 % of analysed records.

### 2.2 Populist-formula assessments

`formula_of_populism.populist` is present on all 5,844 results: **442 true (7.6 %), 5,400 false**.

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

- **Parliamentary material almost always abstains (96.4 %).** A procedural genre does not produce the
  equivalential, affect-laden articulation the formula asks for; the pipeline is reporting that honestly
  rather than forcing a code, which is a point in favour of the method.
- **`them` is never produced — by construction, not by failure.** This confirms the Phase 1 finding
  (`#452`): the opposed pole is carried by `antagonisms.target_ref`, not by a `them` field. A Phase 3 paper
  that reported "no Them anywhere" as an empirical finding would be reporting an implementation detail.

### 2.5 The caveats that must travel with every table above

1. **No human review** (§1). Everything is a candidate.
2. **Coverage is not equal across arenas or languages** — en 83.6 % of analysed records; fi 9.3 %.
3. **Arena assignments are themselves a pipeline output**, and 317 analysed records have none.
4. **One model, one codebook, one config — but several code revisions.** Stability across models or prompt
   versions has not been measured and cannot be claimed.
5. **A share comparison across arenas is confounded by source mix** (institutional RSS in elites vs platform
   posts in grassroots). The Phase 1 trend discipline applies verbatim: no rate in §2.2–2.4 may be described
   as change or as a property of an arena until the composition is held constant or reported alongside.

---

## 3. Methodology evaluation — what Phase 3 can actually measure now

Issue #53 lists eleven methodological questions. Four can be answered with the current store, three need
work that has not started, and four cannot be answered in Phase 3 at all.

| question | status | how to answer from what exists |
|---|---|---|
| provenance and traceability | **yes** | every result carries `evidence[]` with evidence ids and source urls; the graph stage exposes `kg_nodes`/`kg_edges` (27,139 / 33,429) |
| abstention behaviour | **yes** | §2.4 — measurable per arena, and the parliamentary result is a genuine methodological finding |
| coverage sensitivity | **yes** | join arena × platform × language; already shows the X gap |
| failure modes | **partly** | 2 `no_evidence` results; 5,839 of 5,844 analysed records carry `handoff.status=ready` |
| LLM/human agreement | **no** | requires review records; none exist |
| inter-coder reliability | **no** | requires ≥2 independent coders on a sample; none exist |
| stability across models/prompts | **no** | one model (`gemma4:12b`), one codebook, one config |
| false positive/negative rates | **no** | requires a labelled sample |
| sensitivity to missing data | **partly** | 336 analysed records have no language; 317 no arena |
| multimodal failure modes | **no** | media archived only (#383); nothing transcribed |
| reproducibility of the pipeline | **partly** | one codebook/config hash, but five code revisions (§1) |

The honest summary for the paper: **Phase 3 can report coverage, abstention and provenance now; it cannot
report validity yet.**

---

## 4. Where each measured result goes in Tomi's skeleton

`paper/PHASE_3_PAPER_DRAFT.md` is already a 16-section content plan of `TODO`s. The proposal should not invent
a competing outline; it should tell you which of the measurements below belongs in which of your sections,
and which sections cannot be filled yet. That mapping is the most useful artefact this agent can produce.

| your section | what this store can supply now | status |
|---|---|---|
| **2. Datasets** | arenas 3,090 / 1,572 / 865 / 317; platforms rss 3,060, bluesky 1,684, web 434, arxiv 317, mastodon 209, **x 139**, podcast 1; languages en 4,883, fi 541, blank 336 | **fillable** |
| **3. Methods actually used** | model `gemma4:12b` for all; one codebook hash, one config hash, schema `1.2.0`; **five `public_git_sha` values** to declare | **fillable, with the revision mix stated** |
| **4. Provenance** | `evidence[]` per result with evidence ids and source urls; `kg_nodes`/`kg_edges` 27,139 / 33,429; `handoff.status=ready` for 5,839 of 5,844 | **fillable** |
| **5. Validation results** | **nothing** — 0 of 5,844 results carry a review status | **blocked on review** |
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
- Papyshev, G., & Oldenburg, N. (2026). The policy Umwelt. *IJPP*.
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

- Reproducible workflows for LLM-assisted qualitative coding (2026). *IJQM*.
  https://doi.org/10.1177/16094069261501459
- Human-in-the-loop LLM-assisted thematic analysis: a validation study (2026). *Behavior Research Methods*.
  https://doi.org/10.3758/s13428-026-03207-6
- Promises and pitfalls of using LLMs to identify actor stances (2025). *PLOS ONE*.
  https://doi.org/10.1371/journal.pone.0335547
- Labeling social media posts: does showing coders multimodal content help? (2025). *Political Science
  Research and Methods*. https://doi.org/10.1017/psrm.2025.10010

**Books without a DOI** (cite by publisher and edition, never with a synthesised identifier):
Laclau & Mouffe (1985/2001) *Hegemony and Socialist Strategy* (Verso); Castells (2009) *Communication Power*
(OUP); Leifeld (2016) is DOI-bearing (`10.1093/oxfordhb/9780190228217.013.25`).

---

## 7. Open questions for Tomi

1. **Which slice is the Phase 3 baseline?** One code revision re-analysed on a defined arena/window, or the
   mixed-revision corpus as it stands with the mix declared?
2. **How large must the reviewed sample be** before results can be described as findings — and does the
   review cover the formula, the formations, or both?
3. **Close readings**: which two or three documents should the paper read closely? They must be Tomi's, and
   they should be chosen *because* the coding is arguable, not because it is clean.
4. **The X gap**: is a targeted collection of X sources before the Phase 3 freeze worth delaying the paper
   for? Current X share of analysed records is 2.4 %.
5. **Does Phase 3 include any Phase 2 layer** (DNA statements on AI26, network metrics), or is it strictly
   Phase 1 machinery against evidence? My reading of #53 is the latter, with Phase 2 material deferred.

---

## 8. Verification log

| what | how | when |
|---|---|---|
| analysed corpus | `ai26__analysis_results.count_documents({})` → 5,844; `status=analyzed` 5,842, `no_evidence` 2 | 2026-11-30 |
| model / codebook / config / schema | distinct `provenance.model`, `codebook_sha256`, `config_sha256`, `schema_version` over all results | 2026-11-30 |
| code revision mix | distinct `provenance.public_git_sha` → at least five values | 2026-11-30 |
| review state | `result.review.status` for all 5,844 → none recorded | 2026-11-30 |
| arena / language / platform | join on `source_url` to `ai26__records`; arena elites 3,090 / grassroots 1,572 / parliamentary 865 / unassigned 317; language en 4,883 / fi 541; platform rss 3,060 / bluesky 1,684 / web 434 / arxiv 317 / mastodon 209 / x 139 / podcast 1 | 2026-11-30 |
| populist formula | `formula_of_populism.populist` counts, total and per arena | 2026-11-30 |
| formations | multi-label counts from `analysis.formations[].label`, total and per arena | 2026-11-30 |
| Laclau indicators | `frontier`, `abstentions`, `uncertainty`, `signifiers`, `nodal_points`, `us`, `them` presence rates, total and per arena | 2026-11-30 |
| references | Crossref `works/<doi>` for every DOI above | 2026-11-30 |
