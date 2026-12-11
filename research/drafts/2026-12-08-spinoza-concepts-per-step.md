---
document: PROPOSED_CONCEPTS.md
status: proposal_for_owner_review
owner: Tomi Toivio
rule: nothing in this file is adopted; the concept lists are written by hand by the owner
sources_read:
  - spinoza-1677-ethics-elwes (private note: LaclauGPT-Private/literature/spinoza-1677-ethics-elwes.md, sha256 3b68e9c1213c77ff)
---

# Proposed concept lists per analysis step

This file proposes candidate concepts; it does not define the pipeline. Tomi writes the actual lists
for each step by hand. A proposal is a pointer — "this concept, from this place in this source, might
earn a slot here" — with the guardrail that stops it from being used as a classifier.

Locators follow each source's own system: Ethics = part/proposition (`III. vi`), note/scholium
(`II. xl, coroll.`). Pipeline step names are the ones in `LaclauGPT-Data-Analysis/laclaugpt/step_0*.py`.

## How to use this file

1. Read the row. The **Could license** column says what the concept would let the step *say*; the
   **Must not license** column says what it would let the step wrongly *infer*.
2. Keep, edit, rename or delete rows by hand. The agent does not write the final list.
3. A concept enters code only after it enters the owner's list, and only through a reviewed PR.

## step_01 — preprocess (segmentation, normalisation)

No proposal from Spinoza. The step operates on text units, and Spinoza has no theory of the sign;
importing "essence" here would turn a token into a metaphysical unit.

**Guardrail already in force (Saussure, II. xl note of the Ethics is not needed for it):** a cleaned
token is not a unit of meaning.

## step_02 — frame (framing and formation cues)

| Concept | Source | Could license | Must not license |
| --- | --- | --- | --- |
| *imaginatio* (knowledge of the first kind, from traces of the body) | Spinoza, *Ethics* II. xvii and II. xl, note ii | treating a frame as a *habitual way of imagining*, i.e. a stable pattern of association, rather than as a proposition the actor believes | calling a detected frame false, or an error to be corrected: for Spinoza imaginative knowledge is necessary, not defective |
| *affectus* as transition (pleasure = passage to greater perfection, pain = passage to less) | *Ethics* III, Definitions of the Emotions 1–3 | a vocabulary of *transition* in framing: what a frame promises or threatens, instead of a valence label | reading tone, sentiment or emoji as an increase or decrease of the power of acting |

## step_03 — summary (descriptive summary of a document)

No proposal. Summary is a representational act; the concepts that matter (adequacy, evidence) are in
step_05's guardrails, not here.

## step_04 — postprocess (cleanup, joins)

No proposal.

## step_05 — laclau (discourse-theoretical core)

| Concept | Source | Could license | Must not license |
| --- | --- | --- | --- |
| articulation / discourse as structured totality | Laclau & Mouffe, *Hegemony and Socialist Strategy* (1985), ch. 3 | the object of the step: relations of difference, not topics | that a co-occurrence or embedding distance *is* an articulation |
| nodal point | L&M ch. 3 | a privileged signifier that partially fixes a chain | centrality, frequency or degree as the concept (already in THEORY.md) |
| floating / empty signifier | L&M ch. 3; Laclau, *On Populist Reason* (2005) | a signifier whose meaning is contested / a signifier that holds a chain together by its emptiness | polysemy as empty signification; one document as evidence |
| equivalence / difference, antagonism, hegemony | L&M ch. 3 | the political grammar the corpus is read through | sentiment or negativity as antagonism; topic dominance as hegemony |
| **affective investment** | Laclau; philosophical root in Spinoza, *Ethics* III. xi (what increases or diminishes the power of acting) and III, Def. aff. 1–3 | naming the *investment* that turns a signifier into a quilting point, as a theoretically loaded term rather than "emotion" | that the investment is measurable in text; that Spinoza's *conatus* and Laclau's investment are the same concept (they are a translation, argued, not an identity) |

## step_06 — dna (discourse network analysis / claim–actor coding)

