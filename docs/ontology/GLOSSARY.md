# Glossary: Stage 2 terms, drafted for review (#287)

One term per entry, in the sequence the issue specifies: **definition → source → operational criteria →
example and counterexample → evidence requirement → mapping**. Everything here is `draft` until Tomi approves
it; nothing in this file is authoritative for code or prompts yet.

**Rules this file follows.**

1. A definition that the text does not support is not used. Where the issue's own paraphrase and the book
   disagree, the book wins and the difference is recorded.
2. Locators are **chapter and section**, never page numbers: neither EPUB has printed folios (#287, and the
   rule from #782).
3. Every entry carries a **counterexample**, because a term that cannot be misapplied cannot be coded.
4. Theory is separated from engineering representation: the `mapping` line names the field or graph term that
   carries the concept, and says `none yet` where nothing does. A schema gap is a fact, not a TODO to hide.

Source keys: **HSS** = Laclau & Mouffe, *Hegemony and Socialist Strategy* (Verso 2014 [1985]); **OPR** =
Laclau, *On Populist Reason* (Verso 2005). The lineage and its refusals are in `THEORY.md`.

---

## lg.articulation — Articulation

**Definition.** "we will call articulation any practice establishing a relation among elements such that their
identity is modified as a result of the articulatory practice." — **HSS**, Ch. 3

**Scope.** A practice, not a relation and not a text. It requires (a) at least two elements, (b) a link, and
(c) a change in at least one element's identity.

**Operational criteria.** The record must show the elements before the link, the link, and the modification.
If nothing changes identity, it is co-occurrence, not articulation.

**Example.** A campaign links "the bill" to "electricity prices" and, in doing so, "the bill" stops meaning
"a technical amendment" and starts meaning "an attack on households".

**Counterexample.** Two topics mentioned in one video, with no change in what either means. That is
co-mention; the frequent error is to code it as articulation because the terms appear together.

**Evidence.** Spans or timestamps for each element, for the link, and for the modification; a single
co-occurrence cannot carry it.

**Mapping.** `laclaugpt:Articulation` (RDF); no Stage 1 field yet — Stage 1 records signifiers and actors, and
articulation is asserted in Stage 2 with evidence.

---

## lg.discourse — Discourse

**Definition.** "The structured totality resulting from the articulatory practice, we will call discourse."
— **HSS**, Ch. 3

**Scope.** A relational totality, not speech, not a genre, not "everything is discourse". HSS makes the point
explicitly by refusing the distinction between discursive and non-discursive practices — which is a stronger
claim than "language matters".

**Operational criteria.** A discourse is identified by its articulations and their partial fixations, never by
a topic label or a corpus boundary.

**Example.** The set of articulations through which "AI" is tied to competitiveness, security and national
future in a body of Finnish parliamentary speech.

**Counterexample.** "The discourse of the ministry" used to mean "documents published by the ministry". That
is a source, not a discourse.

**Evidence.** The articulations and their evidence; the analysis must be able to name what is inside and what
is excluded.

**Mapping.** `laclaugpt:DiscourseFormation` (RDF).

---

## lg.element — Element

**Definition.** "we will call element any difference that is not discursively articulated." — **HSS**, Ch. 3
(contrasted with *moment*: "The differential positions, insofar as they appear articulated within a discourse,
we will call moments.")

**Scope.** A status, not a kind of thing. The same signifier is an element in one discourse and a moment in
another — which is why the status belongs to the assertion, not to the vocabulary.

**Operational criteria.** Record the signifier and the discourse in which its status is judged; an element
status without a discourse is meaningless.

**Example.** "Innovation" as an element in a discourse that never links it to anything else.

**Counterexample.** Filing a word as "an element" in a codebook, as though the status were a property of the
word.

**Evidence.** The absence of articulation has to be evidenced too — the spans where the signifier appears
without being linked.

**Mapping.** none yet; the RDF profile has no element/moment status field.

---

## lg.moment — Moment

**Definition.** "The differential positions, insofar as they appear articulated within a discourse, we will
call moments." — **HSS**, Ch. 3

**Scope.** A position inside a discourse, produced by articulation. Not a "moment" in the temporal sense.

**Operational criteria.** Requires the discourse, the position, and the articulation that produced it.

**Example.** "The bill" as a moment in a discourse where it is articulated to household costs.

**Counterexample.** Using "moment" for a timestamp or a phase of a campaign.

**Evidence.** As for articulation.

**Mapping.** none yet.

---

## lg.field_of_discursivity — Field of discursivity

**Definition.** "such a system only exists as a partial limitation of a 'surplus of meaning' which subverts
it" — **HSS**, Ch. 3 — and, naming it: "Being inherent in every discursive situation, this 'surplus' is the
necessary terrain for the constitution of every social practice. We will call it the field of discursivity."
— **HSS**, Ch. 3

**Scope.** The outside that every discourse is constituted against: the surplus that prevents closure. It is
not "all other discourses" as a list.

**Operational criteria.** Identified by what a discourse must exclude to hold, and by the alternative meanings
that press on it. Practical proxy: competing articulations of the same signifier in the same period.

**Example.** The alternative meanings of "security" available in the same debate and not taken up.

**Counterexample.** Treating the field as a corpus of "other texts" that happens to be at hand.

**Evidence.** Competing articulations with spans; absence of a competitor cannot be asserted from one item.

**Mapping.** none yet.

---

## lg.nodal_point — Nodal point

**Definition.** "Any discourse is constituted as an attempt to dominate the field of discursivity, to arrest
the flow of differences, to construct a centre. We will call the privileged discursive points of this partial
fixation, nodal points." — **HSS**, Ch. 3

**Scope.** A privileged point of **partial** fixation. The issue's warning is exactly right: "not
automatically a frequent word."

**Operational criteria.** Requires (a) other signifiers whose meaning is fixed *by* this one, and (b) evidence
of the fixing. Frequency alone is not a criterion, and neither is centrality in a co-occurrence network.

**Example.** A term around which a campaign's other terms are made to mean something specific ("the people"
fixing what "elite", "freedom" and "welfare" mean in that discourse).

**Counterexample.** The most frequent hashtag in a dataset. That is a frequency, not a fixation.

**Evidence.** At least two other signifiers whose meaning is shown to depend on this one, in this material.

**Mapping.** `laclaugpt:NodalPointRole` (RDF role class); `role_candidate=nodal` in the Analysis ontology.

---

## lg.subject_position — Subject position

**Definition.** HSS adopts the term for the multiplicity of struggle positions — "the points of antagonism and
the forms of struggle – which we will from now on call the subject positions" — **HSS**, Ch. 1 — and treats
them as relationally constituted within discourse.

**Scope.** A position in a discourse, **not a person**. The same person can occupy several positions, and a
position can be occupied by nobody in particular.

**Operational criteria.** Recorded as a position with its articulation; never merged with an actor identity.

**Example.** "The taxpayer" as a position that a video invites its audience to occupy.

**Counterexample.** Assigning a subject position from a speaker's occupation or party membership.

**Evidence.** The discourse that constitutes the position, with spans.

**Mapping.** `laclaugpt:DiscursiveRoleAssignment` covers roles on signifiers; there is no subject-position
field yet.

---

## lg.antagonism — Antagonism

**Definition.** "This 'experience' of the limit of all objectivity does have a form of precise discursive
presence, and this is antagonism." — **HSS**, Ch. 3

**Scope.** The limit of objectivity manifested through an obstructing other. Not disagreement, not negative
sentiment, not conflict in general. HSS spends pages distinguishing it from "real opposition" and
"contradiction" precisely to stop the loose usage.

**Operational criteria.** Requires an identity whose constitution is blocked by an other, and the frontier
that the blockage produces.

**Example.** A discourse in which "the people" cannot be complete because "the elite" blocks it — with the
blockage shown in the material.

**Counterexample.** Two politicians insulting each other. That is conflict; nothing is shown to be
constitutively blocked.

**Evidence.** The identity, the blocking other, and the frontier; sentiment or tone is never sufficient.

**Mapping.** `laclaugpt:Antagonism` (RDF), `constructsAntagonism` (assertion).

---

## lg.equivalence — Equivalence (logic of)

**Definition.** "the logic of equivalence is a logic of the simplification of political space, while the logic
of difference is a logic of its expansion and increasing complexity." — **HSS**, Ch. 3

**Scope.** A relation among demands or positions constituted through a common opposition, while the
differences among them are retained. Equivalence is not identity: `lg.sameAs` is the error.

**Operational criteria.** At least two positions, a shared opposition, and the retention of their difference.

**Example.** Housing, wages and healthcare demands linked as "all blocked by the same government".

**Counterexample.** Two identical demands. That is redundancy, not equivalence.

**Evidence.** Spans showing the shared opposition and the distinctness of the linked demands.

**Mapping.** `laclaugpt:ChainOfEquivalence` (RDF), `hasEquivalentMoment`.

---

## lg.difference — Difference (logic of)

**Definition.** As above: "a logic of its expansion and increasing complexity." — **HSS**, Ch. 3

**Scope.** The articulation that preserves particularity; the counter-logic to equivalence, not its absence.

**Operational criteria.** Demands kept distinct and separately articulated.

**Example.** A programme that treats housing, wages and healthcare as separate sectoral questions with
separate solutions.

**Counterexample.** Reading "difference" as mere variety or as non-relation.

**Evidence.** The distinct articulations with spans.

**Mapping.** none yet; the RDF profile models the chain, not the difference pole.

---

## lg.hegemony — Hegemony

**Definition.** The concept whose genealogy the book traces: an articulatory practice that fills a hiatus in
necessity, becoming with Gramsci "the key concept in understanding the very unity existing in a concrete
social formation" (**HSS**, Ch. 1).

**Scope.** Not popularity, not majority, not influence. A hegemonic relation is contingent, articulatory, and
constituted through antagonistic frontiers.

**Operational criteria.** Requires contingency (an alternative was possible), articulation (something was
linked), and a frontier (something was excluded).

**Example.** A bloc formed by articulating heterogeneous demands around a common opposition, where no demand
had to be abandoned.

**Counterexample.** "The party achieved hegemony" meaning it won an election.

**Evidence.** The articulation, the alternative foreclosed, and the frontier — three separate things.

**Mapping.** none yet; hegemony is an assessment over a corpus, not a per-item code.

---

## lg.demand — Demand

**Definition.** The minimal unit of popular identity formation: "the notion of 'demand' is ambiguous in
English: it can mean a request, but it can also mean a claim" — **OPR**, Ch. 4.

**Scope.** A demand has a **state** (request or claim), a **satisfaction** status and an **articulation**. The
transition from request to claim is itself diagnostic of populism.

**Operational criteria.** Record what is demanded, of whom, in which state, and whether it is linked to other
demands.

**Example.** A neighbourhood association requesting a solution from the city, then continuing to demand it
after refusal.

**Counterexample.** Coding an unmet request as a "democratic demand" because it was unmet — see the next entry.

**Evidence.** The demand's wording, its addressee, and its articulation, each with spans.

**Mapping.** none yet; there is no demand record in any schema. This is the largest gap the glossary exposes.

---

## lg.democratic_demand — Democratic demand

**Definition.** "We will call a demand which, satisfied or not, remains isolated a democratic demand."
— **OPR**, Ch. 4

**Scope.** **Isolation** is the criterion, not frustration. This is the single most frequently inverted term in
the literature and in draft codebooks.

**Operational criteria.** The demand is not articulated into an equivalential chain. Satisfaction is recorded
separately and does not affect the classification.

**Example.** A residents' association's demand met locally, with no link to any wider bloc.

**Counterexample.** Treating every unsatisfied demand as democratic, or every satisfied one as not — both
invert the criterion.

**Evidence.** The absence of articulation (where else the demand appears) plus its outcome.

**Mapping.** none yet.

---

## lg.popular_demand — Popular demand

**Definition.** "A plurality of demands which, through their equivalential articulation, constitute a broader
social subjectivity we will call popular demands" — **OPR**, Ch. 4.

**Scope.** Requires a plurality and a chain. One demand cannot be popular in this sense, however popular it
is in the polling sense.

**Operational criteria.** Two or more demands, an equivalential articulation, and the broader subjectivity
that results.

**Example.** Housing, wages and healthcare demands articulated into one bloc.

**Counterexample.** A single demand with high support. Support is not articulation.

**Evidence.** The chain, with spans for each link.

**Mapping.** none yet.

---

## lg.empty_signifier — Empty signifier

**Definition.** The particular that comes to stand for the chain as a totality: "any popular identity needs to
be condensed around some signifiers (words, images) which refer to the equivalential chain as a totality. The
more extended the chain, the less these signifiers will be attached to their original particularistic
demands." — **OPR**, Ch. 4

**Scope.** Tendential emptiness, produced relationally; not meaninglessness, not vagueness as a stylistic
property.

**Operational criteria.** Requires an extended equivalential chain and a signifier whose attachment to its
original demand has weakened. The **counterexample is decisive**: a vague slogan over a single demand is not
an empty signifier.

**Example.** "Freedom" condensing a wide chain of heterogeneous demands.

**Counterexample.** An ambiguous hashtag with no chain behind it. Vagueness is not emptiness.

**Evidence.** The chain, and evidence that the signifier's particular attachment has thinned.

**Mapping.** `laclaugpt:EmptySignifierRole`; `empty_signifier_candidate` in the Analysis ontology.

---

## lg.floating_signifier — Floating signifier

**Definition.** "the second tries conceptually to apprehend the logic of the displacements of that frontier" —
**OPR**, Ch. 5. Its meaning is suspended between rival equivalential frontiers.

**Scope.** **Structurally different from emptiness, and the referents largely overlap** — "In practice,
however, the distance between the two is not that great. Both are hegemonic operations and, most importantly,
the referents largely overlap." (**OPR**, Ch. 5). The two roles therefore cannot be made mutually exclusive.

**Operational criteria.** Requires at least two competing frontiers articulating the same signifier
differently.

**Example.** "The small man", articulated both to a left popular camp and to a right-wing one.

**Counterexample.** Ordinary lexical ambiguity, or a word whose meaning simply changes over time.

**Evidence.** The competing articulations, each with spans, in the same period.

**Mapping.** `laclaugpt:FloatingSignifierRole`; `role_candidate=floating`.

---

## lg.heterogeneity — Social heterogeneity

**Definition.** "a constitutive heterogeneity which makes dialectical retrievals impossible" — **OPR**,
Ch. 5, conclusion. "Heterogeneity inhabits the very heart of a homogeneous space." — **OPR**, Ch. 5

**Scope.** An exteriority that has no common space of representation with the inside; not mere difference
within a system.

**Operational criteria.** Identify what cannot be represented in the chain at all, as distinct from what is
represented differently.

**Example.** A group whose demand has no place in the equivalential chain's terms.

**Counterexample.** A minority position that is simply outvoted — that is inside the space, as a difference.

**Evidence.** The exclusion from representation, shown in the material.

**Mapping.** none yet.

---

## lg.populism — Populism

**Definition.** "The emergence of the 'people' depends on the three variables I have isolated: equivalential
relations hegemonically represented through empty signifiers; displacements of the internal frontiers through
the production of floating signifiers; and a constitutive heterogeneity which makes dialectical retrievals
impossible" — **OPR**, Ch. 5, conclusion.

**Scope.** A **logic**, not an ideology, a tone or a party family. Three variables, three separate evidential
requirements.

**Operational criteria.** Each variable evidenced separately; the absence of one is recorded as absence, not as
a lower score.

**Example.** A movement with an equivalential chain, a contested frontier and an unrepresentable outside.

**Counterexample.** Any angry rhetoric about elites. Anger is not a variable.

**Evidence.** Three separate sets of spans. A single "populism score" is not admissible.

**Mapping.** none yet; populism is an assessment, not a per-item code.

---

## lg.subordination / lg.oppression / lg.domination — the three relations

**Definition.** HSS sets the task as identifying "the conditions in which a relation of subordination becomes
a relation of oppression, and thereby constitutes itself into the site of an antagonism." — **HSS**, Ch. 4

**Scope.** Subordination is a relation as lived; oppression is that relation articulated as antagonistic;
domination adds an external judgement of illegitimacy. They are not interchangeable, and resistance is not
automatic.

**Operational criteria.** Record which of the three is asserted, and on what evidence; do not infer oppression
from inequality, or resistance from oppression.

**Example.** A wage relation recorded as subordination; the same relation coded as oppression only where the
material articulates it as an antagonism.

**Counterexample.** Coding any unequal relation as domination.

**Evidence.** The material's own articulation for oppression; an explicit evaluative source for domination.

**Mapping.** none yet.

---

## lg.political_frontier — Political frontier

**Definition.** The division a discourse constructs between a popular camp and the power or adversary that
blocks it: the line that equivalential articulation draws around an "other". Draft source-grounded
paraphrase for review; the issue's initial definitions give "division constructed between a popular camp and
power/adversary" — **OPR**, Ch. 4. The exact wording must be verified against the edition before approval;
this entry is a draft like every other in this file.

**Scope.** A construction, not a pre-existing demographic or institutional boundary. It is constitutive of
the people/other relation, and it is drawn *by* articulation, so it belongs to a formation-level assertion,
not to a single utterance.

**Operational criteria.** Requires (a) two camps, (b) an equivalential relation binding one camp, and
(c) an excluded adversary. An ordinary electoral left/right opposition is not automatically a frontier; a
frontier has to be evidenced as constructed in the material.

**Example.** A movement equates heterogeneous demands as "us" against a governmental bloc described as
blocking them; the line between the two, as the material draws it, is the frontier.

**Counterexample.** A poll's party divide, or any two-sided disagreement. There the camps may exist, but
nothing shows an equivalentially constructed popular camp confronting an excluded other.

**Evidence.** The equivalential links that form the popular camp and the exclusion of the adversary, each
with spans; the frontier is not asserted on a single negative remark.

**Mapping.** none yet; frontier is a formation-level assessment like hegemony, not a per-item code.

---

## lg.affect — Affect (umbrella; affective investment)

**Definition.** "Naming and affect: naming helps constitute collective unity; affective investment in a
representative object is constitutive" — **OPR**, Ch. 4. Affect is the umbrella; the typed subcategories
Emotion, Sentiment and DisplayedAffect stay distinct (owner extension, 2026-12-10) because sentiment is
targeted evaluation, emotion may be expressed or reported, and Laclau's affect is reducible to neither.

**Scope.** A proposal-carrying concept that connects Stage 1 observation (displayed affect tied to
observable cues) with Stage 2 assertion (affective investment in a representative object). It is not a
sentiment score, and it is not an inference about private inner states.

**Operational criteria.** For displayed affect: observable cues only (face, voice, gesture, text), each
with modality and span. For affective investment: evidence that a representative object carries the
collective unity of a chain — never a single emotion word, and never a polarity label.

**Example.** A speaker's visible enthusiasm while naming "the people" is displayed affect; a movement's
repeated, invested naming of one emblem as the bearer of its chain is affective investment.

**Counterexample.** A sentiment score computed from a hashtag, or a claim that a smiling speaker "feels
hope" — the first cites no observable cue, the second infers a private inner state.

**Evidence.** Modality-anchored observable cues with spans for displayed affect; articulation evidence
(the equivalential links to the representative object) for affective investment.

**Mapping.** none yet; proposed fields `displayed_affect` / `affective_investment`, RDF none yet — draft
pending review.

---

## Coverage and gaps

| Term | Source verified | RDF term | Analysis field |
|---|---|---|---|
| articulation | HSS Ch. 3 | `laclaugpt:Articulation` | none |
| discourse | HSS Ch. 3 | `laclaugpt:DiscourseFormation` | none |
| element / moment | HSS Ch. 3 | — | none |
| field of discursivity | HSS Ch. 3 | — | none |
| nodal point | HSS Ch. 3 | `laclaugpt:NodalPointRole` | `role_candidate=nodal` |
| subject position | HSS Ch. 1 | `laclaugpt:DiscursiveRoleAssignment` (partial) | none |
| antagonism | HSS Ch. 3 | `laclaugpt:Antagonism` | none |
| equivalence | HSS Ch. 3 | `laclaugpt:ChainOfEquivalence` | none |
| difference | HSS Ch. 3 | — | none |
| hegemony | HSS Ch. 1 | — | none |
| demand | OPR Ch. 4 | — | **none — largest gap** |
| democratic / popular demand | OPR Ch. 4 | — | none |
| empty signifier | OPR Ch. 4 | `laclaugpt:EmptySignifierRole` | `empty_signifier_candidate` |
| floating signifier | OPR Ch. 5 | `laclaugpt:FloatingSignifierRole` | `role_candidate=floating` |
| social heterogeneity | OPR Ch. 5 | — | none |
| populism | OPR Ch. 5 | — | none |
| political frontier | OPR Ch. 4 | — | none |
| affect (umbrella) | OPR Ch. 4 | — | none (proposed: displayed_affect / affective_investment) |
| subordination / oppression / domination | HSS Ch. 4 | — | none |

**What the gaps say.** Eight of the twenty-three terms have an RDF class; only three have an Analysis field. The
remaining twenty have no representation, and the **demand** — the minimal unit of the whole theory — has none
anywhere. That is the finding of this pass, and it is why the demand record should be the first schema change,
not the last. `scripts/verify_ontology_glossary.py` prints these counts on every run, so the gap cannot quietly
stop being mentioned. (lg.affect is registered with a proposed field mapping but no deployed field, so it does
not move the with-field count.)

## Editing note

This document is edited collaboratively by the collective intelligence: an assemblage of Tomi Toivio
(tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.
