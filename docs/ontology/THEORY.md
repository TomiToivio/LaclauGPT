# Theory: the lineage the pipeline inherits (#287)

This is the theoretical foundation document required by #287. It is **not** the glossary: the glossary says
what a term means operationally and how it is coded; this file says where the term comes from, what it
inherits, what it refuses, and what the pipeline must therefore never do with it.

**Related:** [Glossary of Stage 2 terms](GLOSSARY.md) · [Core terms inventory (Phases 0–2)](CORE_TERMS_PHASES_0_2.md) · [Unified ontology layers](UNIFIED_LAYERS.md) · [Application profile](TWO_PHASE_APPLICATION_PROFILE.md)

It is also **not** the root `THEORY.md`, which is the canonical theory-and-methodology contract for the
analysis as a whole (sources, the formula of populism, normative rules for agents). This file is narrower and
historical: the lineage of the concepts #287 must define, traced from Marx to Laclau, with the locators a
reader can check.

**Status of this file.** Step 1 of a term-by-term programme. The sections below are drafted from two kinds of
source and the difference is marked everywhere:

- **Primary** — the two books named in #287, held privately and quoted verbatim:
  Laclau & Mouffe, *Hegemony and Socialist Strategy* (Verso, 2014 [1985]), cited as **HSS**; Laclau,
  *On Populist Reason* (Verso, 2005), cited as **OPR**. Locators are chapter and section, never page
  numbers: neither EPUB has printed folios.
- **Secondary** — the Wikipedia article on Ernesto Laclau, used for biography, chronology and the shape of
  the lineage only. It is never the evidence for a theoretical claim.

Where a claim needs a primary text I do not hold or have not read, it is marked **unverified** and is not
used downstream. Nothing in this file has been approved by Tomi yet; the issue's rule applies, that a term
enters prompts or code only after his review.

**Second pass, 2026-12-10.** OPR chapters 4–5 were read for this draft, so section 6 is quoted from the text
rather than paraphrased from memory, and the file now quotes both primary books. Section 6 gained the one
finding that changes the schema: empty and floating signifiers are structurally different but their referents
overlap, so the two roles cannot be made mutually exclusive.

---

## Why start with Marx

Laclau and Mouffe's own genealogy begins before themselves. Their first chapter is not a summary of their
position but an excavation of a concept that was *missing* — and the absence is located inside Marxism, at the
point where its claim to necessity failed.

> "We will start by tracing the genealogy of the concept of 'hegemony'. It should be stressed that this will
> not be the genealogy of a concept endowed from the beginning with full positivity. In fact, using somewhat
> freely an expression of Foucault, we could say that our aim is to establish the 'archaeology of a silence'.
> The concept of hegemony did not emerge to define a new type of relation in its specific identity, but to
> fill a hiatus that had opened in the chain of historical necessity."
> — **HSS**, Ch. 1, opening

Two consequences for the pipeline, and they are the reason this section exists at all:

1. **The vocabulary is a response to a failure, not a system.** Each term — articulation, antagonism,
   equivalence, empty signifier — closed a specific gap. A record that uses the term without the gap is
   quoting a solution to a problem it cannot show.
2. **"Hegemony" is not a synonym for influence.** It names the practice that fills a hiatus in necessity. If
   a claim says "actor X achieved hegemony" without showing what was contingent and what was articulated, it
   is using the word in its journalistic sense, which the theory was written against.

## 1. Marx

**What is inherited.** The critique of political economy as the analysis of a social order that produces its
own contradictions; the idea that social relations, not individual intentions, are the object; and the
question of how a dominated class could become a political force.

**What is refused.** The two propositions that HSS names in its 2001 preface as the ones post-Marxism rejects:
economic determinism, and the view that class struggle is the most important antagonism in society (the
preface is discussed in the secondary article; the argument is carried in **HSS** Chs. 1–2).

The refusal is not a dismissal of Marx but a claim about where necessity fails. HSS's account of the Second
International's crisis is the demonstration: orthodoxy had made the *laws* of capitalist development the
guarantee of a revolutionary situation, and the guarantee is what broke.

> "the fracture, and withdrawal to the explanatory horizon of the social, of the category of 'historical
> necessity' which had been the cornerstone of Second International Marxism."
> — **HSS**, Ch. 1, opening

**Engineering consequence.** The pipeline may record an actor's *class position* or *class discourse* as an
observable claim in the material. It may **not** treat class position as an explanatory key that assigns a
political meaning, and it may not rank contradictions by a supposed economic primacy. A coding schema that
infers "working-class interest" from occupation is doing exactly what the theory was written to stop.

## 2. Lenin, and the Russian Social Democracy before him

**What is inherited.** Hegemony as a *political* concept: the working class taking on tasks that were not its
own, because the bourgeoisie could not carry them out. That is the first "space of indeterminacy" — and it is
the hinge on which everything later turns.

