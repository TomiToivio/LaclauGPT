# Paper drafts: agent proposals for Tomi

Tomi Toivio alone writes the research papers. This directory is where an agent puts a
**proposal** instead of editing a manuscript. Full rule: `AGENTS.md` → *TOMI-LOCKED paper
authorship*.

The rule exists because of a concrete event: a direct edit to §4.2 of the manuscript (now `LaclauGPT_Ideological_Contestation_Over_AI.md`) in
`b6bf48d` changed the manuscript without Tomi writing it. A count refresh, a sampling decision or
an "align the paper with the code" request is **not** authorization to edit a paper — it is a
request to prepare something Tomi can accept, reject or rewrite.

## What belongs here

A proposal that Tomi could act on without opening the agent's transcript:

- a **count or number** that has changed and the sentence that quotes the old one;
- a **sampling decision** that alters what a cell can support;
- a **wording** correction where the manuscript now contradicts the corpus, the codebook or the
  documented method;
- a **citation** that a claim needs and does not have.

Proofreading (spelling, grammar, punctuation, typography) is separate: report it in the task
reply, or here if it is long, and never apply it to a manuscript unless Tomi authorizes that file
and passage in the current task.

## Naming

```
NNNN-draft-<section>-<slug>.md
```

Numbered in the order created, never reused; `0007-draft-4.2-finnish-elite-count.md`. Use
`TEMPLATE.md` as the starting point and keep its headings — a proposal whose evidence cannot be
found is not reviewable.

## What a proposal must say

- **Paper and section**, and the exact current sentence, quoted.
- **The proposed replacement text**, written out. Tomi will rewrite it; he should not have to
  reconstruct what was meant.
- **Evidence**: the query or command, the numbers it returned, the date, and the file or commit the
  numbers came from. Separate *verified* from *assumed*.
- **What changes for the argument**, including whether the claim becomes weaker. A proposal that
  only strengthens a claim is suspect until it says why.
- **What this does not establish**: the limits the reader should keep (a thin cell, a confounded
  window, an exploratory-only treatment).

## Rules

1. Never edit `LaclauGPT_Ideological_Contestation_Over_AI.md` (or any manuscript) from this directory's work.
2. A proposal is not an authorization, and merging one is not accepting it.
3. When superseded, mark `Status: superseded by NNNN-...` and leave the file in place; the history
   of what was proposed is part of the record.
4. If a proposal depends on a code or data change that has not landed, say so and keep the proposal
   `Status: pending` rather than describing the future state as current.
