# Glossary: Stage 2 terms, drafted for review (#287)

One term per entry, in the sequence the issue specifies: **definition → source → operational criteria →
example and counterexample → evidence requirement → mapping**. Everything here is `draft` until Tomi approves
it; nothing in this file is authoritative for code or prompts yet.

**Related:** [Core terms inventory (Phases 0–2)](CORE_TERMS_PHASES_0_2.md) · [Unified ontology layers](UNIFIED_LAYERS.md) · [Application profile](TWO_PHASE_APPLICATION_PROFILE.md) · [Theory grounding](THEORY.md)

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

## lg.chain_of_equivalence — Chain of equivalence

**Definition.** The concrete grouping node formed when a plurality of demands is equivalentially articulated
into a broader subjectivity: "the chain of equivalence" through which popular identities are produced. —
**OPR**, Ch. 4 (Demands and popular identities; Naming and affect). The chain is the operational node of the
equivalence logic: `lg.equivalence` is the logic, the chain is the identifiable relational assertion that
binds the demands together.

**Scope.** Not every set of related demands, and not a conceptual synonym for "equivalence". A chain exists
only where several demands (or positions) are linked through a shared opposition while their differences are
retained, and where the linking is claimed or evidenced as such — an articulation, not a co-occurrence.

**Operational criteria.** At least three elements, a shared opposition, and evidence of the linking claim;
the chain is recorded as a grouping node with the demand identities it binds. Absence of the shared opposition
means no chain regardless of thematic similarity.

**Example.** Housing, wages and healthcare demands articulated as "all blocked by the same government",
together forming a popular chain.

**Counterexample.** A topic-model cluster of three grievances that co-occur in the corpus but are never
linked by any actor. Thematic closeness is not articulation.

**Evidence.** Spans for each linked demand, for the shared opposition, and for the claim that links them; a
single mention or a corpus-level co-occurrence cannot establish a chain.

**Mapping.** none yet beyond `lg.equivalence`'s `laclaugpt:ChainOfEquivalence`; whether the chain as a reified
grouping node needs its own class (e.g. `laclaugpt:EquivalentialChain`) is a schema decision for review.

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

## lg.contingency — Contingency

**Definition.** The non-necessity of any particular articulation, order or identity: that things are
articulated this way but could have been otherwise. Laclau and Mouffe's premise that the social is open
and never finally sutured — no element's identity is guaranteed by an underlying necessity, so every
articulation is contingent (**HSS**, Ch. 3). The non-necessary character of articulations is what makes
hegemony possible at all: hegemony is the contingent articulatory practice that fills a hiatus in
necessity.

**Scope.** A property of articulations, orders and identities — not of events in a probabilistic sense.
Do not conflate contingency with randomness, chance or unpredictability, and do not treat a frequent or
observed regularity as necessary.

**Operational criteria.** For a candidate order or articulation, ask whether the material shows it was
constructed rather than given: alternatives existed, the link required work, or it could have been
otherwise. Record the evidence of non-necessity (competing articulations, failed alternatives,
dislocations) separately from evidence of mere co-occurrence or frequency.

**Example.** Two demands linked by a common adversary could have been linked differently or not at all;
the link is an articulation whose contingency is shown by the presence of alternative equivalential
projects in the field.

**Counterexample.** "The petition got 10 000 signatures, so the demand is necessary" — volume is not
necessity; a frequent demand may be thoroughly contingent. Equally, an unpredictable event is not thereby
a contingent **articulation**; contingency here is about the constructedness of social relations, not
about prediction.

**Evidence.** The alternatives or foreclosures that establish non-necessity, each with spans; absence of
evidence of alternatives is not itself evidence of necessity.

**Mapping.** none yet; like hegemony, contingency is evaluated at formation level, not per item.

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

## lg.political_frontier — Political frontier

**Definition.** The internal division a popular discourse constructs: "the political frontier" is an
equivalential division between a popular camp and power/the adversary, not a pre-given social cleavage —
**OPR**, Ch. 4 (and Ch. 5 for its dependence on floating signifiers and social heterogeneity).

**Scope.** A frontier is a *constructed relation* between two poles (popular camp / power or adversary), each
pole internally held together by equivalence. It is not a census category, not an administrative boundary,
and not a synonym for "polarisation" in the survey sense. Keep the frontier distinct from the mere presence of
conflict or disagreement.

**Operational criteria.** Record both poles, the signifiers that name them, and the equivalential links that
constitute each pole; evidence must show an internal unity (equivalence) and an external exclusion
(antagonism). A frontier without an evidenced camp-and-adversary structure is not codeable as a frontier.

**Example.** "The people" versus "the elite" named as such, with heterogeneous demands linked to the popular
pole and a common obstruction attributed to the adversary — a frontier constituted by the discourse itself.

**Counterexample.** A statistical split in voter opinion, a party-political disagreement within one bloc, or
an administrative boundary. A frequent opposition word pair without evidenced equivalential camps is not a
frontier.

