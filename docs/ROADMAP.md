# Research and continuous development

**Publication policy (2026-12-08, #210):** Four distinct Tomi-owned manuscripts are listed in [the publication plan](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/PUBLICATION_PLAN.md). Only the AI26 project plan is due 31 December 2026; the other three deadlines are TBD. These manuscripts are not numbered publication phases or software milestones. Archived phase-labelled material remains historical. Software evolves continuously within the existing core and optional Stage 3 boundaries.

**TOMI-LOCKED manuscripts:** All four drafts in the [publication plan](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/PUBLICATION_PLAN.md) are read-only for agents on every branch. Tomi alone writes them. Submit evidence-backed proposals separately in `research/drafts/`; never merge proposals into manuscripts without explicit authorization.

## Current research plan

- **Evidence:** use the continuously running AI26 pipeline, with timestamped measurements and provenance in reports and research notes.
- **Method:** develop and validate methods through human review, not stage completion.
- **Sources and corrections:** retain earlier proposals as historical research material for Tomi to evaluate.

## Near-term operational priority

The priority is the working system rather than the next architecture:

1. collect real AI26 data reliably — hourly cycles, source coverage, visible failures;
2. analyse it with the existing pipeline and read the outputs critically;
3. visualize and inspect the results, with human review of what the machine asserts;
4. fix the faults that are observed, improve quality and coverage, and repeat.

A later paper adds requirements to this loop when the research needs them. It does not trigger
a rebuild, a new branch or a replacement architecture.

## Guiding development cycle

```text
Paper / theory
     ↓
Methodology
     ↓
LaclauGPT implementation
     ↓
AI26 + other research projects
     ↓
Human interpretation and evaluation
     ↓
Revisions to theory, methods and technology
     ↺
```

Three tracks evolve together continuously:

1. **Paper(s) and theory** — the scientific argument, research questions, theoretical framework, methodological justification and empirical findings.
2. **Methodology** — operationalisation of discourse theory, computational and LLM-assisted methods, validation, uncertainty, provenance and human-in-the-loop interpretation.
3. **Technology** — the real-time Collection → Analysis → Visualization pipeline, shared contracts, deployment profiles and research-facing interfaces.


## Future backlog — planned, not current work

Items here are deliberately outside the near-term priority. They exist so that a later decision has
something to decide against; nothing below is scheduled, authorized or partially implemented.

- **Optional Stage 3 plugin: parliamentary politics, two-axis ideology and socioeconomic context**
  ([#185](https://github.com/TomiToivio/LaclauGPT/issues/185)). Research-method proposal and source
  inventory:
  [`research/drafts/2026-12-08-stage3-parliamentary-politics-proposal.md`](../research/drafts/2026-12-08-stage3-parliamentary-politics-proposal.md);
  proposed concept namespaces in [`PROPOSED_CONCEPTS.md`](../PROPOSED_CONCEPTS.md). Planning is complete
  and recorded in the
  [closing decision](https://github.com/TomiToivio/LaclauGPT/issues/185#issuecomment-7501660482);
  implementation waits for explicit approval, and the axis codebook ownership and the party join key are
  still undecided.

The [former roadmap](../research/FORMER_PHASE_ROADMAP.md) is preserved for historical context only.
