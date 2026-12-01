# LaclauGPT

> [!IMPORTANT]
> **Continuous development:** `main` is the active code branch. Historical `phase-N` branches are archival, not synchronization targets.

> **Development policy:** Collection, Analysis and Visualization evolve continuously through small, tested changes on `main`. **The project no longer divides its papers into phases:** there is one paper draft, [`PAPER_DRAFT.md`](PAPER_DRAFT.md), and it may combine theory, method and preliminary results as the argument requires. Historical phase-named files, APIs and branches remain for compatibility and as an archive, not as a plan.

[![Meta-repo checks](https://github.com/TomiToivio/LaclauGPT/actions/workflows/ci.yml/badge.svg)](https://github.com/TomiToivio/LaclauGPT/actions/workflows/ci.yml)

**LaclauGPT** is an open social-science research framework for **LLM-assisted computational discourse analysis** of large textual and multimodal corpora. It combines computational methods with interpretive political research while keeping model outputs traceable to source evidence, uncertainty, provenance and human review.

> [!NOTE]
> **The paper.** [`PAPER_DRAFT.md`](PAPER_DRAFT.md) is Tomi Toivio's **latest draft and the only current version of the paper** — read-only for agents. It has not been published or peer reviewed, it is being rewritten, and its arguments, methods, scope and wording may change.


<!-- project-background:start -->
## Project background and funding

LaclauGPT grew out of research-software work at the **[Helsinki Hub on Emotions, Populism and Polarisation (HEPPsinki)](https://www.helsinki.fi/en/researchgroups/emotions-populism-and-polarisation), University of Helsinki**, and has been developed in connection with the **CO3**, **PLEDGE**, and **ENDURE** international research projects.

<!-- project-logos:start -->
<p align="center">
  <a href="https://www.co3socialcontract.eu/"><img src="https://raw.githubusercontent.com/TomiToivio/LaclauGPT/main/assets/co3-logo.svg" width="180" alt="CO3 project logo"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.pledgeproject.eu/"><img src="https://www.pledgeproject.eu/wp-content/uploads/2024/04/Pledge-Logo.png" height="88" alt="PLEDGE project logo"></a>
</p>
<p align="center">
  <small>CO3 and PLEDGE: European Union funding</small><br>
  <a href="https://european-union.europa.eu/principles-countries-history/symbols/european-flag_en"><img src="https://www.pledgeproject.eu/wp-content/uploads/2024/04/co-funded-by-european-union.png" height="54" alt="European Union funding acknowledgement for CO3 and PLEDGE"></a>
</p>
<p align="center">
  <a href="https://www.endure-project.org/"><img src="https://www.endure-project.org/_inhaltselemente/logo-kurz.png?width=500" height="54" alt="ENDURE project logo"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.aka.fi/"><img src="https://www.aka.fi/globalassets/aka_fi_vaaka_sininen.svg" height="44" alt="Research Council of Finland (Suomen Akatemia) logo"></a>
</p>
<p align="center"><small>ENDURE: University of Helsinki research funded by the Research Council of Finland</small></p>
<!-- project-logos:end -->

- **[CO3 — Continuous Construction of Resilient Social Contracts Through Societal Transformations](https://www.co3socialcontract.eu/)** studies how more democratic, inclusive and resilient social contracts can be built and renewed.
- **[PLEDGE — Politics of Grievance and Democratic Governance](https://www.pledgeproject.eu/)** studies the emotional dynamics of political grievances and democratic governance.
- **[ENDURE — Inequalities, Community Resilience and New Governance Modalities in a Post-Pandemic World](https://www.endure-project.org/)** examines inequalities, community resilience and governance after COVID-19.

**Funding.** CO3 and PLEDGE have been funded in the **Horizon Europe framework of the European Union (2024–27)**. ENDURE was a **Trans-Atlantic Platform funded consortium**; the work at the **University of Helsinki was funded by the Research Council of Finland (2022–25)**.

The original LaclauGPT pipeline was used in the **2024 European Parliament election** research programme to collect and analyse multimodal TikTok and Instagram material across multiple European countries. The present modular framework generalises that work into reusable Data Collection, Data Analysis and Data Visualization components.

<!-- project-background:end -->

## Start here: project map

**This repository is the LaclauGPT meta-repository and the main entry point to the project.** It contains the scientific paper, theory, project-wide architecture, canonical data contract, interoperability rules and full-system documentation. The executable pipeline is split into three focused peer repositories:

| Repository | Role |
| --- | --- |
| **[LaclauGPT](https://github.com/TomiToivio/LaclauGPT)** | **Meta-repo:** scientific paper, theory, architecture, shared contracts and complete-system documentation |
| **[LaclauGPT-Data-Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection)** | **Collect:** acquire/capture source material, normalize it, preserve raw data and provenance, and emit canonical records |
| **[LaclauGPT-Data-Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis)** | **Analyze:** enrich canonical records with NLP, embeddings, LLM-assisted discourse analysis, statistics, uncertainty and evidence-linked analytical proposals |
| **[LaclauGPT-Data-Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization)** | **Visualize/review:** dashboards, timelines, maps, graphs, corpus exploration and human researcher review |

The normal research flow is:

```text
Data Collection  ->  Data Analysis  ->  Data Visualization
       \                 |                    /
        \________ shared canonical record ___/
                         |
              LaclauGPT meta-repo
     paper draft + theory + shared contracts
```

If you arrived here looking for the **paper or theory**, stay in this repository. If you want to **run or develop one pipeline stage**, use the corresponding peer repository above. If you want the **complete system**, keep the four repositories as siblings in one workspace.

LaclauGPT is one generic discourse-analysis social data science pipeline for concurrent research projects. AI26 is active, FI27 is planned and disabled, and EP24 is a historical methodological case. See [the multi-project architecture](docs/architecture/MULTI_PROJECT_RESEARCH.md). Research projects are configurations and views, not software forks or publication phases.

The current flagship research programme is **[LaclauGPT: Ideological contestation over AI](PAPER_DRAFT.md)**. The project's canonical theoretical and methodological contract is **[THEORY.md](THEORY.md)**. How the research programme, its methodology and the one continuously maintained system co-evolve is documented in **[docs/ROADMAP.md](docs/ROADMAP.md)**; the software is not rebuilt when the paper changes.

The current AI26 deployment runs on two machines as one system — Laskin as the primary always-on Collection + Analysis + Visualization node, and NooPunk supplying continuous browser collection with on-demand analysis. Their roles, shared namespace and cross-machine deduplication rules are documented in **[docs/AI26_EXECUTION_ARCHITECTURE.md](docs/AI26_EXECUTION_ARCHITECTURE.md)**.

The framework is developed around Ernesto Laclau and Chantal Mouffe's discourse theory and Emilia Palonen's work on populism, polarisation and hegemonic dynamics, with project-specific extensions such as Critical AI Studies and sociotechnical imaginaries. The AI/AGI study is the main development case, but LaclauGPT is deliberately a **general research framework rather than a single-purpose AI ideology classifier**.

> [!WARNING]
> **Human-in-the-loop academic research only.** LaclauGPT's machine-generated interpretations are preliminary analysis to be verified by a human researcher. They must not be treated as final research findings or autonomous scholarly judgement.

## This repository

This repository is the **project and scientific-paper meta-repository**. It is the front door to the project, not a fourth implementation codebase. The scientific paper, theory, project architecture, interoperability rules, canonical cross-module data contract and full-system installation instructions live here. Executable implementation code lives in three independently installable peer repositories.

## Core modules

| Module | Responsibility | Repository |
| --- | --- | --- |
| Data Collection | acquisition, capture, normalization and collection-side storage adapters | [LaclauGPT-Data-Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection) |
| Data Analysis | NLP, embeddings, topic modelling, LLM-assisted analysis, statistics and analysis contracts | [LaclauGPT-Data-Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis) |
| Data Visualization | dashboards, plots, maps, graph/network views and research-facing visual exploration | [LaclauGPT-Data-Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization) |

Each module owns its Python package, tests, implementation-specific configuration and developer documentation.

## Plugin platform architecture

LaclauGPT uses a **“WordPress for computational social science”** metaphor: a small stable contract layer with optional collection, analysis, visualization and researcher-workflow plugins. This is a modularity model, not a decision to merge the three runtime modules.

The governing architecture is documented in [`docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md`](docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md). Collection, Analysis and Visualization remain independently deployable and communicate through versioned canonical contracts and explicit job/API boundaries.

## Canonical data contract

All three modules share one logical record contract defined in [`docs/CANONICAL_DATA_CONTRACT.md`](docs/CANONICAL_DATA_CONTRACT.md).

The governing rule is:

> **One phenomenon, one record contract, many storage adapters.**

`source_url` (or a stable URI-like equivalent when no normal URL exists) is the source identity anchor. CSV/Pandas, SQLite, MongoDB, JSONL, Parquet, Redis-backed workflows and S3/Allas references are storage or transport choices. They must not create different meanings or competing record schemas.

The evaluated technology stack, optional distributed/HPC adapters, deployment profiles and benchmark policy are recorded in [`docs/architecture/TECHNOLOGY_RADAR.md`](docs/architecture/TECHNOLOGY_RADAR.md). Its core rule is that advanced infrastructure may enhance LaclauGPT but must never become mandatory for a useful local research workflow.

## Recommended workspace layout

```text
LaclauGPT-workspace/
├── LaclauGPT/
├── LaclauGPT-Data-Collection/
├── LaclauGPT-Data-Analysis/
└── LaclauGPT-Data-Visualization/
```

Clone the meta-repository first:

```bash
git clone https://github.com/TomiToivio/LaclauGPT.git
cd LaclauGPT
```

Then clone missing peer modules:

```bash
./scripts/bootstrap-modules.sh
```

Update the three module repositories with ordinary Git pulls:

```bash
./scripts/update-modules.sh
```

Create and activate a Python environment, then install all three modules in editable mode:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -U pip
./scripts/install-modules.sh
```

The helper scripts deliberately do not pin module commits, manage shared configuration, or switch branches. At this stage the modules are independent repositories updated with ordinary `git pull --ff-only`.

See [`docs/installation/FULL_SYSTEM.md`](docs/installation/FULL_SYSTEM.md) for the same workflow in more detail.

## Install one module only

The modules remain standalone. Clone and install only what you need, for example:

```bash
git clone https://github.com/TomiToivio/LaclauGPT-Data-Analysis.git
cd LaclauGPT-Data-Analysis
python -m pip install -e .
```

The same pattern applies to Data Collection and Data Visualization. No module should require a checkout of this meta-repository merely to work.

## Configuration model

The project is **local-first**. A laptop workflow should work with CSV/SQLite/local files and in-memory/local caches where applicable. Distributed deployments may opt into MongoDB, Redis and S3-compatible object storage such as CSC Allas.

Secrets and machine-specific values belong in environment variables, ignored local config or a secret manager. Never commit research datasets, credentials, private endpoints, cookies, browser profiles, private study codebooks, generated outputs or local SQLite research databases to public repositories.

For restricted studies such as EP24 or Hungary26, follow [`docs/PUBLIC_PRIVATE_STUDY_ARCHITECTURE.md`](docs/PUBLIC_PRIVATE_STUDY_ARCHITECTURE.md): reusable engineering stays public, while study data, codebooks, researcher material, credentials, CSC identifiers/paths and unpublished outputs stay in the private runtime layer.

See [`docs/architecture/MODULAR_ARCHITECTURE.md`](docs/architecture/MODULAR_ARCHITECTURE.md), [`docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md`](docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md), [`docs/architecture/TECHNOLOGY_RADAR.md`](docs/architecture/TECHNOLOGY_RADAR.md), [`docs/architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md`](docs/architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md), [`docs/CANONICAL_DATA_CONTRACT.md`](docs/CANONICAL_DATA_CONTRACT.md), [`docs/RDF_APPLICATION_PROFILE.md`](docs/RDF_APPLICATION_PROFILE.md) and [`docs/INTEROPERABILITY_SPEC.md`](docs/INTEROPERABILITY_SPEC.md).

## Scientific paper and theory

The paper is **[`PAPER_DRAFT.md`](PAPER_DRAFT.md)** at the repository root — Tomi Toivio's draft, agent read-only. It is being rewritten, and the new version is expected to combine what the earlier plans called Phases 1–3 into a single paper.

**Phases are retired.** Earlier versions of this project organised its work around four numbered paper plans (Phase 1 research plan, Phase 2 expanded framework, Phase 3 preliminary results, Phase 4 final results). Those plans are archived under [`research/`](research/README.md) and **no longer describe the project's work**. Do not propose "the next phase", do not treat a phase number as a milestone, and do not assume a paper section belongs to a particular phase. See [`research/README.md`](research/README.md) for what the archived files are and how agents may use them.

[`THEORY.md`](THEORY.md) is the canonical high-level theory and methodology source. [`docs/ROADMAP.md`](docs/ROADMAP.md) describes how the paper, methodological development and the one continuously maintained technical pipeline co-evolve, with AI26 continuously guiding incremental development while other research projects exercise the general framework.

## Where changes belong

- Change collectors, ingestion or normalization code in **LaclauGPT-Data-Collection**.
- Change NLP/LLM/statistical analysis code in **LaclauGPT-Data-Analysis**.
- Change dashboards and visualization code in **LaclauGPT-Data-Visualization**.
- Change the paper, theory, cross-module architecture, interoperability, canonical data contract or project-level documentation here.

Do not reintroduce duplicate implementation code into this repository.

## Repository layout

```text
LaclauGPT/
├── README.md
├── PAPER_DRAFT.md      # Tomi's draft — agent read-only
├── THEORY.md
├── research/           # agent proposals, archived plans, verification notes
├── docs/
└── scripts/
    ├── bootstrap-modules.sh
    ├── update-modules.sh
    └── install-modules.sh
```

## Optional / experimental ecosystem

Research assistants, agent tooling, simulation laboratories and other experiments remain optional projects. They must not become hidden dependencies of the three core modules or of the scientific paper repository.

See [`docs/MIGRATION_TO_META_REPO.md`](docs/MIGRATION_TO_META_REPO.md) for the migration record and ownership decisions.