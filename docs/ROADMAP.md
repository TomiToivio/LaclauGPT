# Research and continuous development

**Publication policy (2026-11-30): The former phases 1–4 are retired and irrelevant to current planning.** Tomi will write a new manuscript soon, potentially combining theory, methodology and preliminary results formerly assigned to phases 1–3. Do not plan, prioritize or organize current research by phase. Existing phase-labelled documents and identifiers are historical or compatibility material only. Collection, Analysis and Visualization evolve continuously on `main`; preserve scientific, privacy, provenance and module-boundary constraints.

**Tomi-owned manuscript:** [PAPER_DRAFT.md](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md) is read-only for agents on every branch. Tomi alone rewrites it. Do not edit, regenerate, merge proposals into, or otherwise change the manuscript without explicit authorization for the exact edit. Put evidence-backed suggestions in [research/drafts/](https://github.com/TomiToivio/LaclauGPT/tree/main/research/drafts); proposals are not adopted merely by merging them.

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


The [former roadmap](../research/FORMER_PHASE_ROADMAP.md) is preserved for historical context only.
