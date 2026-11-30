# Phase 1 — consolidated draft proposal (issues #76 and #81)

**Status:** agent proposal, pending Tomi's decision. Nothing here is manuscript text until Tomi accepts it.
**Authorized to edit the manuscript:** no. `paper/PHASE_1_PAPER.md` is TOMI-LOCKED (`AGENTS.md`).
**Prepared by:** Ai (agent), Revision 1 2026-11-30; Revision 2 (this edit) 2026-11-30, for [#76](https://github.com/TomiToivio/LaclauGPT/issues/76) and [#81](https://github.com/TomiToivio/LaclauGPT/issues/81).
**Supersedes:** `paper/drafts/0001-phase1-3.1-palonen-dynamics-and-formula-reading.md` and `paper/drafts/0002-phase1-2.3-formations-and-literature.md` (both merged in #104). Those files stay in place as the record of what was proposed earlier; this one is the working document, and it is the copy another agent should extend rather than rewrite.
**Read at:** `paper/PHASE_1_PAPER.md`, commit `1d34aa7`. Section and line references are to that commit.

**Revision 2 (this edit).** Adds §0.1 (a per-reference audit against Crossref), §2.6 (three empirical
consistency checks the freeze has to decide, measured on the store today), §7.1 (proofreading findings,
reported separately as `AGENTS.md` requires), and four new open questions. Everything from Revision 1 is
retained; the two places where Revision 1 stated something the record does not support are marked
**[corrected]** rather than silently changed.

---

## 0. Summary

| # | Where | Change | Size | Scope |
|---|---|---|---|---|
| 1 | §3.1 | Restore Palonen's **fringe / mainstream / competing** dynamics with verified page references | +1 paragraph | restoration |
| 2 | §3.1 | Read the formula in its **expanded** form (equivalence chains), not the compact one alone | rewrite of 1 paragraph | restoration |
| 3 | §3.1 | Distinguish **form** (a formula assessment) from **dynamic** (a position in a field) | +2 sentences | clarification |
| 4 | §3.1 | Say what the pipeline actually emits, including what it does **not** (`them`) | +1 sentence | accuracy |
| 5 | §3.1 | "Super Intelligence" EO 14434 as an illustration — **footnote at most** | 1 footnote | optional |
| 6 | §2.2 | Papyshev & Oldenburg (2026), *Policy Umwelt* | 3 sentences | citation |
| 7 | §2.3 | Okolo (2025); Taillandier et al. (2025); Cugurullo (2026, optional) | 3–4 sentences | citation |
| 8 | §2.3 | State that **no scholarly fourfold** Accel/Doomer/Cyborgist/Critical exists | 1 sentence | accuracy |
| 9 | §2.3 | EA / doom-rhetoric **analytical puzzle** (say / do / audience / date) | 1 paragraph | clarification |
| 10 | §2.3 | Left techno-optimism: reframe as contextual, do not delete | 1 sentence | wording |
| 11 | §3.4 | **AUTHOR/DAY** as an aggregate unit with post-level evidence spans | 1 paragraph | method |
| 12 | §3.4 | The **Cyborg Research Collective** as the organisational face of traceability | 1 paragraph | method |
| 13 | §3.4 / §4.2 | "Don't collapse": description / proposed reading / validated finding | 1 paragraph | method |
| 14 | §4.2 | Revisions, caching and **negative results that expire** | 2 sentences | method |
| 15 | §4.2 | Validation of *role judgement*, not only of model output | 1 sentence | method |
| 16 | §3.4 | One footnote on implementation status (not a maturity table) | 1 footnote | accuracy |
| 17 | §4.1 | **Elite language scope** the corpus contradicts (§2.6a) | 1 clause + a decision | accuracy |
| 18 | §4.1 | **"podcasts"** among source types, with no podcast source configured (§2.6b) | 1 clause + a decision | accuracy |
| 19 | §4.1 | The **declared window** (2026-09-01→2026-12-31) and its denominator, from the study config (§2.6c) | 1 sentence | accuracy |

Nothing in this list adds a research question, a dataset, a case study, a codebook entry, a theory, or a method. Items 17–19 are the inverse of an expansion: they make three existing statements true of the corpus the project actually collected. Items 11–15 are the methodological return from the work done since the manuscript's last revision; they describe what the project *now does*, and each one is phrased so that it can be cut without damaging the argument.

---

## 0.1 Reference audit — every citation in this proposal, checked

Resolved through the Crossref REST API on 2026-11-30 (`api.crossref.org/works/<doi>`, publisher-deposited
metadata, not memory). The last column answers #76's own rule: *item 4 may not cite anything released after
the issue date, 2026-10-10*.

| reference | Crossref says | supports | #76 date rule |
|---|---|---|---|
| Palonen (2025), *The Birth and Death of Liberal Democracy in Hungary*, HUP | monograph, Pro et contra, issued **2025-07-30**, DOI `10.33134/pro-et-contra-4` | §3.1 typology and the p. 49–52 quotations | before 2026-10-10 ✔ |
| Chalkidis, Brandl & Aslanidis (2026), EACL | `2026.eacl-long.40`, pp. **919–936** | §4.2 validation of LLM-coded populism | proceedings dated 2026, EACL 2026 (March–April) ✔ |
| Okolo (2025), *Science* | vol. **390**, article `eaeb5789`, issued **2025-10-02** | §2.3 accelerationist/doomer cleavage | ✔ |
| Oldenburg & Papyshev (2025), AIES | vol. **8**, pp. **1939–1950**, issued **2025-10-15** | §2.3 three imaginaries; and the "no fourfold" finding | ✔ |
| Papyshev & Oldenburg (2026), *IJPP* | published online **2026-08-15** | §2.2 Policy Umwelt | ✔ (before 2026-10-10) |
| Taillandier, Stephens & Vanderslott (2025) | *Economy and Society* **54**(1), 1–25, online **2025-02-07** | §2.3 EA as expert-boundary work | ✔ |
| Bayne (2026), *AI & Society* | vol. **41**, pp. **5859–5870**, online **2026-03-17** | §2.3 as a caveat, **not** as support for a formation | ✔ |
| Cugurullo, *AIdeology*, *Antipode* | **issued 2025-09-07** (online first), vol. **58** | optional §2.3 sentence | ✔ |

Two corrections to Revision 1's reference list:

- **Cugurullo** is dated `(2026)` by volume but Crossref records first publication **7 September 2025**.
  Write `Cugurullo (2026 [2025])` or `(2025/2026)` so a reader looking it up is not confused. *(Revision 1
  had "(2026)" with no online-first date.)*
- **Taillandier et al.** is `Economy and Society 54(1), 1–25`; the DOI's own issue date is 2025-01-02, the
  online date 2025-02-07. Either is defensible; state which.

The fourfold claim, re-tested rather than inherited: Crossref bibliographic queries for
`"cyborgist" AI ideology formation accelerationist doomer critical` and
`AI imaginaries typology accelerationist existential risk critical "cyborg"` (2026-11-30, 5 records each)
return no record proposing a four-way typology. **Finding stands: cite none, and say in §2.3 that the
labels are a sensitising device** — which is also what the manuscript already says at line 73.

---

## 1. Issue #76 — restore the theory that was removed

### 1.1 Palonen's dynamics (item 1 of the issue)

**Current text** (§3.1, lines 91–97) defines the formula and warns against mechanical application, but says nothing about dynamics. The material was removed at `3faaa2b`:

> Palonen distinguishes between fringe and mainstream populist dynamics. (Palonen 2025) Fringe populism dynamic attempts can be seen in the doomer and protest movements opposed to AI accelerationism. Mainstream populists reject the groups who are seen as not fitting the imagined community. Populists often follow mainstream populist dynamics after they reach hegemony: the accelerationist alliance of Elon Musk and Donald Trump is an example of this. Competing populism is a situation in which two movements constitute themselves through their mutual opposition.

It is substantively right and evidentially thin: no page references, and the Musk–Trump sentence asserts a configuration the corpus has not established. **Restore the concepts; drop that example.**

**Verified against the book** (open-access PDF, 323 pp., `storage.googleapis.com/rua-hup/files/books/47/f3971cb4-…pdf`, extracted 2026-11-30):

| page | the book says |
|---|---|
| 49 | the **expanded** formula: `Populism = Us (Demand ≡ Demand ≡ …)^Affects₁ + Antagonistic Frontier (Other ≡ Other ≡ …)^Affects₂` (attributed to Palonen & Vulović, 2023) |
| 50 | "The formula is a logical one, not mathematical, and it is a heuristic device rather than a definite end result of research." |
| 50 | section heading: "The typology of populist dynamics: competing, mainstream and fringe" |
| 51 | **fringe**: "entails a rejection of the whole field of meaning-making – a contestation of the social imaginary with an attempt to provide a new one" |
| 51 | **mainstream**: "From the mainstream populist dynamic, anything that is considered to be at the margins or outside of the imagined community or unfitting to the social imaginary is rejected." |
| 52 | **competing**: "a situation in which there are two sides that constitute themselves through mutual opposition, as in bipolar hegemony" |
| 52 | "the antagonism is mutual in polarisation in the competing populism dynamic, whereas it is the rejection of the status quo or power-holders in the fringe populist dynamic and in the mainstreaming populist dynamic it is the rejection of those considered as marginal by those looking down from an already-established position of power" |

Two editorial notes. The book alternates between **"mainstream populist dynamic"** and **"mainstreaming populist dynamic"**; the manuscript should choose one and use it consistently — I suggest "mainstream", which is the section heading. And the issue's own paraphrase ("unfitting to the social imaginary") is correct; the manuscript can quote it as it stands.

### 1.2 How to read the formula (item 2 of the issue)

The manuscript currently keeps only the compact form. Three consequences follow from the expansion, and each closes a way the current text can be misread:

1. **Us and Frontier are chains, not variables.** Writing them as single symbols invites the arithmetic reading (`us_count + them_count`) that the researcher guide already forbids.
2. **The formula is a form, not a finding.** Palonen's own phrase — "a heuristic device rather than a definite end result" — gives the manuscript a citation for a claim it currently asserts on its own authority.
3. **A formula assessment and a populist dynamic are different objects.** A document can support a formula assessment (evidenced Us, frontier, affects) and still say nothing about whether the actor occupies a fringe, mainstream or competing position. The second requires comparison across a field.

### 1.3 What the pipeline actually emits (item 2, "as actually represented in current output")

Verified in `LaclauGPT-Data-Analysis` at `6c254a9`:

```
canonical.py:280-289   Phase 1 codes collective_subjects, not a Us/them pair.
                       `us` and `them` are legacy fields; `them` was never produced (#452).
                       The opposed pole is carried by `antagonisms.target_ref`.
postprocess.py:242     formula_of_populism = {"populist": bool, "non_populist_reason": str, **model dict}
canonical.py:295       formula_of_populism: dict | None  (absent is a valid, informative outcome)
export                 formula_of_populism_analysis / _us / _frontier columns
```

So the honest sentence is not "the pipeline codes Us and Them" but "the pipeline codes collective subjects, antagonisms with a target reference, and affective investments, and records a formula assessment only where the elements are evidenced". That is a *stronger* claim about traceability, and it removes a discrepancy a reviewer could catch by reading the export.

### 1.4 The "Super Intelligence" material (item 3)

**Recommendation: one footnote at most, in §3.1, after the form/dynamic distinction; otherwise defer.** §2.1–§2.3 already make the argument a longer treatment would repeat, and the issue forbids expanding the case base.

The primary record is stronger than the Politico report:

- **Executive Order 14434, "Inaugurating the Era of Super Intelligence", signed 29 September 2026**, published 91 Fed. Reg. 63129 (2 October 2026). It directs executive-branch agencies to use "Super Intelligence" and "SI" in place of "Artificial Intelligence" and "AI", and states the branch "will not acknowledge the usage of 'Artificial Intelligence' and 'AI' in any applicable setting". It defines SI by reference to the **existing** statutory definition of AI (15 U.S.C. § 9401(3)) and orders a 60-day proposal for a statutory definition. It creates no obligation on private parties and no penalty.
- **8 October 2026, Truth Social**: "The White House considers anyone that uses the term, 'Artificial Intelligence,' as opposed to the highly accepted new and more accurate term, 'Super Intelligence,' THE ENEMY!" Quoted identically by Politico (Ashley Ahn, 8 Oct 2026, 2:18 PM MDT), Axios, Anadolu, Forbes, CNN and The Verge on the same day.

A Laclaudian reading the documents support: an attempt to re-fix a nodal signifier by administrative decree and to convert a terminological preference into a frontier. What they do **not** support: that a rival camp has constituted itself through reciprocal antagonism. Commentary is not an equivalential chain with a collective subject, and the issue is right that "competing populism" must not be inferred from oppositional rhetoric alone.

**Not proposed for citation** (secondary or unverified): the State Department instruction to diplomats, the 22 September UN remark that "the use of the word artificial makes intelligence fake" (both reported by The Verge), and the reported "White House Accord on Super Intelligence" (law-firm analysis). Verify against primary texts before any use.

### 1.5 Literature (item 4) — decisions, not a bibliography

| source | decision | where, and why |
|---|---|---|
| Palonen (2025) | **use**, with page references | §3.1; the primary theoretical anchor for the restored typology |
| Chalkidis, Brandl & Aslanidis (2026) | **use** | §4.2, not §3.1 — it is a validation study (fine-grained populism identification, LLM validity, generalisation) |
| Wang, Yu & Wang (2026) | **do not cite** | only relevant if a typology of variants stays; §1.1 removes the reason |
| Marciel (2025) | **do not cite** | imports a normative programme the paper deliberately avoids; recorded here so the omission is a decision |
| Palonen & Vulović (2023) | **bibliography entry needed** | p. 49 attributes the expanded formula to it; details must come from Tomi or a verified record |

---

## 2. Issue #81 — formations, literature and implementation

### 2.1 No scholarly fourfold exists — say so

Searched for a peer-reviewed source proposing Accel / Doomer / Cyborgist / Critical. Found none. What exists:

- **Oldenburg & Papyshev (2025)**, verified from the abstract: *three* groups — existential-risk, accelerationist, critical AI scholars — compared on four dimensions. **No cyborgist group.**
- **Papyshev & Oldenburg (2026)**: the same three narratives, read as "Policy Umwelten" that render alternatives unthinkable.
- **Okolo (2025)**: the accelerationist/"doomer" cleavage, with public-interest AI as its inversion rather than a midpoint.
- **Cugurullo (2026)**: AI as ideology in three components (sustainability, posthuman societies, obsolescence of labour and capitalism).
- **Ardoline (2026)**: *two* political imaginaries — which cuts further against a fourfold.

Recommended sentence for §2.3: *"No validated four-way classification of AI positions exists in the literature; the labels used here are a sensitising device."* That protects the paper and costs one line.

### 2.2 Cyborgist: a caution, not a formation

Bayne (2026) is about Haraway's manifesto in **education** and argues that "Haraway's cyborg theory to an extent lacks explanatory power in relation to contemporary artificial intelligence, anthropocentrism and technology acceleration". Citing it as support for a *cyborgist AI formation* would misread it. Keep Haraway (1991) where it is — a socialist-feminist complication in §2.3 — and do not promote "cyborgist" to a formation label.

### 2.3 Left techno-optimism: reframe, do not delete

§2.3's paragraph on Srnicek & Williams, Bastani and Haraway is already doing the right work. Proposed framing sentence: *"Left techno-optimism is better treated as a contextual reference than as an empirical formation of its own."* Deleting it would remove a position the corpus can evidence (Bastani is collected); promoting it would repeat the mistake the issue warns about.

### 2.4 The EA / doom-rhetoric puzzle (item 4)

One paragraph, no motive attribution, four things recorded separately — what is said, what is done, to which audience, on what date:

> A recurring puzzle is that the same actors can warn about existential risk and simultaneously scale the capabilities that produce it. The framework records what an actor says, what their organisation does, the audience addressed and the date separately, and asks which combination of sincere plural commitment, competitive pressure, precautionary framing, regulatory positioning and commercial interest the record can actually distinguish. Two unlike arguments are kept apart: claims about existential catastrophe are not the same kind of claim as critiques of language-model epistemics, social harm or concentrated power.

Taillandier, Stephens & Vanderslott (2025) supports the EA side precisely: AI safety is one of the three EA interventions they compare, and their argument is about expert-boundary work — which is exactly the "related but non-identical formation" distinction the issue asks for.

### 2.5 Implementation accuracy: one footnote, not a status table

§3.4 is already written as a **design** ("The proposed workflow has six stages"; "presented here as a methodological design informed by existing development") and explicitly defers implementation status to software documentation. That is the correct posture for a design paper.

What the code says (`stages/registry.json`, #341 — the machine-readable source of truth):

```
[0] handoff      collection_handoff        (Collection's handoff; no module here)
[1] preprocess   phase_1
[2] frame        phase_1_optional_media
[3] video        phase_1_optional_media    in_canonical_list=False
[4] summary      phase_1
[6] laclau       phase_1
[5] postprocess  phase_1
[5] evidence     phase_1_integrity
[9] graph        phase_1_export
```

Nine registry entries with phase status, not six stages. Proposed footnote: *"The conceptual stages above are not identical to the software's stage list; the machine-readable registry, model and prompt revisions, and current implementation status are recorded in the accompanying repositories and release documentation."* **Do not** add a maturity table, claim a versioned release exists, or imply that EP24 evaluations validate AI26.

---

## 2.6 Three empirical inconsistencies the freeze has to settle

These are not theory proposals. They are places where the manuscript states something the collected corpus
does not currently support, or the corpus contains something the manuscript does not declare. Measured on
Laskin, shared MongoDB `ai26__records`, 2026-11-30, window `2026-09-01 → 2026-12-31` (the window the study
config declares, `timestamp_basis: source_publication_time`).

### (a) §4.1 declares a language scope the elite arena does not obey

`configs/studies/ai26.example.yaml` declares `arenas.elites.languages: ['en']`. The stored elite corpus in
the declared window is **8,377 records**:

| language | records |
|---|---|
| en | 6,720 |
| zh | 1,130 |
| und / blank | 168 |
| fi | 57 |
| ja, es, art, de, fr, qme, qst, … | 302 across 24 further tags |

The Chinese records are not a detector artefact: they come from X accounts collected under the manifest
label *"China-related AI actors on global X discourse"* (`x.com/dotey/...`, sampled). The Finnish ones are
the elite cell discussed in #527.

**Three defensible resolutions, and the manuscript should name the one it takes:**

1. **Restate the scope** to what is collected (`[en, zh, fi]` plus the residual), and say that `zh` is
   non-English elite discourse reached through X. Costs one clause; matches practice.
2. **Restrict** collection and analysis to the declared scope, and accept that the Chinese and Finnish
   elite material leaves the corpus. This is a sampling decision with a real cost, not a cleanup.
3. **Declare the declared list as the *primary analytical* scope** and the rest as an unanalysed
   comparison stratum. Honest, but then §4.2 must not report those cells as findings.

Whichever is chosen, the sentence at line 161 ("Each arena requires a declared observation period,
inclusion criteria, language scope…") currently reads as an obligation that the configuration meets only
in form.

### (b) §4.1 names a source type that has no source

Line 151: elite sources "include manifestos, blogs, interviews, **podcasts**, forums, and public social
media posts". In the deployed manifest (67 `feed` + 30 `web_source` + 23 `x_account` + 15 `bluesky_account`
+ 2 `mastodon_account` + **5 `youtube_source`** + 5 `scholarly_query`):

- **podcast sources: 0.** A podcast collector exists (`collectors/podcast.py`) and can fetch transcripts,
  but nothing is configured for it.
- video is present, but as five institutional YouTube channels (OpenAI, Anthropic, Google DeepMind, AI Now
  Institute, European Commission), not as podcasts.

The honest edits, in increasing cost: drop "podcasts" from the list; or write "podcast and video
appearances (video sources configured; no podcast feed active at freeze)"; or configure podcast sources —
which is a sampling change and belongs in a separate decision, not in this editorial pass.

### (c) The declared window and its denominator belong in §4.1

The config already states what the manuscript asks for: **2026-09-01 → 2026-12-31**, timestamp basis
**source publication time**, records without a publication time retained but marked rather than dated by
collection time. That sentence can be written from the config today and closes the first half of the
line-161 obligation without new work.

**Proposed §4.1 sentence (all three findings, one paragraph):**

> The primary analytical window is 2026-09-01 to 2026-12-31, dated by source publication time; records
> whose source gives no publication time are retained and marked rather than dated by collection time. The
> declared language scope is English for the elite arena, English and Finnish for the grassroots and
> parliamentary arenas, with non-English elite material collected through platform accounts retained as a
> declared comparison stratum and not reported as findings. Source types are those the collection pipeline
> actually configures: manifestos, blogs, interviews, institutional video, forums and public social media;
> no podcast feed was active at freeze.

---

## 3. Methodological proposals from the recent LaclauGPT / PCM work

This is the part that was not in the earlier drafts. It comes from what the project has actually built and argued since the manuscript's last revision, including the Panpsychic Cyborg Multitude line of thinking — used here as **methodological discipline**, not as theory to import.

### 3.1 The Cyborg Research Collective (§3.4)

The project now runs three bounded research roles — **Cyborg Anthropologist** (collection), **Discourse Cartographer** (analysis), **Cyborg Theorist** (visualisation) — over one typed task contract. Each request carries an operation from a closed set, a deadline, an attempt counter, the model and prompt revisions, and a permission scope; delegation depth is capped at one; a task may be deferred when no worker has capacity but must never be silently dropped; results carry task and correlation identifiers.

Proposed text:

> Interpretation is distributed across a human researcher and heterogeneous machine roles operating under one protocol rather than through a single model. Each role performs a bounded operation — discovery, aggregation, comparison, retrieval — and every result returns with its operation, model and prompt revisions, evidence references and review status. Delegation is bounded so that an agent cannot forward work indefinitely, and no role may treat another's output as validated knowledge. The coordinating infrastructure is operational, not epistemic: a task queue distributes work, it does not hold an interpretation.

The last sentence matters for the paper's reflexivity section: it is the project's own formulation ("a Redis dispatcher is operational coordination, not a sovereign mind") and it is the same distinction the manuscript already draws between computation and interpretation.

### 3.2 "Don't collapse": three states, not one (§3.4 and §4.2)

The paper already distinguishes mechanical checks from human review. The pipeline now enforces a stronger, more useful distinction, and it is worth stating as a method rule:

> Three states are kept apart throughout: **description** (what the retained text says, linked to an exact span), **proposed reading** (a theory-laden code, carrying uncertainty, counter-evidence and an abstention option), and **validated finding** (accepted after human review). Repetition across documents can retrieve a candidate articulation; it cannot convert a proposed reading into evidence. This is also why model confidence is recorded but never treated as a probability of correctness.

The same rule cuts towards the project's own speculative interests: if machine output cannot become evidence by repetition, then neither can a theoretical vocabulary — including our own — become a finding by being used often. The Panpsychic Cyborg Multitude framing is therefore confined to methodological reflexivity: it motivates attention to infrastructure, distributed agency and non-sovereign authority, and it does **not** enter source selection, the codebook, formation labels, or any claim about machine consciousness. Where PCM appears in the corpus, it is a discourse object like any other.

### 3.3 AUTHOR/DAY: aggregate for interpretation, cite the individual post (§3.4)

This is the clearest methodological gain from the recent work, and §3.4 does not yet mention it. A short post is often too thin to carry a Laclaudian reading; a whole account's day is often too heterogeneous to be one voice. The pipeline now composes **author-day** documents for short-message services:

- grouping by platform, the platform's own stable account id and calendar day (explicit timezone), never by display name and never across platforms;
- the individual posts preserved unchanged underneath, each with its own id, URL, timestamp and **character span** into the composed text, so an evidence citation resolves to one post rather than to "the day";
- the author's own text distinguished from quoted or reposted text — amplification is evidence about the author, not the author's claim;
- message-level reply, quote, repost and mention edges retained;
- deterministic content hashing and compare-and-set revisions, so an unchanged day is not re-analysed and a late arrival supersedes rather than double-counts;
- abstention when the aggregate is still too thin.

Proposed text:

> Where a source's individual messages are short, the analytical unit may be the **author-day**: everything one account said in one calendar day, composed as a single document while every message retains its identifier, timestamp and character span within it. Aggregation serves interpretation; the individual message remains the evidence. Quoted or reposted text is marked as amplification rather than treated as the author's own claim, and a document whose aggregate is still too thin may be left uncoded.

That is one paragraph, it is a genuine contribution to the paper's traceability argument, and it is already implemented (analysis `#594`, schema `1.2.0`).

### 3.4 Revisions, caching and negative results (§4.2)

Three engineering facts with methodological consequences worth two sentences:

> Every result is citable only at a revision: writes are compare-and-set, so a slow writer cannot overwrite a newer document, and a superseded revision remains readable as history. Negative results are time-stamped in the same way — a recorded "insufficient evidence" names the collection tasks it awaits and is invalidated when the evidence arrives, rather than hardening into a permanent finding.

This is a small but real improvement to how §4.2 talks about validation: it makes "we found nothing" an auditable, expiring claim instead of a silence.

### 3.5 What the assemblage framing does and does not license

§2.1 already keeps DeLanda's assemblage and Laclau's discourse theory apart, and that separation should stay exactly as it is. The recent work adds a practical test: if the pipeline is an assemblage of humans, models, infrastructure and texts, then **no component's output is authoritative by virtue of being central**. The human researcher's judgement remains the validating instance not because humans are epistemically superior but because accountability has to sit somewhere identifiable. One sentence in §4.3 would carry this without new theory:

> Treating the research process as an assemblage does not distribute epistemic authority evenly: it locates accountability deliberately, in the human researcher, while acknowledging that the interpretation is produced by the whole arrangement.

---

## 4. Proposed manuscript text, ready to paste

**§3.1** — replace lines 91–97 with the four paragraphs in §1.1–1.3 above (formula with expansion → heuristic status → dynamics with page references → how to read a result).

**§2.2** — after "The concepts should nevertheless remain distinct…", add:

> Papyshev and Oldenburg (2026) take this further: narratives do not merely influence policy, they pre-structure which interventions are thinkable at all. Adapting von Uexküll, they describe a *Policy Umwelt* — the perceptible and actionable landscape of interventions a narrative makes available — and show that existential-risk narratives make technocratic containment imperative, accelerationist narratives legitimise only deregulation and market liberalisation, and critical narratives centre present harms. Competing imaginaries are therefore also competing accounts of what counts as a governable option.

**§2.3** — add the fourfold sentence, the Okolo and Taillandier sentences, the EA/doom paragraph, and the one-sentence reframing of left techno-optimism (§2.1–2.4 above).

**§3.4** — add the author-day paragraph (§3.3), the collective paragraph (§3.1), the three-states paragraph (§3.2), and the implementation footnote (§2.5).

**§4.2** — add the revision/negative-result sentences (§3.4), and one clause on validating role judgement: *"Where roles delegate to one another, the judgement each role exercises is itself an object of review, not only the model output it produces."*

**§4.3** — add the assemblage/accountability sentence (§3.5).

**References** — add, all verified through Crossref on 2026-11-30:

```
Chalkidis, I., Brandl, S., & Aslanidis, P. (2026). Identifying fine-grained forms of populism in
  political discourse: A case study on Donald Trump's presidential campaigns. In Proceedings of the
  19th Conference of the European Chapter of the Association for Computational Linguistics
  (Volume 1: Long Papers) (pp. 919–936). https://doi.org/10.18653/v1/2026.eacl-long.40

Cugurullo, F. (2026). AIdeology: Unpacking the ideology of artificial intelligence and its spaces.
  Antipode, 58, e70065. https://doi.org/10.1111/anti.70065

Okolo, C. T. (2025). The paradox of AI accelerationism and the promise of public interest AI.
  Science, 390, eaeb5789. https://doi.org/10.1126/science.aeb5789

Oldenburg, N., & Papyshev, G. (2025). The stories we govern by: AI, risk, and the power of
  imaginaries. Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society, 8, 1939–1950.
  https://doi.org/10.1609/aies.v8i2.36686

Papyshev, G., & Oldenburg, N. (2026). The policy Umwelt: How AI problem representations render
  governance alternatives unthinkable. The International Journal of Press/Politics.
  https://doi.org/10.1177/19401612261474295

Taillandier, A., Stephens, N., & Vanderslott, S. (2025). Effective altruism, technoscience and the
  making of philanthropic value. Economy and Society, 54(1), 1–25.
  https://doi.org/10.1080/03085147.2024.2439715

Bayne, S. (2026). Haraway's cyborg manifesto in education: After AI. AI & Society, 41, 5859–5870.
  https://doi.org/10.1007/s00146-026-02972-4
```

---

## 5. Scope-invariance checklist

- [x] No new research question, dataset, case study, codebook entry, theory or method.
- [x] §2.3's closing hedge ("sensitising concepts rather than a closed typology") retained verbatim.
- [x] No fourfold claimed as validated; "cyborgist" not introduced as a formation.
- [x] Left techno-optimism reframed, not deleted.
- [x] Implementation section gains one footnote, no maturity table, no release claim.
- [x] The "Super Intelligence" material is a footnote or deferred; no new empirical case.
- [x] PCM/panpsychic material confined to reflexivity; explicitly barred from source selection and coding.
- [x] Every added citation supports exactly one sentence.
- [x] Restored passages cite the source's own pages, not a summary of it.

## 6. Deferred to Phase 2

- A validated typology of AI ideological formations (no source exists; a research task, not an edit).
- Organisational-network analysis of EA, longtermism and frontier-lab safety culture.
- Any US/Trump case study, dataset, collection task or comparative research question.
- *Policy Umwelt* as an operational method (cited as a finding about narratives, not imported as a stage).
- Machine-consciousness or panpsychic claims of any kind.

## 7. Verification log

| what | how | when |
|---|---|---|
| Palonen pp. 49–52 quotations and typology | open-access HUP PDF, 323 pp., extracted with PyMuPDF | 2026-11-30 |
| removal of the dynamics passage | `git log -S "competing populism"` → `3faaa2b`; `git show 3faaa2b -- paper/PAPER.md` | 2026-11-30 |
| formula materials | gist `6dff64f…` (expanded form, `populism_us`/`populism_frontier`) | 2026-11-30 |
| pipeline output fields | `canonical.py:280-295`, `postprocess.py:242`, export columns, `#452` comment, at `6c254a9` | 2026-11-30 |
| stage registry | `stages/registry.json` (#341) | 2026-11-30 |
| author-day behaviour | `#594`, schema `1.2.0`, `resolve_post_span`, message edges | 2026-11-30 |
| literature metadata | Crossref content negotiation per DOI; ACL Anthology record for Chalkidis et al. | 2026-11-30 |
| EO 14434 | whitehouse.gov presidential action; 91 Fed. Reg. 63129 | 2026-11-30 |
| every DOI in §0.1 | `api.crossref.org/works/<doi>` REST, publisher-deposited metadata, fields author/title/container/volume/pages/issued/published-online | 2026-11-30 |
| "no scholarly fourfold" | Crossref bibliographic search, 2 queries × 5 records, no matching typology; plus Oldenburg & Papyshev's own three groups | 2026-11-30 |
| elite language distribution (§2.6a) | `ai26__records`, `arena=elites`, `handoff.published_at >= 2026-09-01`, 8,377 records grouped by `source.language` | 2026-11-30 |
| no podcast source (§2.6b) | deployed manifest `data/config/ai26.sources.toml`: 67 feed / 30 web / 23 X / 15 Bluesky / 2 Mastodon / 5 YouTube / 5 scholarly; 0 podcast | 2026-11-30 |
| declared window and language scope | `configs/studies/ai26.example.yaml`: window 2026-09-01→2026-12-31, `timestamp_basis: source_publication_time`; elites `[en]`, grassroots/parliamentary `[en, fi]` | 2026-11-30 |
| proofreading scan (§7.1) | regex scan of `PHASE_1_PAPER.md` md5 `4dcd9dab18358d208abafd7c565eb9d3` for repeated words, double spaces, quote style, LaTeX superscripts | 2026-11-30 |
| Truth Social post | Politico 8 Oct 2026 2:18 PM MDT + Axios, Anadolu, Forbes, CNN, The Verge same day | 2026-11-30 |

## 7.1 Proofreading findings — reported, not applied

`AGENTS.md` allows agents to *report* typographical corrections. None of these is applied to the
manuscript; they are listed so Tomi can accept them in his own pass.

| # | where | finding | suggested fix |
|---|---|---|---|
| 1 | line 94, the formula | `\text{Us}^{\text{Affects}{1}}` and `\text{Frontier}^{\text{Affects}{2}}` are missing the subscript: the `1`/`2` sit in a group after `\text{Affects}` instead of under it, so the rendered formula shows `Affects1` as a superscript block | `^{\text{Affects}_{1}}` and `^{\text{Affects}_{2}}` (or `^{\text{Affects}1}`, but the subscript is the intent) |
| 2 | §3.1, Palonen terminology | the book alternates "mainstream populist dynamic" (section heading, p. 50) and "mainstreaming populist dynamic" (prose, p. 52) | fix one form in the manuscript and use it consistently; "mainstream" matches the heading |

Automated scan of the manuscript at `4dcd9dab…` found no repeated words, no double spaces inside prose,
and consistent curly quotation marks — those checks are clean, and I am not padding the list.

---

## 8. Open questions for Tomi

1. **Palonen & Vulović (2023)** — full bibliographic details for the expanded-formula attribution on p. 49. I did not verify them.
2. **"mainstream" or "mainstreaming"** populist dynamic — the book uses both; which term should the manuscript fix?
3. **Author-day** — is a new analytical unit acceptable in Phase 1, or does it belong to Phase 2 as a methods paper? It is implemented, but that is not the same as belonging here.
4. **Super Intelligence** — footnote, or nothing? My reading is that it is a good illustration of re-fixation and a poor one of competing populism.
5. **Wang et al. (2026)** — confirm initials if it is to be cited at all.
6. **Elite language scope** (§2.6a) — restate the declaration to match collection, restrict collection to
   English, or declare the non-English elite material as an unanalysed stratum? This is a sampling
   decision, so it is yours; the corpus cannot answer it.
7. **"podcasts" in §4.1** (§2.6b) — drop the word, qualify it, or configure podcast sources (the latter is
   a sampling change, not an editorial one)?
8. **Cugurullo's date** (§0.1) — `(2026)` by volume or `(2025)` by first publication? Both are defensible;
   the manuscript should pick one and be consistent with the other online-first entries.
9. **Author-day** remains open from Revision 1: it is implemented and it strengthens traceability, but a new
   analytical unit may belong to a methods paper rather than to a freeze pass.