**Evidence.** Spans naming each pole, spans linking demands to the popular camp, and spans attributing
obstruction to the adversary; at least two poles must be evidenced.

**Mapping.** none yet; a frontier is a candidate grouping node (two poles + relations), but no schema field
carries it today.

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

## lg.naming_and_affect — Naming and affect

**Definition.** Naming helps constitute collective unity: it is through a name that a heterogeneous chain of
demands acquires a common identity, and the name's own materiality becomes part of the political operation —
"if the name becomes the ground of the thing, its own materiality" participates in the constitution of the
unity (paraphrase of the **Naming and affect** passage, **OPR**, Ch. 4; the constitutive role of affective
investment in an object of representation is developed further in Ch. 6 on representation).

**Scope.** A constitutive relation, not an observed feeling. Naming and affect describe how a representative
object comes to stand for a chain and attracts investment; they are not a sentiment score, not an emotion
label, and not a measure of popular mood. Keep this term distinct from the `lg.affect` umbrella
(Emotion/Sentiment/DisplayedAffect): that umbrella describes typed affect evidence; naming and affect names
the *political-constitutive* role a name-plus-investment plays (OPR Chs. 4–6).

**Operational criteria.** Requires (a) an evidenced naming operation — a signifier/name explicitly attached to
a chain of demands or a collective subject; and (b) evidence of investment — the name being treated as the
representative of the unity (e.g., demanding in its name, rallying around it, defending its integrity), not
merely a word used frequently. The affective attachment must be tied to the name's representative function,
not to a general emotional tone of the text.

**Example.** A heterogeneous set of grievances named as "the people" and rallied around as though the name
itself held the movement together; demands are voiced in the name's name.

**Counterexample.** A hashtag that appears often without organizing any demand (affect without representation);
or an opinion poll reporting "mood" (sentiment without constitutive naming). A single emotive word or a
sentiment score is not naming and affect.

**Evidence.** Spans showing the name attached to a chain (naming), and spans showing collective action or
identification conducted under that name (investment). Both are required.

**Mapping.** none yet; candidate for a future named-relation edge from `laclaugpt:Name`/chain to a collective
subject, but no schema field carries it today.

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

## lg.representation — Representation

**Definition.** The two-way constitutive relation between a representative and those represented: the
representative does not simply transmit pre-existing demands, and the represented are not passive
objects of a mandate. Representation is performative — it helps constitute the represented as a
collective (the "people") through naming, affect and demand articulation — without thereby making the
representative's actions merely arbitrary. Grounded in **OPR**, Ch. 6 ("Populism, Representation and
Democracy"), where populism is described as a specific way of constructing the political link between
leader or movement and the popular subject.

**Scope.** A Stage 2 relational assertion about how a collective political subject is constituted and
held together, not a description of any single delegate or MP as a person. It is distinct from
descriptive attribution (who appears to speak for whom), from electoral delegation alone (a vote is not
yet a represented chain), and from the parliamentary "representation" of districts, which is an
institutional grid — the Laclauian term operates at the level of the popular chain.

**Operational criteria.** For a candidate representative relationship, ask whether there is evidence of
both directions: the representative names or speaks for a chain of demands, and the represented invest
in that representative object (affective investment, recognition, address). Record the chain links,
the naming/affect evidence and the direction of investment separately; identity between representative
and represented is asserted only where the material shows mutual constitution, never assumed from a
title or office.

**Example.** A movement names "the people" and its leader as the bearer of a chain of unmet demands, and
supporters address and recognise that leader as the one who will carry the chain — the two-way relation
is the representation. A parliamentary speech that borrows the same signifiers as a movement can be
evidence of an attempted representative relationship, not an automatic one.

**Counterexample.** A ministry's official correspondence "representing" a country, or any MP factually
representing a district, is not Laclauian representation without the constitutive popular link; and a
leader who merely repeats the crowd's slogans is not representing unless the crowd invests in that
leader as the bearer of its chain.

**Evidence.** Chain links plus naming and affective-investment evidence, with spans; absence of the
constitutive link is absence of evidence for representation, not evidence of its failure.

**Mapping.** none yet; parliamentary/arena layer 5 (UN/EU/national) reuses this term for context
assertions without duplicating a second "representation" class.

---

## lg.signifier — Signifier

**Definition.** The signifying unit whose identity is purely differential: it carries no positive content of
its own and means only through its position in a system of differences. HSS takes over the Saussurean
premise that "in language there are only differences" and radicalizes it — because the signifier has no
determined signified outside articulation, meaning is fixed only partially and contingently, through the
articulatory practice (**HSS**, Ch. 3). It is the same unit that, under specific operations, becomes an
empty or floating signifier (OPR, Chs. 4–5).

**Scope.** A unit of analysis, not a role and not a word class. It is not synonymous with "keyword" or
"token": a string functions as a signifier only within a system of differences, and its identity changes
with the discourse in which it is articulated.

