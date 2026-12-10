# Neuro-symbolic, cybernetic and quantum frames: three optional strategies (#284)

**Status: backlog proposal. Nothing here is approved, implemented or required.** No core prompt, schema, codebook,
routing rule or deployment changes because of this document. Each strategy would need its own scoped issue, its own
dependency group, and an owner decision before a line of runtime code exists. Owner agenda: LaclauGPT#284, sections
A.3, B.1 and B.2.

This document exists because the same three questions keep arriving: *can we be more formal than an LLM?* (yes, in
a specific and limited way), *can cybernetics describe our own pipeline?* (yes, and it is the cheapest of the three),
and *what would a quantum social science even be?* (mostly not what its popular literature says).

---

## 1. Neuro-symbolic: GOFAI + knowledge graph + LLM (agenda B.1)

### 1.1 The Wittgenstein constraint, stated properly

Laclau's Wittgenstein is not decoration; it is a constraint on what a formal layer may claim.

- **Meaning is use** (*PI* §43). A signifier's identity is its use in a practice, not a definition we fix in
  advance. A codebook is therefore a *hypothesis about a practice*, dated and revisable.
- **Family resemblance** (*PI* §§66–77). Categories have overlapping, criss-crossing similarities. Necessary-and-
  sufficient definitions are our decision, and should be recorded as one — not presented as discovery.