| Concept | Source | Could license | Must not license |
| --- | --- | --- | --- |
| statement / claim as the coding unit | DNA literature (bibliographic; verify in the project's own note) | coding what is said, by whom, with what relation | treating an actor node as a person's ideology |
| (no Spinoza proposal) | — | Spinoza's *conatus* is not an actor's interest; do not map it onto nodes | attributing striving, strategy or intent to a node |

## step_07 — sna (network measures and layout)

| Concept | Source | Could license | Must not license |
| --- | --- | --- | --- |
| common notions ("certain ideas or notions common to all men") | Spinoza, *Ethics* II. xl, coroll. (with II. xxxviii–xxxix) | a philosophical *limit* on comparison: what may be shared across actors is what their bodies/common properties share, not what an algorithm finds similar | that embedding proximity, cosine similarity or community detection is a common notion or a shared understanding |
| *potentia agendi* (power of acting) vs power over | *Ethics* III. xi; the *potentia/potestas* distinction is developed in the *Tractatus Politicus*, not the Ethics | keeping "power" two-valued in any measure that uses the word | a single "power" score; do not cite the Ethics for *potestas* |

## Optional Stage 3 — discursive-material knot / assemblage (disabled by default)

Spinoza is the ontological head of the continuum Carpentier's Stage 3 borrows from, so the proposals
here are ontological, not operational:

| Concept | Source | Could license | Must not license |
| --- | --- | --- | --- |
| *natura naturans* / *natura naturata* | *Ethics* I. xxix, note | distinguishing productive nature from produced nature when describing an assemblage | calling a platform, model or corpus *natura naturans* |
| *conatus* (endeavour to persist; the actual essence of a thing) | *Ethics* III. vi–vii | essence as tendency, which is what "assemblage capacities" later formalise | that a document, account or model "strives"; that an essence is observable from posts |
| adequate / inadequate ideas | *Ethics* II, Def. iv; II. xl, note ii | a graded vocabulary for interpretation (adequate vs partial), instead of binary "true/false coding" | that an LLM output is an adequate idea, or that a human code is one by default |
| bondage / freedom (being determined by affects vs acting from adequate ideas) | *Ethics* IV, preface; IV. lxvii | a critical vocabulary for algorithmic determination, without moralising users | that a user is "in bondage" to a platform; that freedom is a measurable state |
| *amor Dei intellectualis* | *Ethics* V. xxxii, coroll.; V. xxxiii | the endpoint of the immanence argument, for the theory section only | any empirical or consciousness claim |
| thing-power | Bennett, *Vibrant Matter*, p. 3 | a name for the recalcitrance of matter inside an assemblage | a measurable property of a document or platform |
| actant; distributive agency | Bennett, pp. 9, 21 ("an actant never really acts alone") | describing an event as a confederation of human and non-human actants | a single cause (platform, algorithm, author) for a compound effect |
| assemblage as "ad hoc grouping" | Bennett, p. 23 (after Deleuze & Guattari) | the event-space shape of an arena, as opposed to a container | a group label, a partition of the world, or a schema entity |
| correlationism and its exit | Shaviro, *The Universe of Things*, Introduction | why the Stage 3 theory claims realism at all, and what that claim costs | that rejecting correlationism relaxes evidential standards |
| panexperientialism / panpsychism | Shaviro, chs. 3 and 5 ("mentality is a basic property of matter"; Whitehead's version as "antireductionalist naturalism") | the metaphysical thesis that the author reads into new materialism and speculative realism | that it is testable, or that it licenses attributing feeling to a model |
| *aisthesis* (aesthetics as first philosophy) | Shaviro, ch. 7 | affect and feeling as constitutive of relation, not decoration | sentiment analysis as a measure of feeling |


**Author's reading (2026-12-08):** Tomi reads new materialism and speculative realism as panpsychism, as he does Deleuze and Guattari. The table above keeps the distinction between that reading and the authors' own words — Bennett calls her position *vital materialism* and refuses both vitalism and mechanism; Shaviro *argues* that vital materialism and OOO entail panexperientialism. Both readings are recorded in `THEORY.md` §1.1.

## Deliberately absent

- **multitude** — *Tractatus Politicus*, not the Ethics; Hardt and Negri's reading is a reading.
- **potestas** (power over) — political treatise; do not source it from the Ethics.
- **hegemony, articulation, ideology, discourse** — not Spinoza's concepts; they enter through
  Laclau and Mouffe, and the Ethics must not be cited as their ground.
- **"more geometrico" as method** — the geometrical order is a literary form, not a licence to treat
  corpus features as definitions or essences.

## Provenance

Source note: `LaclauGPT-Private/literature/spinoza-1677-ethics-elwes.md` (Elwes translation, Project
Gutenberg #3800, 91 080 words, sha256 `3b68e9c1213c77ff…`). Locators were verified against that file;
page numbers are deliberately absent because the edition is unpaginated.

---

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective intelligence
assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**. Tomi Toivio remains
responsible for scientific decisions and final text; agent contributions are proposals subject to human review.

LaclauGPT
