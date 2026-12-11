# Clegg, *Frameworks of Power* (2nd ed., 2023): summary and fit

Source added on the recommendation of an AC/DT and HEPP colleague, 2026-12-10.

Stewart R. Clegg (2023). *Frameworks of Power*, 2nd edition. London: SAGE. First edition 1989.
Read: the 2nd-edition preface and "Frameworks of Power Revisited", Ch. 3 (intention and
disposition), Ch. 4 (non-decision-making), Ch. 8 (circuits of power, organization). Chapter-level
claims below are from those parts; the middle chapters on Hobbes, Weber, Dahl, Bachrach & Baratz,
Lukes and Foucault were skimmed, not read line by line.

## What the book argues

Clegg reviews the canonical frameworks of power and finds each one true but partial: Hobbes and
Weber on authority and domination, Dahl's behavioural first face (A gets B to do what B would not
otherwise do), Bachrach & Baratz's second face (non-decision-making, the mobilisation of bias), Lukes'
third face (interests and latent conflict), and Foucault on disciplinary power. His own contribution
is to stop treating these as rival answers to one question and to treat them as **different circuits
through which power passes**.

### The three circuits

| Circuit | Clegg's question | Canonical relatives |
|---|---|---|
| **Episodic** | Who gets whom to do what, here and now? | Dahl, the first face |
| **Dispositional** | What standing capacities, rules and positions make that possible without being exercised? | Wrong's dispositional concept, Weber's domination, Lockwood's social integration, the second face |
| **Facilitative** | How do techniques, routines and material arrangements produce and reproduce the conditions under which the other two work? | Foucault's discipline, Lockwood's system integration |

Two further moves carry most of the analytical weight:

- **Organization is what fixes power.** Agency is not a property of persons but something *achieved*
  through organization — "the stabilizing and fixing factor in circuits of power". A theory of power
  has to be a theory of organization.
- **Rules fix relations of meaning and membership.** The dispositional circuit is made of rules that
  settle who counts, what counts, and what may be done; the facilitative circuit is made of techniques
  that hold those settlements in place.
- **An "economy of power"** is a relation that runs only through the episodic circuit: it needs no
  struggle over meaning or membership, so it is the cheapest form power can take. Resistance is
  strongest when it moves *out* of the episodic circuit — it must rework meaning, membership or
  technique, which is why resistance is harder than power and why "powers of the weak" are real but
  oblique.
- Power is a **field of force with privileged nodal points**, not a thing possessed. The analyst's
  question is not "who really has power" but by which practices certain positions came to be
  privileged.

### Where it sits next to Laclau

The vocabulary overlaps in one specific place: Clegg's dispositional circuit is a theory of how
meaning and membership get *fixed*, and "fixity of meaning" is exactly what he credits Laclau and
Mouffe with theorising. What Clegg does not have is the logic of equivalence, the empty signifier, or
a theory of how a particular claim comes to stand for a universal one. Conversely Laclau and Mouffe
have no account of technique, organization or the material reproduction of a settlement. The two are
therefore complementary rather than competing: **articulation explains how a frontier is built;
circuits explain what holds it in place once built, and what an actor must do to unbuild it.**

## How useful for #833 (political-science strategy, entity resolution)

**Low for the first priority, medium for the layer above it.** Concretely:

- #833's first deliverable is multilingual entity resolution — mentions, aliases, stable ids,
  merge/split history. Clegg supplies no entity types, no alias rules, no jurisdiction model. Nothing
  in this book should enter that pipeline.
- Where it earns its place is the **role and position fields of the entity registry**. Clegg's
  dispositional circuit gives a principled reason to record *institutional position* (minister,
  committee chair, party leader, rapporteur, spokesperson) as a standing capacity, distinct from the
  episodic actions in which it is exercised. That is a small, real gain: it turns "MP" from a type
  into a position with rules, and it gives the registry a vocabulary for why the same person appears
  with different capacities in different arenas.
- Second gain, for Stage 3 rather than #833: distinguishing episodic from dispositional claims stops
  the pipeline from reading "X said Y" as an exercise of power when it is only a position being
  occupied.

Nothing here justifies a new NER class, a new resolver, or a change to the #833 acceptance criteria.
Recommendation: cite it in the strategy's methodological notes and use it when the role/position
fields are designed; do not put it on the critical path.

## Does it work with Luhmann?

Partly, and the disagreement is instructive rather than fatal.

**Where they converge.** Both refuse power-as-possession and both refuse a sovereign centre. Luhmann's
medium of power operates through symbolically generalised communication; Clegg's dispositional and
facilitative circuits are, in Luhmann's language, *structures* — the rules and programmes that make
episodic communication possible. Our existing Luhmann codebook already lists `power/no-power` as a code
candidate for the political system, which is the same intuition from the other direction.

**Where they cannot be merged without a decision.** Luhmann's unit is communication; there are no
actors, only communications that attribute action to persons. Clegg's unit is achieved agency —
organization is the fixity that makes agency real. A pipeline cannot hold both as the same object: an
annotation that says "the ministry did X" is a communication in Luhmann's frame and an actor-action
pair in Clegg's. This is the same Actor/Person tension already recorded in
`docs/ONTOLOGY_MAPPING.md` for Stage 1.

**How they compose, if we want both.** Treat them as orthogonal axes and never collapse them:

- **Luhmann axis** — *which* communication system is being observed (politics, law, economy, mass
  media…), i.e. which code makes the communication intelligible.
- **Clegg axis** — *how* power is organised in this instance (episodic exercise, dispositional
  position, facilitative technique).

A minister announcing a regulation is politics-system communication (Luhmann) carried by a
dispositional position and exercised episodically (Clegg). Neither axis predicts the other, which is
the test of a useful cross-tab.

## Proposed implementation

1. **A separate codebook, not an extension of the multimodal ontology.**
   `codebooks/public/clegg_power_circuits_v1.yaml`, `1.0.0-experimental`, following the Luhmann
   codebook's uncertainty policy: circuit candidates, prototype terms, cautions, "unknown/mixed"
   allowed, evidence spans required. Stage 1 describes; power is an interpretation and belongs to
   Stage 3.
2. **Three fields, all optional and all evidence-bearing**, on Stage 3 readings:
   `power.circuit` (`episodic` / `dispositional` / `facilitative` / `mixed` / `unknown`),
   `power.positions` (institutional positions invoked), `power.rules_referenced` (which rule or
   technique is doing the fixing). Plus `power.resistance` where the material shows it.
3. **A cross-tab, never a merge.** Graph edges carry both `system` (Luhmann) and `circuit` (Clegg);
   a query can then ask for "dispositional power inside law-system communication" without either
   theory having to absorb the other.
4. **Do not add it to Stage 1.** The Stage 1 contract just landed (#228, PR #861) and is deliberately
   descriptive. Adding a power vocabulary there would smuggle interpretation into description.
5. **Do not gate any collection or resolution work on it.** It is a Stage 3 interpretive resource.

## Open questions for the owner

- Should `power/no-power` in the Luhmann codebook and Clegg's episodic circuit be declared equivalent,
  or kept as two independent operationalisations of the same idea? My reading: independent — one is a
  code, the other a mode of exercise — but this is a theoretical call, not a technical one.
- Is institutional position a property of the *entity registry* (#833) or of the *reading* (Stage 3)?
  Recording it in both risks two sources of truth; recording it only in readings loses reuse.
- Does HEPP's AC/DT usage already have a house reading of Clegg? If a colleague recommended the book,
  that recommendation may carry a specific intended use that should be asked about rather than guessed.

---

*Collaborative assemblage: Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.*
