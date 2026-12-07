# Contributing to LaclauGPT

Thank you for your interest in contributing to **LaclauGPT**.

LaclauGPT is an open research framework for **LLM-assisted computational social science and discourse analysis**. It combines computational methods, social-science theory, human interpretation, and reproducible research infrastructure.

Contributions are welcome from social scientists, data scientists, developers, designers, digital-methods researchers, NLP/LLM researchers, network scientists, and others interested in building transparent and human-in-the-loop tools for social research.

The project is intentionally modular. Before opening a pull request, please make sure your contribution belongs in the correct repository.

## The paper

The current manuscripts are the four separate publications listed in **[`MANUSCRIPTS.md`](MANUSCRIPTS.md)**. They are **read-only for everyone but Tomi**: do not edit them, restructure them, regenerate them, or merge proposals into them. Only the AI26 project plan has a dated deadline (31 December 2026); the others are TBD. The full rule is in [AGENTS.md](AGENTS.md) (*TOMI-LOCKED paper authorship*).

Proposals, source audits and corrections go in [`research/`](research/README.md) as separate, dated files. The project's former four-phase paper plan (Phases 1–4) is retired: do not describe work as being "in" a phase or propose a "next phase", and do not treat the four manuscripts as sequential phases. The archival files under `research/` keep their phase-labelled names so old links resolve, but they are a record, not a plan.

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

## Stable main and development workflow (2026-12-01)

- `main` is the stable production and scientific release branch, not a routine development target. Use tested releases or pinned commits for reproducible research.
- `develop` is the shared integration branch. Start each issue on a short-lived `feature/issue-<n>-<slug>` or `fix/issue-<n>-<slug>` branch from current `develop`. Open PRs against `develop`, not `main`.
- Agents must not commit directly to `main`, merge their own PRs without human review, or force-push shared branches. Run the existing quality gates and relevant integration tests before requesting review.
- Promote a validated `develop` snapshot to `main` through a reviewed release PR only with Tomi's approval. Verify cross-module compatibility, data migrations, and end-to-end operation; record the release tag or commit.
- An urgent production hotfix may branch from `main` only with Tomi's explicit approval; review and test it, merge through a PR, and incorporate the fix back into `develop`.
- Production Laskin, Roihu and Jeeves deployments use stable `main` or a pinned validated release. Test development builds in isolated checkouts and test datasets; never disrupt active jobs or silently change production.
- Historical branches are archival, not development or synchronization targets. The current manuscript ownership and all privacy, provenance and TOMI-LOCKED rules remain unchanged.
