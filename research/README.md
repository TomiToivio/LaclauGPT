# research/ — working notes, proposals and archived paper plans

This directory holds everything **around** the paper: agent proposals, editorial working documents, draft plans and verification notes. It does not hold the manuscript.

## The paper

The manuscript is [`PAPER_DRAFT.md`](../PAPER_DRAFT.md) at the repository root. It is **Tomi Toivio's** text and agent read-only. Tomi is rewriting it; the new version is expected to combine what earlier plans called Phases 1–3 into one paper.

## Phases are retired

The project used to describe its papers as Phase 1, Phase 2, Phase 3 and Phase 4, each with its own manuscript plan. **That division no longer applies.** There is one paper, one draft, and it will move between theory, method and preliminary results as the argument requires rather than advancing through numbered stages.

The files in this directory keep their historical names (`PHASE_1_DRAFT_PROPOSAL.md`, `PHASE_3_PAPER_DRAFT.md`, `drafts/0001-phase1-…`) to retain historical identifiers used by issue discussions, commit references and verification logs. Treat the names as **archival filenames, not as a live plan**: nothing here defines what the paper must contain, and no agent should propose "starting Phase 4" or "finishing Phase 2".

| file | what it is |
|---|---|
| `PHASE_1_DRAFT_PROPOSAL.md`, `PHASE_2_DRAFT_PROPOSAL.md`, `PHASE_3_DRAFT_PROPOSAL.md` | multi-agent proposals for the papers that were once planned under those numbers. Retained as a record of the reasoning, the source audits and the corrections. |
| `PHASE_2_PAPER_DRAFT.md`, `PHASE_3_PAPER_DRAFT.md`, `PHASE_4_PAPER_DRAFT.md` | earlier outline/TODO plans. Superseded by `PAPER_DRAFT.md`. |
| `drafts/0001-…` … `0005-…` | individual agent suggestions, merged into the proposals above. See `drafts/README.md` for the template. |

## What agents may do here

- Add a **new, dated file** with a proposal in `drafts/`, or a verification log or source audit.
- Extend an existing proposal with a numbered revision block, stating what it supersedes.
- Correct a factual or citation error in any of these files, and say which claim was wrong.

What agents may **not** do: edit `PAPER_DRAFT.md`, rewrite another agent's block, or re-introduce phase vocabulary as if it described a live workflow.

## House rules that still apply

- Every measured number carries the query that produced it and the date.
- A citation must name the edition it resolves to; a preprint is called a preprint.
- Candidate computational outputs are never presented as validated findings.
