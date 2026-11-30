# Phase 3 — consolidated preliminary-results paper proposal (issue #53)

**Status:** pending Tomi's decision; agent proposal, not manuscript text.  
**Paper:** [PHASE_3_PAPER_DRAFT.md](PHASE_3_PAPER_DRAFT.md), blob `51c02849ccbfa60f18d5b91f1a399237e82217b5`, §§1–17 and abstract.  
**Prepared by:** ChatGPT, 30 November 2026, integrating independent empirical audit (agent empirical) and methodological/reference audit (agent methods).  
**Authority:** [#53](https://github.com/TomiToivio/LaclauGPT/issues/53) and [implementation plan](https://github.com/TomiToivio/LaclauGPT/issues/53#issuecomment-5720331407). Phase 1 manuscript blob `ad6b5786a7dfb342e0d76309b6b837971c98c4b1` is locked; neither it nor any other manuscript is edited. See [draft convention](drafts/README.md).  
**Evidence cutoff:** publicly documented snapshots through 30 November 2026; no direct live-store access, row-level records or independent validation sample available in this session. No registration or deployment change authorized.

## 0. Executive decision

A first empirical paper is now plausible as an account of **what theory-guided analysis makes visible, and how the instrument's own selection and coding affect that visibility**. It is not yet a validated account of the ideological distribution of society. The strongest observed results are corpus composition, formation-label fragmentation, and sensitivity of signifier and imaginary counts to normalization. These are real AI26 pipeline outputs and useful negative/methodological findings, not synthetic data. Substantive discourse findings remain candidate readings until source-linked human review.

Use Phase 1 directly as the minimum empirical stack. Phase 2 is optional and independently gated; no requirement to complete the whole theory stack, no phase-labelled software redesign. Preserve the four Phase 1 research questions, three arenas, locked conceptual ontology and ethics. PCM is adjacent inspiration, not a premise or coding criterion.

Suggested working title: **Ideological contestation over AI in an unevenly observed digital field: preliminary results and validation of LaclauGPT.**

## 1. Candidate abstract (for Tomi to rewrite)

> This preliminary study investigates competing articulations of AI across elite, grassroots, and parliamentary/electoral discourse using the Phase 1 LaclauGPT framework. Dated operational audits document a growing text-first corpus, uneven platform and source coverage, and substantial but not yet independently validated computational analysis. A 30 November corpus audit counted 22,790 stored records, of which 69.9% were from X; 13.0% had no assigned arena. An earlier 23 November evaluation frame contained 3,731 analysed records, including 3,521 with at least one proposed formation and 1,259 distinct formation-label strings before vocabulary consolidation was reflected in those analyses. A separate normalization audit demonstrates that variant folding materially changes descriptive rankings. These observations motivate versioned coverage reporting and independent human review of evidence-linked relations. Historical audits additionally show unsupported coding in zero-text items and a quotation-gate retention trade-off. Candidate readings of safety, pacing and innovation are presented as questions for close reading rather than confirmed ideological formations. The study distinguishes recorded material, model-proposed interpretations and reviewed findings, and identifies the conditions required for a defensible final synthesis.

The abstract is deliberately a **proposal for the current evidence state**; replace with frozen-frame estimates and actual validation results only when they exist. The 23 and 30 November frames are not longitudinally comparable without matching definitions.

## 2. Research questions, scope and argument (§§1–3)

| Existing Phase 1 question | Phase 3 evidence currently available | Target answer after review |
|---|---|---|
| RQ1: competing formations and sociotechnical imaginaries | historical model label occurrences and normalized label inventory; candidate primary texts | recurring, contradictory and overlapping articulations supported by exact spans; not actor types |
| RQ2: how formations are articulated across arenas | source-mix and arena audit; mediated speech and access gaps | compared source-context readings, accounting for attribution and coverage |
| RQ3: conditions for AI as nodal, floating or tendentially empty signifier | candidate safety/pacing/innovation signifier patterns; no confirmed role estimates | show how relations organize meaning, contestation and claims to represent heterogeneous demands; frequency is retrieval only |
| RQ4: operationalisation, reliability, validity and characteristic errors | observed label drift, alias normalization sensitivity, pipeline retries and accessibility | independent held-out task-specific validation and interpretive error analysis |

The study is weighted towards US/EU/FI as specified in [Phase 1](PHASE_1_PAPER.md), not representative of those populations. Each arena has its own access and source logic; actors may participate across arenas. Do not expand selection after seeing findings without an explicit new exploratory frame. Keep EP24 as separate development evidence: its statements and multimodal tests are not AI26 results.

## 3. Preliminary results I — corpus composition and observability (§2)

### 3.1 Dated descriptive snapshot (whole store, not eligible analytical sample)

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

### 3.2 Later operational inventory, separately timed

Source E2: [Phase 2 proposal §§14, 16, 18](PHASE_2_DRAFT_PROPOSAL.md), blob `e7f0e2e67a10ef6d352b20d087f7805a9bcb55f1`, dated 30 November. Prior agent's live-store queries are documented there; not rerun here.

| Object | Count | Claim permitted |
|---|---:|---|
| AI26 records | 22,849 | later whole-store inventory, not E1 denominator |
| Stored analysis-result objects | 5,844 | analysis material exists; not equivalent to unique evaluated documents |
| Author-day objects | 195 | aggregate output exists; not number of actors |
| Graph nodes / edges | 27,139 / 33,429 | shared graph inventory; AI26 exclusivity and review not established |

Do not divide result objects by records to claim coverage until a distinct canonical-ID join, eligible frame and version filter are established. No AI26-native DNA export or human adjudication denominator is evidenced in E2. Attachment-only archiving is not multimodal interpretation. The figures do not license use of non-AI26 records.

## 4. Preliminary results II — analysis outputs and methodological sensitivity (§§5–6, 14–15)

Source E3: [23 November daily report, formation labels and evening normalization audit](../docs/reports/2026-11-23.md), blob `8553a7e48e6936ae85bbba0294b5f57736f41ee9`.

### 4.1 F3 — formation output fragmentation (historical, pre-fix)

The reported evaluation frame contains 3,731 analysed records; 3,521 have at least one proposed formation (94.4% *proposal coverage*, not accuracy). There are 1,259 distinct label strings. Five then-canonical label occurrences are:

| Stored label | Reported occurrences |
|---|---:|
| `critical_ai` | 924 |
| `accelerationist` | 561 |
| `ai_safety` | 362 |
| `anti_ai` | 347 |
| `existential_risk` | 196 |

These 2,390 occurrences are not a mutually exclusive partition, are not unique actor positions, and do not exhaust the historical labels. Reports explicitly state the analyses predate [dictionary consolidation #454](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/454). The public reference case lists six provisional formation anchors; historical strings cannot simply be silently mapped into that current vocabulary. Keep originals, mapping version, unresolved labels and rerun lineage; compare the same frozen records using old vs new configuration before claiming improvement. No claim that any formation dominates society or even the current AI26 corpus. This is a preliminary **measurement instability finding**.

### 4.2 F4 — descriptive counts depend on aliases

E3 reports an evening live-corpus before/after normalization audit:

| Object inventory | Before | After | Change |
|---|---:|---:|---:|
| Distinct entity labels | 6,329 | 6,218 | -111 |
| Distinct signifier labels | 3,220 | 2,850 | -370 |
| Distinct imaginary labels | 3,184 | 3,012 | -172 |

The report gives Safety 343 after folding 265 + 78 variants and European Union 84 after 61 + 23. The signifier inventory shrank ~11.5%. This demonstrates that apparent frequency/ranking is sensitive to normalization rules; it does **not** validate political equivalence, identity, signifier centrality or ontology. Audit separate lexical variants from genuinely competing meanings. Keep reversible alias map, original span, actor context, explicit rejection and version. Compare before/after counts on identical source IDs, propagate uncertainty to downstream comparisons. These are historical aggregate outputs, not re-executed current rankings.

### 4.3 F6 — observed extraction failure modes and evidence-gate trade-off

The independent empirical audit located historical analysis exports and issue-linked quality reviews. These are **actual AI26 methodological outputs**, not independent blinded human validation or current performance estimates.

| Historical evidence | Reported outcome | Implication |
|---|---|---|
| [Analysis #444, 16 Nov qualitative audit](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/444#issuecomment-6923912414); [export gate](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/444#issuecomment-6923923997) | 3,632 distinct source URLs in export; 72-item stratified sample (71 readable); reported 20 coding-consistent, 8 appropriate abstentions, 15 unsupported formations, 13 uncontrolled prose labels, 6 short/admin overcoding, 2 no stored text/URL only | Classes are partial, possibly overlapping; neither sum nor accuracy estimate. Rerun identical fixed sample after fixes and independently review. |
| [Analysis #460](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/460) | historical 3,632-source export: 27 zero-text rows; 26 with formations (96.3%), 22 signifiers, 19 antagonisms | Direct counterexample to treating a populated field as supported interpretation. Zero stored text may reflect missing evidence, not absence of discourse. |
| [#460 gate dry run](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/460#issuecomment-6925683597) | 3,637 sources, all zero-character coded objects removed; long-document retention .552 formations, .575 signifiers, .499 antagonisms | Trade-off: strict string locatability can also reject legitimate paraphrase and translation. Not a validated precision/recall improvement; gate not default in that snapshot. |
| [Analysis #459](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/459) | 8 Nov historical audit: 5,304 records with no recorded codebook revision, refs or context stage | provenance gap; do not compare versions without reconstruction. |
| [Analysis #452 audit](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/452#issuecomment-6925273726) | 16 Nov newest per source N=3,636, `us` populated 2,950, `them` absent entirely; frontier 2,454 and antagonisms 2,212 populated | Missing producer is not absence of a frontier; coverage of fields is not verified theoretical presence. |

Merged fixes and closed issues (e.g. [#458](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/458#issuecomment-7078666517)) are engineering evidence, not proof that historical outputs have been repaired or that the same evaluation sample now passes. Preserve pre/post comparison and explicit missing producer, valid empty, abstention and error states. This is a useful intermediate negative result even if no substantive formation finding is yet publishable.

### 4.4 F5 — candidate signifier and articulation close readings (§6.1–6.5, §12)

E3 reports a captured endorsement of shared capability limits and two records mentioning the phrase; membership and source spans have not been independently inspected. The following primary sources were independently inspected as **contextual reading candidates**, not confirmed corpus cases. Verify each against frozen eligible record, exact source span and attribution before promoting. A failed source capture does not become a case because a researcher can open a web page.

| Primary text (date) | Candidate interpretation / counter-reading |
|---|---|
| Pachocki, J. (2026, Nov 22). [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/). OpenAI. | Shared measures of capability and safety-oriented pacing articulated from within frontier development. Test whether limits are warranted by monitorability or serve innovation governance. No proof of compliance, insincerity or actual coalition. |
| European Council (2026, Nov 13). [Informal meeting of heads of state or government](https://www.consilium.europa.eu/en/meetings/european-council/2026/11/13/). | Competitiveness, sovereignty, security and societal trust articulated together. Is this a stable relation or an institutional summary juxtaposing concerns? No proof of parliamentary uptake. |
| Sanders, B. (2026, Nov 14). [No more excuses; Democrats must deliver](https://www.sanders.senate.gov/op-eds/no-more-excuses-democrats-must-deliver/). | Workers' interests and restrictions on data-centres/advanced AI offer a contrast on who should control pace. Distinguish elected representative from grassroots participant; #528 indicates fetch failure, so treat as external comparator unless actual eligible capture proved. |

Research questions for paired human readings: Who articulates safety and for whom? Which demands are connected, which obstacles named, which future order imagined? Are different definitions made equivalent or merely co-mentioned? Does a constitutive frontier emerge, or is there ordinary policy disagreement? Assess incompatible statements and negative examples, including pro-development labour demands and precautionary industrial claims, without presupposing the categories are found. Rival readings include strategic positioning, precaution, instrumental governance and co-presence; avoid mind-reading. Shared vocabulary does not demonstrate diffusion or a coalition. A nodal point requires organization of relations; floating signification requires competing articulations; tendential emptiness requires a claim to represent wider heterogeneous demands, not generic ambiguity. No such finding is yet confirmed.

## 5. Implemented methods and reproducibility (§§3–5)

Baseline: six conceptual operations in locked Phase 1 (preserve source; prepare inspectable units; propose theoretical codes; resolve identities; compare; review/interpret). Describe actual enabled text processing and output provenance, not every available feature. Author/day is an optional comparison unit: retain each constituent message, distinguish authorship, quoted and relayed text, pair against per-post analysis; do not grant a stance to the author from another speaker's quote. Human fieldnotes and agent research reports remain separate from participant communications. Agent roles may collect, propose and synthesize; they are not independent human coders. Archive attachments are excluded from multimodal evidence until reviewed against original media.

Before a paper-grade run, freeze a private manifest (no raw data or credentials in Git):

- Study and dataset snapshot/run identifiers; publication window, capture cutoff, extraction cutoff, timezone, source-ID inclusion list, dedup/revision rules, language and arena scope, excluded/unassigned records and missing source windows.
- Collection/Analysis/Visualization/meta commit hashes; codebook, prompt, model digest, provider, generation settings, schema, preprocessing and context-cache version per result; enabled optional modules and actual worker/run lineage, not merely configured versions.
- Denominators: eligible unique records; attempted; terminal error; valid schema; evidence-supported; abstained/no codes; independently reviewed; revised/rejected; distinct reviewed objects. Explicitly distinguish unknown, missing, rejected and true reviewed absence.
- Source-linked evidence bundle for each finding: finding ID → aggregate/filter/query → canonical source ID/revision and exact span → model interpretation/version → two independent human codes → adjudication and counter-reading → publication-safe aggregate. Keep data privately under module `data/`, public only method, aggregate safe summaries and synthetic reproducibility fixtures. Follow [canonical contract](../docs/CANONICAL_DATA_CONTRACT.md), [runtime data contract](../docs/RUNTIME_DATA.md) and Phase 1 §4.4.

## 6. Validation design (§5.1–5.2)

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

## 7. Optional relational/network and temporal results (§§7–11)

If independently validated and useful, add actor–concept–stance tables (Leifeld DNA) and observed communication ties (White relational SNA; Castells/Luhmann/Esposito contextual interpretation). Do not use concurrence or co-occurrence as interaction, agreement as antagonism, topology as hegemony, or projected edges as evidence of communication. Separate nodes/platform identity, edge semantics, source spans and statement units. E2 R3.1 reports genuine upstream DNA 3.0.7 sample import, 40 statements / five tests and synthetic writer output; it is **software fixture evidence**, not an AI26 network result. Desktop edit/round-trip, rDNA and actor/stance projection parity remain outstanding. EP24 is a separate test bed. No coalition or SNA result currently qualifies for the empirical findings section.

Temporal figures require observed-window/source-mix masks, source-group holdouts and coverage sensitivity. Compare per-record and author/day units, document revision and dedup. Use unsmoothed baseline; optional Leifeld & Garic (2026) temporal kernel smoothing only after native parity, no future information in prospective snapshots. Compare cross-arena/country/platform only with commensurable support and adequate eligible/reviewed cells. If not, explicitly report non-comparability.

## 8. Figures and interim findings ledger (§§13–16)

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

## 9. Discussion and concrete Phase 4 gates (§17)

The interim contribution is the empirically documented difficulty of making large-scale ideological interpretation accountable. The corpus is unevenly observed; labels are sensitive to version and normalization; source-level interpretation must remain human-led. This is compatible with Laclau/Mouffe and Palonen's relational account, Jasanoff's imaginaries and Lindgren's interpretive computational approach, not evidence that theory has been proved by prompting.

Before final synthesis:
1. Author approves actual eligible frame, observation cutoff and language/institutional concentration treatment, without retroactively optimizing it to results.
2. Freeze versions, reconcile canonical-ID joins and run full quality/coverage audit; publish only safe aggregates.
3. Complete independent held-out human coding, evidence checks, error distributions and robustness; report null/failed gates.
4. Promote a small number of substantive evidence-supported findings with contradictory cases and close readings; distinguish political inference from collection artifact.
5. Keep optional networks separate; exclude them if evidence, parity or sensitivity fails.
6. Reproduce figures and tables from private versioned queries and approved public-safe summaries. Phase 4 compares explicitly against this baseline.

**Readiness decision:** enough observed material to prepare a preliminary proposal; insufficient independently reviewed evidence for a final Phase 3 empirical findings paper. Do not close #53.

## 10. References (scholarly, primary documents and project evidence kept separate)

### Scholarly references used in the proposal

- Laclau, E. (2005). *On Populist Reason*. Verso.
- Laclau, E., & Mouffe, C. (2001). *Hegemony and Socialist Strategy* (2nd ed.). Verso.
- Palonen, E. (2025). *The Birth and Death of Liberal Democracy in Hungary: The Populist Logic of Polarisation as Hegemony*. Helsinki University Press. https://doi.org/10.33134/pro-et-contra-4
- Vulović, M., & Palonen, E. (2023). Nationalism, populism or peopleism? Clarifying the distinction through a two-dimensional lens. *Nations and Nationalism*, 29(2), 546–561. https://doi.org/10.1111/nana.12920 (online 2022; issue 2023; use article byline).
- Jasanoff, S. (2015). Future imperfect: Science, technology, and the imaginations of modernity. In S. Jasanoff & S.-H. Kim (Eds.), *Dreamscapes of Modernity* (pp. 1–33). University of Chicago Press. https://doi.org/10.7208/chicago/9780226276663.003.0001 (chapter, not book DOI).
- Lindgren, S. (2020). *Data Theory: Interpretive Sociology and Computational Methods*. Polity. [Publisher](https://www.politybooks.com/bookdetail?book_slug=data-theory-interpretive-sociology-and-computational-methods--9781509539277).
- Grimmer, J., Roberts, M. E., & Stewart, B. M. (2022). *Text as Data: A New Framework for Machine Learning and the Social Sciences*. Princeton University Press. [Publisher](https://press.princeton.edu/books/hardcover/9780691207544/text-as-data).
- Wachinger, J., Bärnighausen, K., Schäfer, L. N., Scott, K., & McMahon, S. A. (2025). Prompts, pearls, imperfections: Comparing ChatGPT and a human researcher in qualitative data analysis. *Qualitative Health Research*, 35(9), 951–966. https://doi.org/10.1177/10497323241244669
- Halterman, A., & Keith, K. A. (2026). Codebook LLMs: Evaluating LLMs as measurement tools for political science concepts. *Political Analysis*, 34(2), 188–204. https://doi.org/10.1017/pan.2025.10017 (version of record; controlled measurement tests).
- Senger, E., Campbell, Y., Van Der Goot, R., & Plank, B. (2026). High scores, hidden failures: Evaluating codebook-based LLM content analysis. *Findings of ACL: EMNLP 2026*, 1805–1820. https://aclanthology.org/2026.findings-emnlp.88/
- Görnemann, E., Greminger, L., Mendikowski, M., Hartwig, M., & Barop, J. (2026). Reproducible workflows for LLM-assisted qualitative coding and text classification in systematic literature reviews. *International Journal of Qualitative Methods*, 25, 1–18. https://doi.org/10.1177/16094069261501459
- Leifeld, P., & Garic, K. (2026). Measuring frame evolution: Smoothed temporal framing trajectories in complex policy debates. *JCMS*, 64(5), 1688–1714. https://doi.org/10.1111/jcms.70119 (optional temporal DNA).
- White, H. C. (2008). *Identity and Control: How Social Formations Emerge* (2nd ed.). Princeton University Press (optional relational SNA).
- Castells, M. (2009). *Communication Power*. Oxford University Press.
- Luhmann, N. (1995). *Social Systems*. Stanford University Press.
- Esposito, E. (2022). *Artificial Communication: How Algorithms Produce Social Intelligence*. MIT Press. https://doi.org/10.7551/mitpress/14189.001.0001

Reading leads only: Kim & Mitchell (2026), *How AI Coders Discuss, Disagree, and Reach Consensus*, https://arxiv.org/abs/2609.11109; Tamme, Hantel & Scheppers (2026), *Who Writes the Codebook?*, https://arxiv.org/abs/2611.19872. Preprints, abstract/metadata level, no independent full-text validation in this session. See [reading index](../sources/READING_SUGGESTIONS.md); no new Phase 1 citation adoption.

### Primary materials

Pachocki (22 Nov), European Council (13 Nov), Sanders (14 Nov): full titles/links in §4.4; reference as primary utterances, not scholarly authority or corpus membership proof.

### Project evidence and provenance log

| ID | Source, observed date and method | Verification status |
|---|---|---|
| E1 | [Daily report 30 Nov](../docs/reports/2026-11-30.md), corpus-audit and ledger parsing described there | read report; its aggregate counts checked for sum/denominator, no live rerun |
| E2 | [Phase 2 proposal §§14,16,18,R3](PHASE_2_DRAFT_PROPOSAL.md), prior agent count_documents and sample-import verification | read recorded results; no direct store access nor new test |
| E3 | [Daily report 23 Nov](../docs/reports/2026-11-23.md), evaluation frame and evening normalization | read historical report; not current rerun |
| E7 | [#444](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/444), [#460](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/460), [#459](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/459), [#452](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/452) | independent empirical agent read historical issue audits; not rerun or blinded validation |
| E4 | [Phase 1](PHASE_1_PAPER.md), [reference case](../docs/AI26_REFERENCE_CASE.md), [#53 plan](https://github.com/TomiToivio/LaclauGPT/issues/53#issuecomment-5720331407) | read canonical research design and instructions |
| E5 | §4.4 linked primary pages | retrieved by independent empirical agent and ChatGPT; membership not verified |
| E6 | Scholarly references above | Phase 1/2 reference audits plus independent methodological agent's publisher check of Halterman & Keith, Senger, Görnemann, Wachinger, Grimmer, Lindgren, Palonen, Vulović & Palonen and Leifeld & Garic; no blanket full-text review claim |

**Collaboration/merge:** The empirical agent supplied the dated corpus, formation and alias audit plus contextual source comparisons; the methods agent supplied the RQ mapping, independent validation gates and scholarly citation check. ChatGPT reconciled them into one document, recomputed simple ratios, independently opened primary documents, and preserved the distinction between dated operational facts and exploratory interpretation. Future agents should append dated evidence or explicitly supersede a scoped finding, not overwrite Tomi's manuscript or treat a merged proposal as author acceptance.
