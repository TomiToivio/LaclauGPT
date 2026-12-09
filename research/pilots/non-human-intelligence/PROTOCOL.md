# AI26 non-human intelligence pilot (#276)

Status: proposal for human review; no runtime configuration, collection or canonical schema changes. Related: #231, #247, #276; [agenda](../../../docs/RESEARCH_AGENDA.md), [bibliography](../../../sources/BIBLIOGRAPHY.md), [arena contract](../../../docs/AI26_ARENA_CONTRACT.md).

## Question and sampling

How do actors articulate non-human intelligence and assign intelligence, consciousness and agency to machines, organisms and human–technical assemblages? Who gains authority, responsibility or rights, and whose labour is obscured? Compare Finnish parliamentary articulation with global elite and grassroots claims only within the approved AI26 corpus. Record direct evidence of reception; thematic similarity alone does not establish influence.

Select up to 24 approved records (target eight per arena, prioritizing Finland in parliamentary records); record snapshot date, query version, eligible counts, language, selection method and shortfalls. Within each stratum sort by stable source ID and select across positive, negative, uncertain and metaphorical contexts when available; this is purposive and not a prevalence sample. Keep real records, excerpts and researcher annotations in private runtime storage. No automatic expansion or restart.

## Candidate retrieval vocabulary

| English | Finnish |
|---|---|
| non-human intelligence, nonhuman intelligence, NHI | ei-inhimillinen älykkyys, ei-inhimillinen intelligenssi |
| conscious AI, AI consciousness, machine consciousness | tietoinen tekoäly, tekoälyn tietoisuus, konetietoisuus |
| machine agency, AI agency, autonomous agent | koneen toimijuus, tekoälyn toimijuus, autonominen agentti |
| machine intelligence, AGI, superintelligence | koneäly, yleistekoäly, superäly |
| sentience, cognition, understanding, creativity | kokemuksellisuus, tuntoisuus, kognitio, ymmärrys, luovuus |
| cognitive assemblage, collective intelligence | kognitiivinen assemblage, kollektiivinen älykkyys |
| human exceptionalism, AI as miracle, magic trick, stochastic parrot | ihmisen erityisasema, tekoäly ihmeenä, taikatemppu, stokastinen papukaija |

Match case-insensitively with word boundaries and Finnish inflection-aware review. Broad terms and acronym matches require contextual evidence of relevant nonhuman capacities or their political representation. Include negations and quotations; distinguish quoted speaker from publisher. Exclude irrelevant acronyms, routine tool instructions, unrelated animal cognition unless explicitly connected to AI26, and incidental mentions. Keep speculative anomalous or extraterrestrial NHI separate from artificial and biological referents; do not broaden active collection. Human reviewer approves relevance, including uncertain cases.

## Analytical procedure

Stage 1 records observable multimodal evidence (words, images, interface cues, metaphors, audio and timecodes) using existing outputs only. Stage 2 applies existing discourse-theoretical coding to candidate signifiers, demands, articulations and frontiers. Empty signification requires evidence of a particular signifier representing a wider heterogeneous chain or absent fullness; floating signification requires rival attempts at fixation. Neither is assigned by keyword. A literal technical term may be neither. Do not equate sentiment with antagonism.

Optional Stage 3 proposal: connect an attribution to independently documented models, interfaces, workers, institutions, data, compute and governance via Discursive–Material Knot relations. Record a source and uncertainty for every material link; no inference from a claim to a material fact. Distinguish intelligence, cognition, intrinsic motivation, delegated action, phenomenal consciousness, moral status and legal responsibility. Compare rival accounts rather than resolving ontology through corpus coding.

## Prototype record (sidecar only; not a canonical schema)

One record per attributed capacity per speaker and referent. Fields: source_id, source_url (private), date, arena, language, speaker, referent, referent_type (artificial/biological/assemblage/speculative/unknown), capacity, polarity (affirmed/denied/uncertain), modality (assertion/question/hypothesis/metaphor/quotation), claimed_evidence, evidence_span (character offsets or media timecode), interpretation, candidate_signifier_role (ordinary/floating_candidate/empty_candidate/undetermined), independent_evidence_ref (nullable), review_status (pending/accepted/rejected/revised), reviewer_decision (nullable). Unknown values remain unknown; never copy private records into Git.

## Synthetic dry-run cases (invented; not corpus evidence)

| Text | Capacity and polarity | Modality / review concern |
|---|---|---|
| AI can reason through unfamiliar problems. | intelligence / affirmed | assertion; no independent performance evidence supplied |
| Tekoäly ei ole tietoinen. | consciousness / denied | assertion; denial is a claim, not a finding |
| Could the assistant have its own goals? | intrinsic agency / uncertain | question; distinguish goals from delegated action |
| This AI is a magic wand for productivity. | capability / uncertain | metaphor; no consciousness attribution |
| AGI will deliver equality, abundance and liberation. | capability / affirmed | prediction; empty candidate only if wider representative function supported |
| NHI was discussed in a hearing about unidentified objects. | unknown / uncertain | speculative referent, out of scope unless connected to approved AI26 topic |

Example synthetic sidecar:
```json
{"source_id":"synthetic-02","source_url":null,"date":null,"arena":"unknown","language":"fi","speaker":"synthetic speaker","referent":"tekoäly","referent_type":"artificial","capacity":"consciousness","polarity":"denied","modality":"assertion","claimed_evidence":null,"evidence_span":{"start":0,"end":23,"unit":"unicode_codepoint"},"interpretation":"Explicit denial; not evidence of absence.","candidate_signifier_role":"undetermined","independent_evidence_ref":null,"review_status":"pending","reviewer_decision":null}
```
Offsets are zero-based, end-exclusive; verify against preserved exact text before use.

## Review and acceptance

Two independent coding passes where feasible (human approval remains mandatory). Record disagreements on relevance, referent, capacity, polarity, modality and candidate role; report raw agreement with denominator, disagreement examples privately, and revised code definitions. No claim of intercoder reliability from synthetic examples or one coder. Freeze the reviewed proposal version before using it on approved records. The actual corpus pilot and human decisions remain outstanding until authorized data are accessible.

LaclauGPT

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively maintained by Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are attributed to LaclauGPT.