> "In the writings of Plekhanov and Axelrod, the term 'hegemony' was introduced to describe the process whereby
> the impotence of the Russian bourgeoisie to carry through its 'normal' struggle for political liberty forced
> the working class to intervene decisively to achieve it. There was thus a split between the class nature of
> the task and the historical agent carrying it out."
> — **HSS**, Ch. 1

> "with Leninism, it is a keystone in the new form of political calculation required by the contingent
> 'concrete situations' in which the class struggle occurs in the age of imperialism."
> — **HSS**, Ch. 1, opening

**What is refused.** That this indeterminacy can be *contained*: Leninism keeps the class identity of the
hegemonic agent intact while the tasks it takes on become contingent. HSS's judgement is blunt: "Neither Lenin
nor Trotsky was capable of questioning the necessity for social agents to have a class character" (Ch. 1).

**Engineering consequence.** A demand record must not presume who carries it. "The working class demands X" is
an observation if the material says so; it is a theoretical assertion if the analyst infers it. This is why
the demand's *carrier* is a field to be evidenced, not a slot filled by the schema.

## 3. Gramsci

**What is inherited.** The watershed. Hegemony stops being a tactic and becomes the concept of how a social
formation holds together at all.

> "with Gramsci, the term acquires a new type of centrality that transcends its tactical or strategic uses:
> 'hegemony' becomes the key concept in understanding the very unity existing in a concrete social formation."
> — **HSS**, Ch. 1, opening

> "More than any other theoretician of his time, Gramsci broadened the terrain of political recomposition and
> hegemony, while offering a theorization of the hegemonic link which clearly went beyond the Leninist category
> of 'class alliance'."
> — **HSS**, Ch. 1, "The Gramscian Watershed"

**What is refused.** Two readings of Gramsci that HSS rejects: that he is merely the theorist of Italian
backwardness, and that he is merely the theorist of Western revolution — "Gramsci's theoretical innovation is
located at a more general level, so that both of these readings are possible – and partially valid" (Ch. 1).
What is kept is the *general* theory of the hegemonic link.

**Engineering consequence.** The unit of analysis becomes the **link**, not the actor and not the text: what is
articulated to what, and what changes in the articulating. This is why the analysis stores relations with
their evidence instead of tagging actors with positions.

## 4. Althusser

**What is inherited.** Overdetermination — the idea that no social reality is simple, that every instance is
constituted by its relations — and the critique of a Hegelian expressive totality in which every part merely
manifests one principle.

> "Althusser began his theoretical trajectory by trying drastically to differentiate his conception of society
> as a 'complex structured whole', from the Hegelian notion of totality."
> — **HSS**, Ch. 2

**What is refused.** The qualification that neutered the concept: "determination in the last instance by the
economy", which HSS calls "strictly speaking, incompatible" with overdetermination.

> "If the concept of overdetermination was unable to produce the totality of its deconstructive effects within
> Marxist discourse, this was because, from the very beginning, an attempt was made to render it compatible
> with another central moment in Althusserian discourse that is, strictly speaking, incompatible with the
> first: namely, determination in the last instance by the economy."
> — **HSS**, Ch. 2

**Engineering consequence.** "Overdetermined" is not a licence to explain anything by anything. Where a record
carries several articulations of one signifier, each keeps its own evidence; the analysis does not add a
master explanation. And no field may encode "economic last instance" as a latent cause.

## 5. Laclau & Mouffe, 1985: the break becomes a vocabulary

**What is inherited.** Everything above, converted into an apparatus: articulation, discourse, elements and
moments, the field of discursivity, nodal points, subject positions, antagonism, equivalence and difference,
hegemony.

> "A discursive formation is not unified either in the logical coherence of its elements, or in the a priori of
> a transcendental subject, or in a meaning-giving subject à la Husserl, or in the unity of an experience. The
> type of coherence we attribute to a discursive formation is – with the differences we will indicate later –
> close to that which characterizes the concept of 'discursive formation' formulated by Foucault: regularity in
> dispersion."
> — **HSS**, Ch. 3

> "The transition from the 'elements' to the 'moments' is never entirely fulfilled. A no-man's-land thus
> emerges, making the articulatory practice possible."
> — **HSS**, Ch. 3

And the sentence that grounds the whole differential apparatus — the one the multimodality pipeline already
cites through Saussure:

> "Saussure asserted that there are no positive terms in language, only differences — something is what it is
> only through its differential relations to something else."
> — **Secondary**, Wikipedia quoting Laclau. Kept because the sentence states the bridge the ontology relies
> on; it is not evidence for the theory, and the primary source is checked through Saussure's own text (#228).

**What this forbids in the pipeline.** A coded term is a **position in a contrast set**, not a label with a
meaning. "Formation = AI safety" is a name; the value is what that formation is *opposed to* in the same
window. This is why the ontology requires the contrast set with the coded signifier and why a label without
one is recorded as a name, not a value.

## 6. Laclau, 2005: demands, and the two kinds of signifier

**What is inherited.** The apparatus of 1985 applied to the question of how a *people* is constructed. OPR
gives the minimal unit, the two kinds of demand, the distinction between the two kinds of signifier, and the
three variables whose combination is populism.

