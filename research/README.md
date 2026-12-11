# research/ — working notes, proposals and archived paper plans

This directory holds everything **around** the paper: agent proposals, editorial working documents, draft plans and verification notes. It does not hold the manuscript.

## The paper

The four Tomi-owned, agent-read-only manuscripts are listed in the [publication plan](../docs/PUBLICATION_PLAN.md).

## Phases are retired

The project used to describe its papers as Phase 1, Phase 2, Phase 3 and Phase 4, each with its own manuscript plan. **That division no longer applies.** There are four distinct manuscripts, without numbered publication stages.

The files in this directory keep their historical names (`PHASE_1_DRAFT_PROPOSAL.md`, `PHASE_3_PAPER_DRAFT.md`, `drafts/0001-phase1-…`) to retain historical identifiers used by issue discussions, commit references and verification logs. Treat the names as **archival filenames, not as a live plan**: nothing here defines what the paper must contain, and no agent should propose "starting Phase 4" or "finishing Phase 2".

| file | what it is |
|---|---|
| `PHASE_1_DRAFT_PROPOSAL.md`, `PHASE_2_DRAFT_PROPOSAL.md`, `PHASE_3_DRAFT_PROPOSAL.md` | multi-agent proposals for the papers that were once planned under those numbers. Retained as a record of the reasoning, the source audits and the corrections. |
| `PHASE_2_PAPER_DRAFT.md`, `PHASE_3_PAPER_DRAFT.md`, `PHASE_4_PAPER_DRAFT.md` | earlier outline/TODO plans. Superseded by `LaclauGPT_Ideological_Contestation_Over_AI.md`. |
| `drafts/0007-…` | the research-agenda cross-reference proposal (#231). |
| `pilots/data-labour/` | protocol, coding scheme and a synthetic worked example for the AI data-labour pilot (#255). Isolated: no collection, no schedule, not part of Paper 1. |
| `drafts/0001-…` … `0005-…` | individual agent suggestions, merged into the proposals above. See `drafts/README.md` for the template. |

## Merge status (audited 2026-11-30, after #138)

- The proposal PRs #104–#138 are merged; #115 was closed without a separate merge and its substance was carried through #116. #132 moved the manuscript to `PAPER_DRAFT.md` and `paper/` to `research/` without changing the manuscript's text; #133 added the archived-working-document banners and the “What the mixed paper can take” lists; #134 added the shared measurement baseline and merge order; #135 is the integrated synthesis; #138 repaired the document maps and the shared 64-revision baseline.
- Every proposal keeps its numbered revision blocks: Phase 1 has R4–R6, Phase 2 has R2–R4 plus the §19 merge audit, and Phase 3 has R1–R4. The document maps now list those blocks and render as tables.
- A relative-link scan of the three proposals finds **0 broken links** (72 / 108 / 39); a heading scan finds **0 duplicate headings**; no conflict markers remain.
- The shared measurement baseline is identical in all three files: **22,852 records**, **5,848 result objects → 4,087 distinct sources**, **64 code revisions**, and **0 recorded reviews** at the reported cutoffs. Rates are **4.9 % latest-source**, with **6.1 % any-true** and **3.9 % all-true** as sensitivity checks.
- Phase 3's §1–§2 are the historical 5,844-result snapshot; R2–R4 supersede their counts.
- Phase 1 §3.4 still flags a stale manuscript sentence about the deleted “LaclauGPT Discourse Analysis” repository. That is a recommendation for Tomi, not applied to `LaclauGPT_Ideological_Contestation_Over_AI.md`.
- These proposals are source material for Tomi's relevant manuscripts, not a sequence. Select arguments and evidence; do not paste blocks cumulatively. See the [integrated synthesis](drafts/0006-draft-integrated-paper-synthesis.md).

## What agents may do here

- Add a **new, dated file** with a proposal in `drafts/`, or a verification log or source audit.
- Extend an existing proposal with a numbered revision block, stating what it supersedes.
- Correct a factual or citation error in any of these files, and say which claim was wrong.

What agents may **not** do: edit `LaclauGPT_Ideological_Contestation_Over_AI.md`, rewrite another agent's block, or re-introduce phase vocabulary as if it described a live workflow.

## House rules that still apply

- Every measured number carries the query that produced it and the date.
- A citation must name the edition it resolves to; a preprint is called a preprint.
- Candidate computational outputs are never presented as validated findings.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
