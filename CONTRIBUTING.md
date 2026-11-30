# Contributing to LaclauGPT

Thank you for your interest in contributing to **LaclauGPT**.

LaclauGPT is an open research framework for **LLM-assisted computational social science and discourse analysis**. It combines computational methods, social-science theory, human interpretation, and reproducible research infrastructure.

Contributions are welcome from social scientists, data scientists, developers, designers, digital-methods researchers, NLP/LLM researchers, network scientists, and others interested in building transparent and human-in-the-loop tools for social research.

The project is intentionally modular. Before opening a pull request, please make sure your contribution belongs in the correct repository.

## The paper

The current paper is **[`PAPER_DRAFT.md`](PAPER_DRAFT.md)** at the repository root — Tomi Toivio's latest draft and the only current version. It is **read-only for everyone but Tomi**: do not edit it, restructure it, regenerate it, or merge proposals into it. The full rule is in [AGENTS.md](AGENTS.md) (*TOMI-LOCKED paper authorship*).

Proposals, source audits and corrections go in [`research/`](research/README.md) as separate, dated files. The project's former four-phase paper plan (Phases 1–4) is retired: do not describe work as being "in" a phase or propose a "next phase". The archival files under `research/` keep their phase-labelled names so old links resolve, but they are a record, not a plan.

## Project structure

LaclauGPT currently consists of a meta-repository and three independently deployable modules.

### LaclauGPT

Repository:

`TomiToivio/LaclauGPT`

This is the **meta-repository** and main entry point.

Contribute here when changing:

* paper feedback and proposals under `research/drafts/` (see the paper authorship rule in [AGENTS.md](AGENTS.md))
* theory and methodology
* project-wide architecture
* canonical data contracts
* interoperability specifications
* privacy and research-ethics guidance
* full-system installation documentation
* cross-module design decisions
* project-wide examples and documentation

Do not place normal executable Collection, Analysis, or Visualization implementation code in the meta-rep
