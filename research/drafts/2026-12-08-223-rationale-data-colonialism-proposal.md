# Widening AI26's rationale — data colonialism, four theoretical resources, and what it would cost

**Status:** proposed, 2026-12-08; agent research-design proposal for Tomi. Deliverable for items 2–6
of [#223](https://github.com/TomiToivio/LaclauGPT/issues/223), which is an explicitly *design*
issue: *"no immediate changes to locked core analysis, existing codebooks, datasets, collection
scope, infrastructure or manuscripts."*

**Nothing here is implemented.** No codebook, schema, prompt, sampler, dataset, dashboard or
manuscript is created or changed by this file. No manuscript text is quoted as a proposal for
replacement; §4.1 is quoted only to locate where a change *would* land. Steps 1–7 of
`LaclauGPT-Data-Analysis` stay TOMI-LOCKED.

**Sources read for this proposal:** `LaclauGPT_Ideological_Contestation_Over_AI.md` §4.1,
`docs/AI26_REFERENCE_CASE.md`, `docs/AI26_ARENA_CONTRACT.md` (#214 owner decision),
`docs/AI26_FORMATIONS.md`, `docs/ACDT_METHOD_CONTRACT.md`, `docs/CANONICAL_DATA_CONTRACT.md`,
`docs/PUBLICATION_PLAN.md` (#210), and the six private notes in `LaclauGPT-Private`
`literature/` (Couldry & Mejias 2019; Hung 2024; Mohamed, Png & Isaac 2020; Chatterjee 2024;
Tierra Común 2023; Galloway 2004).

---

## 0. The owner's decision comes first

The revised rationale is Tomi's to approve (item 1 of #223). This document is the material for
that decision: what the shift would change, what it would cost, and what it cannot license. It
argues for a **bounded** version of the shift, and says plainly where it thinks the ambitious
version is dangerous for the 31 December deadline.

## 1. The shift, in one paragraph

AI26 currently asks how AI is articulated in ideological contestation across three arenas
(`docs/AI26_ARENA_CONTRACT.md`), with Laclau/Palonen discourse theory, sociotechnical imaginaries
and the formula of populism as its interpretative apparatus. The proposed shift is that the object
becomes **far-right populism articulated with technofeudal cybercapitalism** — that is, not only
*what people say about AI*, but *how AI's political economy is discursively converted into
populist grievance and frontier politics*. In a Laclauan vocabulary: the chain of equivalence
around "the people" gains a new link (extraction by platforms/data centres/AI capital), and the
antagonist slot is increasingly filled by a techno-capitalist elite rather than (only) by migrants,
Brussels or the media.

That is a **change of the paper's object**, not a change of its method. It does not require new
pipeline code, a new model, a new corpus, or rewriting §4.1. It requires: (a) an explicit
position on what "technofeudal cybercapitalism" names and how it will be observed; (b) a place in
the codebook where political-economic claims can be recorded distinctly from ideological ones; and
(c) a decision about whether the *empirical* study expands to data-colonialism material or whether
that material stays contextual. Sections 3–7 below address (a)–(c); §8 prices them.

## 2. Where the current design already stands

Three findings from reading the current artefacts:

1. **§4.1 already carries the hook.** It states that analyses *"should remain attentive to whose
   labour, environments, and political agency appear within the sampled discourse, including
   references to communities outside these regions"*, and that the corpus *"cannot establish the
   perspectives of populations whose own discourse has not been collected"*. A data-colonialism
   theme is the systematic development of that sentence — not a foreign body in the manuscript.
2. **The arena contract fixes the object at actor level.** `AI26_ARENA_CONTRACT.md` v1 defines
   `elites`, `parliamentary` and `grassroots` as *positions in a political field*. Political economy
   is not an arena and cannot be added as a fourth one: a data centre is not an arena, and an
   extraction relation is not an actor. Adding "data colonialism" as a fourth arena would be a
   category error and should be rejected explicitly.
3. **The formation vocabulary is closed at six sensitising labels** (`accelerationism`,
   `doomerism`, `left-wing accelerationism`, `ai safety`, `ai critical`, `anti-ai`) and is already
   declared non-exhaustive. Data-colonial and technofeudal articulations have **no home** in it.
   They do not need a seventh label; they need a *dimension* (§7).

What this means: the shift is genuinely new in its **political-economic layer**, not in its
arenas, not in its method, and not in its data.

## 3. Four theoretical resources — what each can and cannot do

The issue asks for the *distinct capabilities* of neo-Marxist political economy, post-Marxist
discourse theory, Luhmannian second-order observation, and optional assemblage/posthumanist
approaches. The discipline that matters here is simple: **one method, several contexts**. A resource
that cannot be operationalised stays interpretive; it may not silently become a coding rule.

| Resource | What it can do | What it cannot do | Where it enters |
|---|---|---|---|
| **Neo-Marxist political economy** (technofeudalism, cybercapitalism, data colonialism: Couldry & Mejias 2019; Hung 2024; Srnicek; Varoufakis) | Names the mechanism: appropriation of life-as-data, rents from control of infrastructure, dependency between global/meso/local layers (Hung's three-layer scheme) | Cannot read a speech act; produces no categories for discourse; its "transition" claims (feudalism? capitalism?) are contested and not ours to settle | **Context and indicator design.** Supplies the *content* of the political-economic code (§7), and the negative test in §4 |
| **Post-Marxist discourse theory** (Laclau; Palonen's formula of populism) | The operational core: chains of equivalence, empty and floating signifiers, frontier construction, antagonism, demands → identities — already the project's method | Cannot establish ownership, extraction or value capture; a purely discursive design will *describe* technofeudal talk without verifying any of its referents | **Method.** The apparatus that classifies how the political economy is *articulated*, not whether its description is true |
| **Luhmannian second-order observation** (systems theory: Baraldi, Corsi & Esposito) | Explains *selection*: why the political system takes AI in through its own code (power/legality, government/opposition), why a theme becomes political only when it can be converted into a decision; makes the observer's position visible | Cannot explain capital; treats "the economy" as an environment, which is precisely what a political-economy critique refuses; risks relapsing into functionalist quietism | **Interpretive layer for the parliamentary arena** and for the paper's method section (why our own distinctions are contingent) |
| **Assemblage / posthumanist approaches** (DeLanda; Braidotti; Haraway) | Re-describes the object as heterogeneous assemblages (models, GPUs, water, labour, law), resists actor-centric ontology, supports the cyborg/panpsychic framing of the wider project | Supplies no coding scheme, no validation, no falsifiable claim; its vocabulary is easy to use decoratively | **Frame and optional Stage 3 only.** Never a core codebook dimension in this study |

The practical corollary, stated as a rule: **political economy supplies the referent, discourse
theory supplies the articulation, systems theory supplies the selection, posthumanism supplies the
frame.** A sentence that mixes them without saying which is doing which is not codeable.

## 4. "Data colonialism" as a testable claim, not a mood

If the theme is adopted, it must be codeable. The six sources converge on a **three-part test**;
Couldry & Mejias supply it, Hung operationalises it, Mohamed et al. name its continuation, Tierra
Común shows what resistance to it looks like.

A passage counts as articulating a **data-colonial relation** only when it contains all three:

1. **Appropriation** — human activity is rendered as data and taken (not "shared", not "used with
   consent" in the passage's own framing);
2. **Asymmetry of power or ownership** — a named or implied centre holds the infrastructural
   position (platform, cloud, model, data centre, chip supply) and a periphery supplies;
3. **Value capture** — value flows to that centre, or the periphery is left with costs (labour,
   water, land, rent, dependency).

Two rules keep this honest:

- **Do not presuppose the transition.** "Technofeudal" is a hypothesis about a change in the form of
  capitalism, not an established fact. Code *claims about* it (feudal metaphor, rent, cloud
  serfdom) separately from *evidence for* it. The paper may say that actors articulate a
  technofeudal imaginary; it may not say the economy has become feudal. That would need an
  economics the study does not do.
- **Distinguish three neighbouring concepts** that current discourse conflates: **platform
  capitalism** (business model), **surveillance capitalism** (data extraction for prediction),
  **data colonialism** (the colonial relation of appropriation). Galloway (2004) is the guard
  against the commonest error in this family: *decentralised therefore free*. Protocol shows
  control relocating into standards; the same argument applies to "open" models.

## 5. Evidence-linked research questions (proposals only)

Each RQ names the evidence that would answer it and the arena it lives in. None is a rewording of
an RQ Tomi has already fixed; they are candidates for the revised rationale.

1. **RQ-A (parliamentary, FI).** How do Finnish parliamentary and governmental texts articulate
   AI's political economy — as national opportunity, as security dependency, as extraction to be
   regulated, or as a frontier to be won? *Evidence:* plenary speeches, committee statements,
   government programmes, ministry strategies. *Test:* the three-part test of §4.
2. **RQ-B (elites, global).** Does the global elite frontier shift from "safety vs acceleration" to
   "who owns the stack"? I.e. does the antagonism move from *humanity vs machine* to *periphery vs
   metropole* (Hung's global layer; Mohamed et al.'s metropole/periphery)? *Evidence:* manifestos,
   blogs, testimony, corporate filings.
3. **RQ-C (grassroots, global + FI).** Which concrete grievances (data centres, water, land,
   copyright, labour, surveillance) get articulated into populist chains — and against whom is the
   frontier drawn (state, EU, "big tech", or a national elite)? *Evidence:* campaigns, local
   conflicts, petitions, protest communication; Tierra Común's repertoires as the vocabulary of
   what to look for.
4. **RQ-D (cross-arena).** Is there documented **uptaker** — the same articulation moving from
   elite or grassroots into parliamentary text — or only vocabulary similarity? *Evidence:*
   temporal sequence, explicit attribution, institutional uptake (§4.1 already demands exactly
   this discipline; this RQ makes it the object).
5. **RQ-E (second-order, method).** Through which code does the political system observe AI: power
   (who decides), legality (does it comply), security (who threatens), or economy (does it
   compete)? *Evidence:* how the same AI item is framed across committee, ministry and party
   documents. *This is the Luhmannian contribution made empirical without importing its ontology.*

## 6. Sampling: inclusion, exclusion, and the order of work

The issue asks for criteria. The recommendation is **Finnish parliamentary first**, then global
event layer, then Finnish second-order material — the order in which the design can actually be
completed.

**Inclusion**

- **Parliamentary (priority).** Plenary and committee material, government programmes and
  strategies, party programmes, election communications; Finland first, EU institutions second.
- **Elite (global).** Named frontier actors by institutional position and visibility (the arena
  contract's criterion), plus the political-economic documents they produce (testimony, filings,
  manifestos).
- **Grassroots (global, then FI).** Mobilisation *around AI* — data centres, surveillance,
  labour, copyright, water/land — with the relevance gate applied before substantive analysis.
- **Event layer (first-order, global).** Events that reorder the field: export controls, chip
  policy, model releases, EU AI Act implementation, national sandboxes. This is Hung's global
  layer and it is *not* discourse — it is the referent against which discourse is read.

**Exclusion**

- Material in which AI is not the object (the relevance gate decides, and its exclusion reason is
  retained).
- Any arena assignment derived from an author identity, a platform or a hashtag.
- Re-identification of grassroots participants; individual-level attributes beyond what the
  speaker made public in the act of speaking.
- Claims about populations whose discourse was not collected (§4.1, already stated).
- "Technofeudalism" as a periodisation claim; only its articulation is coded.

**Order of work.** (i) parliamentary FI (existing pipeline, existing arena), (ii) event layer as a
dated register (no NLP needed), (iii) elite global, (iv) grassroots global — the reverse of current
volume, which is the point of the correction in #681.

## 7. Candidate codebook dimensions (proposals, not adopted)

These are **dimensions alongside the six formation labels**, not replacements for them, and not new
labels. Each is a proposed *field* with a closed value set and an evidence requirement.

| Proposed dimension | Values (draft) | Evidence required | Why it is not a formation label |
|---|---|---|---|
| `political_economy_claim` | `none` / `national-opportunity` / `security-dependency` / `extraction-critique` / `frontier-competition` / `sovereignty` | quoted span + one-line gloss | describes *what is claimed about the economy*, not the ideological formation doing the claiming |
| `data_colonial_relation` | `absent` / `asserted` / `documented` (the three-part test of §4) | the span satisfying all three parts, or `absent` | separates rhetoric from evidence; a `documented` value needs the relation in the text, not the analyst's knowledge |
| `antagonist` | `state` / `eu` / `big-tech` / `national-elite` / `migrants` / `media` / `other` / `none` | the named or implied frontier | the Laclauan slot, made explicit — currently implicit in interpretation |
| `technofeudal_vocabulary` | `absent` / `feudal-metaphor` / `rent` / `cloud-serfdom` / `enclosure` | quoted span | records that the *imaginary* is present without endorsing the periodisation |
| `second_order_code` (parliamentary only) | `power` / `legality` / `security` / `economy` / `science` | the decision-context of the passage | Luhmannian selection made observable; not applicable outside institutional text |
| `observation_level` | `first-order` / `second-order` | who is observing whom | guards against treating a report about a report as a primary claim |

Two consequences worth naming before anyone implements them: (a) these fields multiply coding
work per document and would need a **bounded pilot** (e.g. 60 parliamentary documents) with
inter-coder agreement before any full pass; (b) they belong to Stage 3 / optional tooling, not to
the TOMI-LOCKED steps, and must not be retrofitted into them.

## 8. What this costs the four manuscripts and the 31 December deadline

Only the **AI26 project plan** has a deadline (31 Dec 2026, #210). The others are TBD. The risk is
therefore concentrated and avoidable.

| Option | Effect on the plan | Risk | Assessment |
|---|---|---|---|
| **A. Rewrite §4.1 around technofeudal cybercapitalism** | New rationale, new RQs, new codebook, new sampling | High: a month of work re-opened ten days before a deadline; empirical base unchanged, so the plan would promise more than the data can show | **Not recommended** |
| **B. Add a bounded political-economy layer** — one §4.1 paragraph, RQ-A/B candidates, §7 dimensions as *proposed* Stage 3 fields with a pilot plan | Plan becomes sharper; deadline holds; no relabelling of existing data | Medium-low: needs one honest paragraph about what is *not yet* measured | **Recommended** |
| **C. Keep the plan as is; data colonialism stays contextual reading** | No change | Low short-term; leaves the GDS/DS-colonisation expertise unused and the paper's political economy thin | Acceptable fallback |
| **D. Expand the empirical study now** (new collection on extraction conflicts) | New sampling, new codebook, new validation | High; #681 already shows parliamentary collection under-instrumented | **Not before the deadline** |

Under option B the four manuscripts are affected asymmetrically: the **plan** gains one paragraph
and two candidate RQs; **AC/DT Discourse Engine** is untouched (its method already covers
articulation); **Assemblages and Graphs** is where the assemblage vocabulary could later live
(optional Stage 3); **Preliminary Results** gains nothing until there is data, and must not
anticipate the layer. No manuscript text is proposed for replacement in this document.

**A drafting suggestion, not an edit:** if Tomi adopts B, the natural insertion point is the
sentence in §4.1 about *"whose labour, environments, and political agency appear within the sampled
discourse"* — extend it to say that the analysis distinguishes *claims about* AI's political
economy from *evidence of* it. That single sentence is the whole theoretical shift in operational
form.

## 9. Decisions requested

1. **Approve, narrow or reject the revised rationale** (§1), and in particular: does "technofeudal
   cybercapitalism" stay a *hypothesis the actors articulate*, or become a *claim the paper
   makes*? Recommendation: the former.
2. **Choose an option in §8** (recommendation: B).
3. **Confirm the empirical boundary**: data colonialism as a coded dimension on existing material
   (B) versus new collection (D). Recommendation: B now, revisit after the deadline.
4. **Confirm the arena reading**: political economy is a dimension, not a fourth arena.
5. **Decide on the §7 pilot**: 60 parliamentary documents, two coders, before any full pass.

## 10. What this does not establish

- It does not establish that Finnish parliamentary discourse contains data-colonial articulations;
  that is RQ-A's question, and no count exists yet.
- None of the six sources is evidence about Finland. They are theory and global repertoires.
- It does not establish that "technofeudalism" describes the present economy. It proposes to study
  the *articulation* of that claim, and says so.
- It does not validate the §7 dimensions; they are draft fields needing a pilot and agreement
  statistics before use.
- One known inconsistency is left for a separate one-line change rather than fixed here: the merged
  schema `schemas/ai26_arena_v1.json` uses the singular id `elite`, while the owner's
  `AI26_ARENA_CONTRACT.md` uses `elites`. Two vocabularies for one arena is exactly the failure
  #214 was meant to prevent; it needs a reconciliation commit, not a silent alias.