**The minimal unit, and why the ambiguity is kept.**

> "the notion of 'demand' is ambiguous in English: it can mean a request, but it can also mean a claim"
> — **OPR**, Ch. 4, "Demands and Popular Identities"

> "it is in the transition from request to claim that we are going to find one of the first defining features
> of populism"
> — **OPR**, Ch. 4, "Demands and Popular Identities"

> "We will call a demand which, satisfied or not, remains isolated a democratic demand."
> — **OPR**, Ch. 4, "Demands and Popular Identities"

> "A plurality of demands which, through their equivalential articulation, constitute a broader social
> subjectivity we will call popular demands"
> — **OPR**, Ch. 4, "Demands and Popular Identities"

That "satisfied or not" is the part most easily lost: a *democratic* demand is not an unsatisfied demand. The
technical sense is **isolation**, not frustration. A coding scheme that classifies a demand as democratic
because it went unmet has inverted the concept.

**Empty and floating are structurally different — and their referents overlap.**

> "the categories of 'empty' and 'floating' signifiers are structurally different. The first concerns the
> construction of a popular identity once the presence of a stable frontier is taken for granted; the second
> tries conceptually to apprehend the logic of the displacements of that frontier."
> — **OPR**, Ch. 5

> "In practice, however, the distance between the two is not that great. Both are hegemonic operations and,
> most importantly, the referents largely overlap."
> — **OPR**, Ch. 5

This is the single most consequential sentence in the book for the schema. **The two roles are not mutually
exclusive.** A coding model that forces each signifier into one of {empty, floating} contradicts the text; the
record has to allow both, with the evidence for each.

**The three variables.**

> "The emergence of the 'people' depends on the three variables I have isolated: equivalential relations
> hegemonically represented through empty signifiers; displacements of the internal frontiers through the
> production of floating signifiers; and a constitutive heterogeneity which makes dialectical retrievals
> impossible"
> — **OPR**, Ch. 5, conclusion

> "Heterogeneity inhabits the very heart of a homogeneous space."
> — **OPR**, Ch. 5

Three variables, three *separate* evidential requirements: an equivalential chain (for emptiness), a displaced
frontier (for floating), and an outside that cannot be represented inside the chain (for heterogeneity). None
of them substitutes for another, which is why the ontology treats them as three distinct assertions rather than
one "populism score".

**Populism as the political act, not an ideology.**

> "Since the construction of the 'people' is the political act par excellence – as opposed to pure
> administration within a stable institutional framework – the sine qua non requirements of the political are
> the constitution of antagonistic frontiers within the social and the appeal to new subjects of social change"
> — **OPR**, Ch. 5, conclusion

**Engineering consequence.** Three rules follow, and they are stricter than the ones this section carried while
the text was unverified:

1. A demand record needs its **state** (request / claim), its **satisfaction** and its **articulation**
   recorded separately; the democratic/popular distinction follows from isolation or from the chain, never from
   whether the demand succeeded.
2. A signifier may carry **empty and floating evidence at once**. The schema must not make them exclusive, and
   the analysis must not resolve the overlap by picking one.
3. "Populism" may not be coded as an ideology or as a tone. If it is coded at all, it is the presence of the
   three variables, each evidenced.

---

## 7. The distinction the issue asks for: theory versus engineering representation

Three different kinds of object live in this project, and the failure mode is that they get written as one:

| Object | Example | What it can be wrong about |
|---|---|---|
| **Theoretical concept** | articulation, antagonism, empty signifier | Its source, its scope, its distinction from a neighbouring concept |
| **Analytical assertion** | "in this video, 'innovation' organises a chain linking growth and national pride" | Its evidence, its contrast set, its review status |
| **Engineering representation** | a `signifier` record, a `Claim` row, an RDF triple | Its schema, its cardinality, its mapping to the concept |

A schema cannot establish a concept, and a concept cannot validate a record. The glossary holds the first,
the corpus holds the second, the schema holds the third; this document is only about the first.

## 8. What this draft does not do

- It does not define terms operationally — that is `GLOSSARY.md`, term by term, with Tomi.
- It does not quote OPR, because those sections have not been checked in this pass.
- It does not decide whether the *class* vocabulary should appear in the codebook at all; that is a coding
  decision for review, not something to be inferred from Marx.

## References

- Laclau, E. & Mouffe, C. (2014 [1985]). *Hegemony and Socialist Strategy: Towards a Radical Democratic
  Politics*. London: Verso. **HSS.**
- Laclau, E. (2005). *On Populist Reason*. London: Verso. **OPR.**
- Saussure, F. de (1916; Eng. trans. Baskin, ed. Meisel & Saussy, Columbia UP 2011). *Course in General
  Linguistics*. Registered through #228; see `literature/saussure-1916-course-in-general-linguistics.md`.
- Wikipedia, "Ernesto Laclau" — **secondary**, biography, chronology and the shape of the lineage only.

## Editing note

This document is edited collaboratively by the collective intelligence: an assemblage of Tomi Toivio
(tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.