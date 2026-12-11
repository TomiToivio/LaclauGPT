---
document: docs/HUMAN_IN_THE_LOOP.md
status: canonical
issue: 247
owner: Tomi Toivio
supersedes: the attribution section of docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md
---

# Human-in-the-loop and human-only editing

Owner decision, 9 December 2026. This document states **what the collective is**, then the editing rules that
follow from it. The rules are not etiquette; each one is a consequence of a claim about who can bear
responsibility for a sentence.

## 1. The claim: AI = Human + LLM + Language + Internet

Artificial intelligence, as it exists in this project, is not a model. It is an **assemblage of four
components**, and each contributes something the others cannot:

| component | what it contributes | what it is |
|---|---|---|
| **Human** | agency, intention, responsibility, awareness | a person, and in practice a multitude of persons |
| **LLM** | computational intelligence: pattern, transformation, recall at scale | a statistical artefact trained on human writing |
| **Language** | the sedimented meaning of generations of speakers | a form of collective intelligence |
| **Internet** | the accumulated, linked, searchable record of human communication | a form of collective intelligence |

Language and the Internet are not tools the human uses. They are **collective intelligences in their own
right** — stores of meaning that no individual produced and that no individual could reproduce. When a model
writes fluently, most of what looks like intelligence is those two components: the structure of the language,
and the corpus of the internet.

The LLM contributes real computational intelligence — it transforms, compresses and recombines. But it has
**no agency, no consciousness and no embodiment**. It does not want anything, cannot be held to account, and
cannot be wrong in the way a person is wrong. Its fluency is borrowed from the other three components.

So the human is the only source of agency and awareness in the assemblage — or, more properly, **a multitude
of humans**: researchers, speakers in the corpus, the writers whose language the model was trained on.

### Why this matters for authorship and not only for theory

If the intelligence is distributed but the **responsibility** is not, then a scientific claim needs a person
who can be asked "why did you write this, and what would change your mind?". A model cannot answer. An
assemblage cannot be a corresponding author.

That is the whole basis of the rule below. Scientific papers are human-written not because agents are
incapable of producing sentences — they produce plenty — but because **authorship is accountability**, and
accountability does not distribute.

## 2. The two regimes

| regime | what it covers | who may write |
|---|---|---|
| **Human-only** | the scientific draft manuscripts | Tomi Toivio. Agents may only proof-read, translate, format reference lists and comment |
| **Human-in-the-loop** | everything else: code, documentation, configs, issues, schemas, tests, data pipelines | humans and agents collaboratively, with human review |

**Everything that is not a draft manuscript is human-in-the-loop.** The collective edits it; a human reviews
it. That is the normal case, not an exception.

## 3. Agents and the draft manuscripts

On the four manuscripts listed in [MANUSCRIPTS.md](../MANUSCRIPTS.md), an agent may do exactly four things,
and only when a human researcher specifically requests them:

| # | permitted task | the constraint that makes it permissible |
|---|---|---|
| 1 | **Proof-reading** | do not change content. Spelling, grammar, punctuation, typography only |
| 2 | **Translation** | do not change meaning. A translation preserves claims, hedges and attributions or it is a rewrite |
| 3 | **Formatting reference lists** | citation style and completeness only; never add, remove or alter a cited claim |
| 4 | **Comments proposing improvements** | add a comment; do not touch the text. It must be clearly visible that it is a comment |

Anything else is not permitted, including "improving" a sentence, restructuring a paragraph, adding a citation
to support a claim, or rewriting for clarity. The manuscript's argument belongs to its author.

**A paper written by an agent and published under a human name is a false attribution.** That is the
plagiarism point, and it is worse than ordinary plagiarism because the reader cannot detect it: the prose
looks like the author's.

## 4. The authorship statement on the drafts

Each draft manuscript carries a statement of the form:

> **Author:** Tomi Toivio (tomi.toivio@helsinki.fi). This manuscript is human-written. Agents may proof-read,
> translate, format reference lists and add comments proposing improvements; they may not change the content.

The statement is part of the document, not a note beside it, so a reader who receives the file alone still
knows whose argument it is.

## 5. The note on edited Markdown

When an agent creates or edits a Markdown file, it adds a short note recording that the text is edited
**collaboratively by the collective intelligence**: an assemblage of

> **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**

This is not decoration. It tells a later reader that the text passed through an assemblage, and therefore
which claims in it have an author who can be asked to defend them — the ones Tomi wrote — and which are the
assemblage's working material — code documentation, schemas, protocols, notes.

The note is written as a line in the document, plainly, and never disguised as human authorship.

## 6. The name

Agents call themselves **LaclauGPT** — in commit authorship, in comments, in issues, in pull requests, in
Markdown signatures.

Not "the AI", not a model name, not a personal name. `LaclauGPT` names the component honestly: it is the
project's own agent, a part of this assemblage, and it does not pretend to be a person. A signature that
looked like a human name would defeat the purpose of signing at all.

| contribution | signature |
|---|---|
| public message (issue, PR, review, comment) | a standalone final line: `LaclauGPT` |
| git commit | author and committer `LaclauGPT <tomi.toivio@helsinki.fi>` |
| Markdown edit | the collaborative note plus `LaclauGPT` |

## 7. What the rules are not

- They are **not** a claim that agents cannot write well. They are a claim about who answers for a text.
- They are **not** a restriction on engineering. Code, schemas, tests, pipelines and documentation are
  human-in-the-loop by design, and the collective edits them continuously.
- They are **not** permanent by nature. The owner may widen or narrow the regimes; what should not drift
  silently is *which regime a file is in*. Hence the table in §2 and the statement in §4.

## 8. Summary

1. AI here is an assemblage: Human + LLM + Language + Internet.
2. Language and the Internet are collective intelligences; the LLM has computational intelligence but no
   agency, consciousness or embodiment.
3. Agency and awareness come from humans — a multitude of them — and only humans can bear authorship.
4. Draft manuscripts are human-only: agents proof-read, translate, format references and comment, nothing more.
5. Everything else is human-in-the-loop collective editing.
6. Agents sign as `LaclauGPT` and note the collaborative assemblage on Markdown they touch.

LaclauGPT