- **Rule-following** (*PI* §201). "No course of action could be determined by a rule, because every course of
  action can be made out to accord with the rule." A rule plus a text underdetermines the application; the gap is
  closed by a shared practice, i.e. by trained readers agreeing — which is what a gold set measures (#833).
- **No private rule, no meta-language.** There is no neutral position outside the discourse from which its
  meanings could be read off. This is also Laclau's point about the impossibility of a fully closed system of
  differences.

**What follows, concretely.** A symbolic layer cannot be the *authority* on meaning. It can be an **audit layer**:
it checks that what the model claims is internally consistent, traceable to a span of text, and reproducible. The
authority stays with evidence plus human adjudication.

**What does not follow.** That Wittgenstein's philosophy refutes GOFAI. It attacks the picture of meaning as an
object behind the word, not the existence of formal notations. A Datalog program is a notation with a use; whether
that use is *ours* is an empirical and normative question. Anyone who writes "Wittgenstein shows that formal
semantics is impossible" has gone further than the text.

### 1.2 What the strategy would actually be

Three layers, each with a job it is good at:

| layer | job | failure it prevents |
|---|---|---|
| **LLM** | proposes: candidate mentions, signifier matches, targeted sentiment, with quoted evidence | nothing — it is the generator |
| **knowledge graph** | *stores* the claims as nodes and edges with provenance, and answers reachability questions | losing the trail between a claim and the text it came from (already built: #259, #825) |
| **symbolic rules** (Datalog/Prolog-style) | *validates*: does the evidence exist at the claimed offset; do two claims contradict; is a signifier chain acyclic; does every entity resolve to at most one canonical id | a model that is fluent, confident and wrong |

The rules are not a theory of discourse. They are invariants a record must satisfy before a human reads it.

### 1.3 Operationalisation

- **RQ.** Does a symbolic validation layer reduce unsupported claims without reducing recall of supported ones?
- **Input contract.** Stage 0 output (immutable) + codebook revision + entity registry revision.
- **Output contract.** A separate `validation` block per record: pass/fail per invariant, the rule that fired, and
  the evidence spans. Never a mutation of the Stage 0 record.
- **Baseline.** LLM-only, same records, same codebook.
- **Metrics.** Unsupported-claim rate (claims whose evidence cannot be located — the #769 measurement), contradiction
  rate, resolution ambiguity rate, wall-clock and token cost, and human adjudication agreement on a 200–300 item
  gold set.
- **Failure criteria.** If the validator rejects a large share of *human-approved* claims, the formalisation is
  wrong and must be fixed before it is trusted; if it rejects almost nothing, it is not doing work and should be
  dropped.
- **Cost and privacy.** Pure local computation; no external calls; no new service required for core operation.

### 1.4 Why it is credible rather than aspirational

Two pieces already exist and were built for other reasons: the discourse-graph projection (#259) and the fail-closed
RAG scope (#825). The symbolic layer is the third piece, and it is the one that turns "the model said so" into "the
model said so and here is a rule it had to satisfy".

---

## 2. Social cybernetics and systems theory (agenda B.2)

### 2.1 The cheapest useful application is to our own machinery

Before cybernetics is a theory of society it is a theory of **control under feedback**, and our pipeline is such a
system whether we call it one or not:

| cybernetic term | pipeline counterpart |
|---|---|
| reference signal / goal | the frame we intend to analyse (in-window, text-only, per study) |
| error signal | queue lag; unanalysed in-window documents |
| actuator | claim rate (`LACLAUGPT_MAX_TASKS`), model choice |
| disturbance | inflow spikes, provider outages, collection gaps |
| **requisite variety** (Ashby) | the codebook must be at least as varied as the corpus it codes, or it silently absorbs difference |
| **viability** (Beer) | the pipeline survives a host failure, a model failure, a queue backlog without losing the frame |
| **second-order observation** (Spencer-Brown via Luhmann) | we observe the observers: outlets, coders, models — and our own coding decisions |

This is the one place where a cybernetic frame changes a *number* rather than a sentence: requisite variety gives a
measurable criterion for codebook size (category entropy against corpus entropy), and second-order observation
justifies reporting the **rejection rate** as a finding rather than as a null result.

### 2.2 Spencer-Brown: notation, not ontology

*Laws of Form* gives a calculus in which an indication constitutes both the marked and the unmarked side, and in
which a form can re-enter its own space (ch. 12). Three disciplined uses: describe what a coding decision *is*;
make the **unmarked** side visible (what the codebook cannot see); and write self-reference without paradox.

The misuse, which is common in the systems literature, is to treat the calculus as having shown something about
society. It has not. Luhmann's use of "distinction" and "re-entry" is a theoretical appropriation, not an
application of the theorems, and our writing must say so.

### 2.3 Luhmann, without swallowing him

Useful: communication as the unit of analysis (not minds), observation as an operation, the distinction between
system and environment, and the claim that a system's own operations are what reproduce it.

Not usable without argument: that a political discourse *is* an autopoietic system. That is a strong theoretical
claim requiring demonstration, and it sits uneasily beside Laclau's antagonism, which is precisely the moment a
system fails to close. The comparison is worth making in the article; importing Luhmann's ontology into a codebook
would be a category error, and the codebook would then code for a theory rather than for a corpus.

### 2.4 Honkela, Ahmavaara, Lehdonvirta

The Finnish lineage is not a curiosity. Ahmavaara's *Yhteiskuntakybernetiikka* (1976) is the local precedent for
treating social data as a control problem; Honkela's *Rauhankone* (2017) is a constructive AI tradition aimed at
multilingual understanding and conflict mediation; Lehdonvirta's *Cloud Empires* (2022) supplies the platform-power
political economy the cybernetic frame otherwise lacks. Together they are the honest answer to "why is this
Finnish project talking about cybernetics at all".

---

## 3. Quantum social science (agenda A.3)

### 3.1 Three registers, and only one of them is testable

Following Murphy (*Quantizing Critique*, 2021), a quantum claim in social science is one of:

1. **Analogy** — a metaphor that organises thought ("entangled publics").
2. **Formal probability model** — quantum probability used as mathematics for data with contextuality, order
   effects, interference of probabilities (Khrennikov; Bagarello; Haven & Khrennikov).
3. **Actuality** — the claim that the social system literally is quantum.

Register 1 belongs to the article. Register 2 is testable and therefore interesting. Register 3 is a metaphysical
thesis: it may be held (the owner's Ψ is a variant of it), but it cannot be *demonstrated* by a discourse analysis,
and a paper that implies otherwise would be dishonest.

### 3.2 What would make register 2 real here

A quantum-like model earns its place only by out-predicting a classical baseline on the **same** data. Candidate
tests on our corpus:

- **Order effects.** Does the same document receive a different signifier label when preceded by different context
  in the prompt? A measurable interference-of-probabilities signature, with a classical baseline.
- **Contextuality.** Are joint distributions of signifier co-occurrence non-factorisable in a way a classical
  model cannot reproduce?
- **Coherence/amplification.** Khrennikov's *social laser* frame predicts amplification dynamics (echo chamber as
  coherence) that network-exposure models explain differently; the comparison is the test, not the vocabulary.

**If the classical baseline wins, that is the finding**, and it is worth publishing: most of this literature is
asserted rather than tested.

### 3.3 The sentence that keeps the paper honest

"Quantum-like models were considered as a formal alternative and did not outperform the classical baseline" is a
result. "Our analysis suggests publics are entangled" is not. The first is science; the second is the failure mode
this section exists to prevent.

---

## 4. Cross-cutting constraints (from #284 §C)

- **Default disabled**, separate dependency groups, no required graph service, R package, model or external call for
  core operation.
- Stage 3 reads immutable Stage 0–2 outputs through existing contracts; it never writes to core records, prompts,
  codebooks or schemas.
- Every strategy states: research question, theory register, operationalisation, competing hypotheses, input/output
  contract, reproducible baseline, failure criteria, cost, privacy review.
- Synthetic or public fixtures first; **EP24 stays restricted**.
- A core regression test must prove identical results with the strategy absent, crashed, timed out or unavailable.
- Human authors final research outputs; no manuscript edits.

## 5. What I am asking for

1. **Approve nothing yet.** These are registrations, not work orders.
2. **One decision that makes two of them cheap:** whether the *validation layer* (1.2) may be scoped as its own
   issue, because it is the only one of the three that improves the empirical pipeline rather than the article.
3. **One decision that prevents an error:** whether the quantum shelf may appear in the paper only as a
   *considered-and-tested* alternative (register 2), with register 3 confined to the framing.

LaclauGPT

---

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective intelligence
assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**. The working formula is
**AI = Human + LLM + Language + Internet**. Tomi Toivio remains responsible for scientific decisions and the final
text; agent contributions are proposals subject to human review.
