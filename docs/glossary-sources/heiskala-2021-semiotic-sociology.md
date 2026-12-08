---
document: docs/glossary-sources/heiskala-2021-semiotic-sociology.md
status: source_material
issue: 228
owner: Tomi Toivio
rule: this is not an ontology entry and adds no term to docs/GLOSSARY.md
---

# Source glossary: Heiskala, *Semiotic Sociology* (2021)

Raw vocabulary from a source the owner supplied for the Phase 1 multimodality ontology (#228).

**Read this first.** `docs/GLOSSARY.md` is empty by design: *"Tomi writes the first one."* Nothing here is an
ontology entry, no id is assigned, and nothing may be copied into the glossary without the owner's decision in
the term-by-term workflow (`docs/ONTOLOGY_WORKFLOW.md`, steps 1–2). This file exists so that the terms are
available for that conversation with their definitions and locators attached.

**A constraint worth naming.** `ONTOLOGY_WORKFLOW.md` states that Phase 1 vocabulary is the social-semiotic
canon and that "discourse-theoretical, assemblage-theoretical or systems-theoretical vocabulary does not
belong in Phase 1 unless Tomi puts it there". Heiskala is a sociological and partly systems-theoretical source,
and several of its terms sit *between* the phases. Supplying it is the owner's "unless". Whether each term is
Phase 1 material, later material, or only a background distinction is the decision this document asks for
rather than makes.

## The source

Risto Heiskala, *Semiotic Sociology*. Palgrave Studies in Relational Sociology, Palgrave Macmillan, 2021.
DOI 10.1007/978-3-030-79367-8. A Finnish social theorist (Tampere University) building a mediation between
structuralist semiology, pragmatist semiotics and phenomenological sociology, then applying it to economy,
power, modernity, gender and institutions.

**Locator constraint.** The supplied EPUB is unpaginated — no page-break markers, no printed numbers. All
locators below are **chapter-level**, which is the only honest locator this copy supports.

## Vocabulary

| Term | Definition, as the source gives it | Ch. | Candidate use in Phase 1 | Risk if adopted |
|---|---|---|---|---|
| **Semiotic institutionalism** | "meaning is a habit of interpretation"; society as "a set of habits articulated on various levels of conscious recognition … various durations in time … different extent of diffusion" | 3 | a name for the level-structure of a codebook: not every coded category is explicit knowledge | it is a *social-theoretical* programme, not a coding scheme; adopting the label would import the programme |
| **Habit of interpretation** | meaning as habit, "usually socially constructed, even if it is at the same time part of a continuum of habits extending from conscious reflections to habits that characterize the human being as a mere behavioural organism" | 3 | the theoretical warrant for coding *settled* readings differently from *contested* ones | the concept is about actors' habits, not about a corpus's regularities — an easy but wrong transfer |
| **Semiosis** | "the structuring of the social meaning takes place in the form of semiosis by which some signifiers and signifieds are articulated together due to continuous repetition" | 3 | why a repeated pairing in a corpus is evidence of structure at all | repetition as evidence is exactly what a hashtag frequency count would over-claim |
| **Signifier / signified** | "the signifier (the material part of the sign) and the signified (the meaning effect of the sign)" (Saussure) | 2–3 | the two-part decomposition available for a visual or verbal sign | collides with Kress's motivated sign (§Collisions) |
| **Articulation** (Heiskala) | "the sign as the result of an interrelated articulation of two parallel orders … signifiers … and signifieds"; "the moment of articulation is exactly the point at which the play of differences transforms, through the process of limitation, into the … structure as a social fact" | 2 | — | **collides directly with Laclau's articulation** (§Collisions). This is the most dangerous term in the file |
| **Reflective level** | explicit meaning: expert knowledge or everyday knowledge "in the sense of Berger and Luckmann" | 3 | a level field on a coded term: is the meaning explicit in the material? | levels are properties of the *social process*, not of a single text |
| **Prereflective level** | habits of interpretation that are not conscious — "rejected as Freud's unconscious meanings or meanings forced to the margins of the field of social discourse"; Foucault's *murmur*, Polanyi's tacit knowledge | 3 | the level that licences "not explicit but operative" readings — if evidence requirements can be written for it at all | high inference risk; a coder cannot observe the unconscious |
| **Constitutive level** | "meanings are not just explicit but in addition are backed by sanctions. On this level, relations of meaning are therefore norms, which not only describe the surrounding reality but are in addition semiotically institutionalized" | 3 | **the most useful single idea here**: a distinct level for *sanctioned* meaning — a norm, not a description | it is a sociological claim about institutions; the corpus can show sanctions being invoked, not that they exist |
| **Norm** | meaning-relations at the constitutive level, backed by sanctions | 3 | distinguishes a coded claim from a coded obligation | overlaps with discourse-theoretical vocabulary that Phase 1 excludes |
| **Intersemiotic condition** | when chains of signs travel between contexts "we are in an intersemiotic condition and forced to realize it": interpretation cannot rely on the contextual self-evidences that informed the sign's emergence | 5 | **directly applicable**: Finnish reception of globally circulating AI discourse is this condition | it describes *interpreters*, and a corpus records texts, not their reception |
| **Cultural chiasma** | "when chains of signs are transmitted from one context to another, their interpretation in the receiving context will differ from that in the transmitting context" | 5 | the mechanism for a cross-context comparison design | the difference is asserted by the theory; measuring it needs both contexts in the data |
| **Cultural mutation** | the change a sign undergoes in transmission | 5 | a name for what a recontextualised post does | as above |
| **Dynamic affirmation** | responses to the intersemiotic condition: variation (rich experience), pathology (disorientation), or "a jocular play on meaning and a speeding up of the play of differences in signification" | 5 | a typology of possible responses to dislocated meaning | a typology of *responses* is a discourse-level object, not a multimodal one |
| **Code / closed code** | "There are (relatively) closed codes in semiosis, such as the system of phonemes, traffic signs or military ranks, but this is a special case rather than the rule" | 2 | warns against treating any visual convention as a closed code | none; this is a caution, not a category |
| **Neostructuralist semiology** | a reading of Saussure that "pays attention to the flowing nature of meanings but does not have the conceptual tools to give an exact description of the flow" and is therefore supplemented by Peirce | 2 | methodological positioning, not a codebook term | not a term to code with |

## Collisions with the Phase 1 canon

These are the ambiguities #228 step 2 asks to be *named rather than resolved*.

**1. `articulation` means two incompatible things.** For Heiskala it is the binding of signifier and signified
within a sign, the moment differences become structure. For Laclau and Mouffe it is a practice that modifies
the identity of the elements it links, in a field that never closes. The second is the project's core method;
the first is a semiological mechanism. If a single ontology id `articulation` carries both, every downstream
prompt and codebook entry becomes ambiguous. **Recommendation:** keep `articulation` for the discourse-theoretical
sense only, and give Heiskala's mechanism a distinct id if it is needed at all (e.g. `sign_binding`) — or leave
it out of Phase 1 entirely. This is the owner's call, not mine.

**2. `sign`: arbitrary versus motivated.** Heiskala works with the Saussurean sign (arbitrary signifier/signified
relation) supplemented by Peirce. Kress's social semiotics insists signs are *motivated* and *made*, not used —
"signs are made – not used – by a sign-maker who brings meaning into an apt conjunction with a form". A Phase 1
ontology cannot hold both under one id without saying which is meant.

**3. Levels versus modes.** Heiskala's reflective / prereflective / constitutive levels are levels of *conscious
recognition* in a social process. Kress's modes are *means of meaning-making*. They are orthogonal, and a
codebook that uses one word — "level", "mode", "register" — for both will conflate two different axes.

**4. `discourse`.** Heiskala uses "discourse" in the Foucault-inflected sociological sense ("the margins of the
field of social discourse"). Phase 1 excludes discourse-theoretical vocabulary, so the term should not appear in
a Phase 1 codebook even though the source uses it freely.

## What this file asks the owner

1. Is any Heiskala term Phase 1 (multimodality) material, or is the source background for later phases?
2. If the **three levels** are wanted, is that a codebook field (`articulation_level`) or a methodological note?
3. Does `articulation` stay reserved for the Laclauan sense? I recommend yes, and would not create a second id
   without an explicit decision.
4. Should the **intersemiotic condition** be recorded as a design rationale for the Finnish-reception study
   rather than as an ontology term? It describes interpreters, and the corpus holds texts.

Nothing in this file has been applied to `docs/GLOSSARY.md`, the codebooks, prompts, schemas or graph schema.
