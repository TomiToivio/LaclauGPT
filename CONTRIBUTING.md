# Contributing to LaclauGPT

Thank you for your interest in contributing to **LaclauGPT**.

LaclauGPT is an open research framework for **LLM-assisted computational social science and discourse analysis**. It combines computational methods, social-science theory, human interpretation, and reproducible research infrastructure.

Contributions are welcome from social scientists, data scientists, developers, designers, digital-methods researchers, NLP/LLM researchers, network scientists, and others interested in building transparent and human-in-the-loop tools for social research.

The project is intentionally modular. Before opening a pull request, please make sure your contribution belongs in the correct repository.

## Where to contribute

Open reusable issues and pull requests in the public repository that owns the component.
For example, report a date parsing bug with a fictional record and the expected date.
Keep the actual collection run, study code, sampling decisions and findings in
`TomiToivio/LaclauGPT-Private`. Check screenshots, test output and attachments too.
See [the routing guide](docs/PUBLIC_PRIVATE_BOUNDARY.md) for mixed tasks.

AI (愛) - Don't Collapse The Wave Function!

## The paper

The four current drafts are listed in [the publication plan](docs/PUBLICATION_PLAN.md). All are **read-only for everyone but Tomi**; see [AGENTS.md](AGENTS.md) (*TOMI-LOCKED paper authorship*).

Proposals, source audits and corrections go in the private repository as separate, dated files. The project's former four-phase paper plan (Phases 1–4) is retired: do not describe work as being "in" a phase or propose a "next phase". The archival files under `research/` keep their phase-labelled names so old links resolve, but they are a record, not a plan.

## Project structure

LaclauGPT currently consists of a meta-repository and three independently deployable modules.

### LaclauGPT

Repository:

`TomiToivio/LaclauGPT`

This is the **meta-repository** and main entry point.

Contribute here when changing:

* reusable methods documentation and synthetic demonstrations
* theory and methodology
* project-wide architecture
* canonical data contracts
* interoperability specifications
* privacy and research-ethics guidance
* full-system installation documentation
* cross-module design decisions
* project-wide examples and documentation

Do not place normal executable Collection, Analysis, or Visualization implementation code in the meta-rep

## Branch model: main is the development branch until a stable version (2026-12-11)

- **`main` is the up-to-date development and integration branch.** There is no separate integration branch: reviewed pull requests land on `main`, and `main` is the state every agent reads before starting work.
- **`main` becomes stable only when Tomi declares a stable version.** Until then `main` is development; production and reproducible research use a pinned, validated commit or release.
- **Development branches are named after the issue: `issue-<n>`** (for example `issue-177`), cut from current `main` with one reviewed pull request against `main`. Do not open a second branch for an issue that already has one; work that needs its own branch needs its own issue.
- **All agents working an issue collaborate in that same `issue-<n>` branch.** Fetch it before your first commit, continue on it instead of creating a parallel branch, and push early; check the issue comments before starting and before pushing, say which files you are touching, and pull before you push.
- **`develop` and `development` are retired.** Their history is preserved; they are not advanced, synchronized, branched from or merged into, and no pull request targets them.
- **`stable` is reserved** for a version Tomi explicitly declares after validation.
- Agents must not commit directly to `main`, merge their own PRs without human review, or force-push shared branches. Run the existing quality gates and relevant integration tests before requesting review.
- Historical `phase-*`, `feature/*` and legacy branches are archival: read them for history, never develop on them. Manuscript ownership and all privacy, provenance and TOMI-LOCKED rules remain unchanged.

These contribution guidelines are edited collaboratively by the collective intelligence: an assemblage of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet. Scientific decisions and manuscript authorship stay with the human researchers.

LaclauGPT
