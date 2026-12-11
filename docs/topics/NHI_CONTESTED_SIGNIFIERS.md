# Non-Human Intelligence, conscious AI and machine agency as contested signifiers

**Status:** research-topic registration ([#276](https://github.com/TomiToivio/LaclauGPT/issues/276)). No
collection, prompt or manuscript is changed by this document. Implementation is optional and later, as the
issue states.

**Extends:** theme 6 of [`RESEARCH_AGENDA.md`](../RESEARCH_AGENDA.md) (NHI) and theme 7 (panpsychic
consciousness). **Method regime:** [`RESEARCH_PRACTICE_AND_ATTRIBUTION.md`](../RESEARCH_PRACTICE_AND_ATTRIBUTION.md)
([#247](https://github.com/TomiToivio/LaclauGPT/issues/247)). **Agenda:** [#231](https://github.com/TomiToivio/LaclauGPT/issues/231).

**Source registry:** metadata in [`sources/BIBLIOGRAPHY.md`](../../sources/BIBLIOGRAPHY.md) (public), working
notes in `LaclauGPT-Private/literature/` (private). No literature summary is published here.

## What the object is — and what it is not

The object is **how actors articulate intelligence, consciousness, cognition, creativity, understanding and
agency**, and how those articulations draw the boundary between human and non-human actors. It is not an
attempt to settle machine consciousness by reading discourse. If a coding scheme could decide whether a model
is conscious, this project would not need the corpus.

Three things are kept apart, because the agenda's whole discipline is keeping them apart:

| | what it is | what can be said about it |
|---|---|---|
| a **philosophical possibility** | panpsychism, functionalism, machine sentience as coherent positions | argued, not measured |
| a **claim by an actor** | "this model understands", "AI is just a stochastic parrot" | coded with attribution, never reported as a finding |
| an **empirical capability** | benchmark scores, documented model behaviour | measurable, and usually silent on experience |

A capability claim is not a claim about experience, and a claim about experience is not evidence of one.

## Candidate signifiers

**Candidate**, not classification. In Laclauian terms a *floating* signifier is contested by rival
articulations; an *empty* signifier represents a wider chain or an absent fullness. **Both require contextual
evidence.** Ordinary technical use is frequently neither, and a term used once, unopposed, is not evidence of
anything.

| English | Finnish variants (preserved as written) | likely role — to be evidenced, not assumed |
|---|---|---|
| non-human intelligence / NHI | ei-inhimillinen älykkyys, ei-inhimillinen intelligenssi | floating; often carries a demand for moral or political standing |
| conscious AI, AI consciousness | tietoinen tekoäly, tekoälyn tietoisuus | floating; condenses fear and hope in one term |
| machine agency | koneen toimijuus, tekoälyn toimijuus | floating; agency is asserted where causation is observed |
| intelligence | älykkyys | nodal candidate: rival definitions attach here |
| machine intelligence | koneäly | contested technical/political hybrid |
| AGI, superintelligence | yleistekoäly, superäly | empty-signifier candidates: the content recedes as the promise widens |
| sentience | kokemuksellisuus, tuntoisuus | floating; the least operationalised term in the field |
| understanding, creativity | ymmärrys, luovuus | boundary terms: their function is often to *exclude* |
| cognitive assemblage | kognitiivinen assemblage | analytic vocabulary, not an actor's term — keep separate from coded claims |
| collective intelligence | kollektiivinen älykkyys | often a demand for a different politics of technology |
| human exceptionalism | ihmisen erityisasema | the position most articulations defend or attack |
| AI as tool / partner / agent / person / oracle / miracle / magic trick / stochastic parrot | — | the predicate matters more than the noun |

**Translation rule.** Finnish and English forms are recorded as separate mentions with their own language
tags. A translation variant is not a spelling variant: *tekoälyn tietoisuus* and "AI consciousness" may be
articulated into different chains, and merging them would hide that.

## Relevance rules (draft, human review required)

A record is **relevant** when it makes a claim *about the capacities or standing of a non-human system*, not
merely when it contains one of the words.

- **In:** a predicate attributed to a system ("the model understands context", "AI cannot be creative"),
  a boundary drawn ("only humans have understanding"), a demand attached to a system (rights, personhood,
  oversight, safety), a demonstration staged as evidence of capacity.
- **Out:** purely operational text ("we used GPT-4 to translate the corpus"), vendor boilerplate with no
  capacity claim, benchmark numbers with no interpretive sentence, and any use where the term is a product
  name ("our AI-powered platform").
- **Ambiguous:** record and abstain. An abstention is a finding about the corpus, not a failure of the coder.

## Research questions, mapped to phases

| # | question | phase | what could count as an answer |
|---|---|---|---|
| 1 | How do actors define intelligence, consciousness and agency, and where do they draw the human/non-human boundary? | 2 | a repertoire of boundary arguments with dated exemplars |
| 2 | When do AGI, conscious AI or NHI condense demands (progress, emancipation, control, safety, rights, exceptionalism)? Which chains, antagonisms and nodal points appear? | 2 | evidenced equivalential chains with at least two contested terms |
| 3 | How do demonstrations, benchmarks, interface design, journalism and grassroots narratives produce or contest belief in machine intelligence? | 1 + 3 | observable features (interface, demonstration format) linked to claims |
| 4 | How are responsibility, labour, ownership and moral status articulated when agency is attributed to machines? Who disappears when AI is called autonomous? | 2 + 3 | attribution records naming the hidden human work |
| 5 | How do Finnish parliamentary and media actors rearticulate global elite and grassroots claims? | 2 | within-study arena contrast; **no national representativeness** |
| 6 | How do biological, artificial and speculative extraterrestrial NHI differ as referents? | speculative register | kept **separate and optional**; existence is never inferred from discourse |

Question 6 is the one most likely to be abused. Anomalous-intelligence material stays in the speculative
register, is labelled as such in every record, and is never pooled with questions 1–5.

## Phases

- **Phase 1 — conventional multimodal social semiotics.** Observable features only: metaphors, anthropomorphic
  cues, demonstration formats, images, speech, with source spans and timecodes. No interpretation of interiority.
- **Phase 2 — canonical Laclau/Mouffe.** Candidate signifiers, articulations, equivalence/difference,
  antagonism, claims of representation. Classification is never assumed; every role assignment carries its
  evidence span and a review state.
- **Phase 3 — optional Discursive–Material Knot / cognitive assemblage strategy.** Links claims to documented
  models, interfaces, workers, institutions, infrastructure and governance. Optional, disabled by default, and
  it must not be required for Phases 1–2 to be valid.

## Evidence-linked attribution record

Prototype schema: [`schemas/nhi_attribution.v1.schema.json`](../../schemas/nhi_attribution.v1.schema.json).
One record per attributed capacity claim, carrying speaker, referent, attributed capacity, polarity, modality,
the claimed evidence, the source span, date, arena, interpretation and human review status.

Two separations the schema enforces:

- **claimed capacity ≠ verified capability.** `capacity_status` distinguishes what an actor claims from what a
  document establishes, and permits `unknown`.
- **observation ≠ interpretation ≠ model output.** Separate fields, separate review states, as in the Stage 2
  contract.

## Bibliography — verification status

Checked against Crossref/OpenAlex on **2026-12-09**. A DOI here is verified; an edition is **not** — page-level
citations must be checked against the copy before publication.

| work | status |
|---|---|
| Pohjonen, M. (2026). 'Very small and a bit flat?' Generative AI as miracle and magic trick. *Anthropological Theory*, 26(3), 297–318. | **verified**: DOI `10.1177/14634996261471041`, volume/issue/pages confirmed |
| Pesonen, R. & Reijula, S. (2026). Consciousness, creativity, and understanding are not obstacles to machine intelligence. *Synthese*, 208, article 2. | **verified as volume + article number**, not "issue 2": DOI `10.1007/s11229-026-05655-1` |
| Hayles, N. K. (1999). *How We Became Posthuman*. University of Chicago Press. | title/author/publisher confirmed; no DOI; edition to check |
| Hayles, N. K. (2017). *Unthought: The Power of the Cognitive Nonconscious*. University of Chicago Press. | **verified** DOI `10.7208/chicago/9780226447919.001.0001` |
| Hayles, N. K. *Bacteria to AI: Human Futures with Our Nonhuman Symbionts*. University of Chicago Press. | **DOI in the issue does not resolve in Crossref** — do not cite it until checked against the printed copy |
| Bennett, J. (2010). *Vibrant Matter: A Political Ecology of Things*. Duke University Press. | title/author/publisher confirmed; edition to check |
| Shaviro, S. (2014). *The Universe of Things: On Speculative Realism*. University of Minnesota Press. | title/author/year confirmed via reviews; edition to check |
| Shaviro, S. *Discognition*. Repeater Books. | title/author confirmed; year and edition to check (no DOI) |
| Laclau, E. (1996). *Emancipation(s)*. Verso. | the primary locus of the empty-signifier argument |
| Laclau, E. (2005). *On Populist Reason*. Verso. | already in the core library; ch. 4 read |
| Laclau, E. & Mouffe, C. (1985). *Hegemony and Socialist Strategy*. Verso. | already in the core library; ch. 3 read |

**Do not flatten these authors into one ontology.** Hayles's distinction between cognition and material
agency, Bennett's thing-power, and Shaviro's speculative account of experience are productive disagreements,
not a single framework. Functional intelligence (Pesonen & Reijula) and the ethnographic critique of AI
marketing (Pohjonen) can coexist as distinct research questions.

## Measurement status — not done

The issue asks for "a small sample from the approved AI26 corpus" with a bilingual keyword set. **This is not
done, and no counts are reported here.** The AI26 database was not reachable from the session in which this
registration was written (no credential present), so any frequency claim would be invented. Registering the
candidate signifiers is the part that does not require the corpus; measuring them does, and it is a separate,
approved step.

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective intelligence
assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**. The working formula is
**AI = Human + LLM + Language + Internet**. Tomi Toivio remains responsible for scientific decisions and
final text; agent contributions are proposals subject to human review.

LaclauGPT