**Operational criteria.** Record the signifier string, the language/script, and the system of differences
in which its identity is judged. Do not assign meaning from a dictionary or from the analyst's own usage; a
claim that something is a signifier is analytic only when the differential position can be evidenced.

**Example.** "Border" as a signifier in a national-popular discourse: its meaning is fixed by its
articulations to crime, the economy and sovereignty — not by the dictionary entry.

**Counterexample.** Coding a keyword list as "the signifiers" of a corpus without showing the system of
differences that gives the terms identity. A bag of frequent words is not a set of signifiers.

**Evidence.** Spans where the signifier appears, plus the articulations that fix its meaning; the absence
of the system of differences is a gap, not evidence.

**Mapping.** `laclaugpt:Signifier` (RDF); no Analysis field yet.

---

## lg.the_people — The people

**Definition.** "The 'people' is not a given, but a construction" — the collective political subject produced
through the equivalential articulation of a plurality of demands (OPR, Ch. 4). It is a *constructed* unity,
not a pre-existing social or demographic group.

**Source.** OPR, Ch. 4, "The 'People' and the Discursive Production of Emptiness".

**Scope.** The people is an **analytical construction of a political subject position**, not a census category,
an electorate, a nation, or a class. It names the side of the popular camp produced by an equivalential chain
and represented through empty signifiers, in opposition to a constructed power bloc.

**Operational criteria.** Record where the material constructs a collective subject ("we", "the people",
"us") through equivalential links among demands and an internal frontier against an adversary. The construction
is evidenced by the articulation, not by any single mention of the word "people". Where the material only
quantifies a population, the term is not in play.

**Example.** A movement chain that links housing, wages and democracy into one "people" against "the
establishment".

**Counterexample.** Coding "the Finnish people" in a census table or a market-segmentation report as the
Laclauian people — no equivalential articulation is present.

**Evidence.** The demands linked, the frontier constructed and the signifier that represents the chain, each
with spans; a corpus query for "people" alone is not evidence.

**Mapping.** none yet; the people is a constructed aggregate, so it is a candidate for a derived graph node
(equivalential chain memberships), not a per-record code.

---

## lg.collective_identity — Collective identity

**Definition.** An identity constituted through discursive articulation and identification, not through a
pre-existing attribute. OPR Ch. 4 develops "demands and popular identities": collective identities are the
forms into which a plurality of demands coalesces, and the "people" is their specifically populist case.

**Source.** OPR, Ch. 4, "The 'People' and the Discursive Production of Emptiness".

**Scope.** Wider than the people: a movement, a democratic camp or a public is a collective identity only where
the material shows construction — equivalential links among demands, shared identification or a representative
signifier. Attribute groups, institutions and audiences are not identities by themselves.

**Operational criteria.** Record where the material constructs a "we" through linked demands, shared
identification or a naming signifier, with the articulation evidenced. A group label without identification
work is not a collective identity.

**Example.** A petition campaign that constitutes "teachers, parents and students" as one "we" against school
cuts.

**Counterexample.** Coding "Generation Z" in a demographic report, or a company's "community" of customers, as
a Laclauian collective identity — no equivalential articulation is present.

**Evidence.** The demands or identifications linked and the signifier(s) that name the identity, each with
spans; a corpus query for "we" alone is not evidence.

**Mapping.** none yet; like the people, a candidate for a derived graph node over equivalential chain
memberships, not a per-record code.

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
| chain of equivalence | OPR Ch. 4 | — (reify decision pending review) | none |
| difference | HSS Ch. 3 | — | none |
| hegemony | HSS Ch. 1 | — | none |
| contingency | HSS Ch. 3 | — | none |
| demand | OPR Ch. 4 | — | **none — largest gap** |
| democratic / popular demand | OPR Ch. 4 | — | none |
| political frontier | OPR Ch. 4 | — | none |
| empty signifier | OPR Ch. 4 | `laclaugpt:EmptySignifierRole` | `empty_signifier_candidate` |
| floating signifier | OPR Ch. 5 | `laclaugpt:FloatingSignifierRole` | `role_candidate=floating` |
| social heterogeneity | OPR Ch. 5 | — | none |
| populism | OPR Ch. 5 | — | none |
| naming and affect | OPR Ch. 4–6 | — | none |
| subordination / oppression / domination | HSS Ch. 4 | — | none |
| affect (umbrella) | OPR Ch. 4 | — | none (proposed: displayed_affect / affective_investment) |
| representation | OPR Ch. 6 | — | none |
| signifier | HSS Ch. 3 | `laclaugpt:Signifier` | none |
| the people | OPR Ch. 4 | — | none |
| collective identity | OPR Ch. 4 | — | none |

**What the gaps say.** 9 of 30 registry terms have an RDF mapping; 3 have an Analysis field. 27 have no Analysis field. The demand remains unmapped. `scripts/verify_ontology_glossary.py` reports these counts on every run. Draft entries are not approved for production use.

## Editing note

This document is edited collaboratively by the collective intelligence: an assemblage of Tomi Toivio
(tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.