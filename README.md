## Legacy repository lifecycle — 15 December 2026

Under [umbrella #391](https://github.com/TomiToivio/LaclauGPT/issues/391), [Multimodal-Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) and [TikTok-Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) are read-only historical research archives, not active development targets. Route all analysis changes to [Data Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis) and collection changes to [Data Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection). Harvest only missing useful behavior from pinned historical revisions with attribution, license and tests; never write code or schedule maintenance in the archives. Preserve citations and history. EP24 compatibility remains optional; generic core and privacy gates unchanged. GitHub marks both repositories archived. Keep them out of active task queues, periodic jobs and branch-based dependencies.

Collaboratively maintained by Tomi Toivio + LaclauGPT + Language + Internet.

AI (愛) - Don't Collapse The Wave Function!

# LaclauGPT

[Project website](https://tomitoivio.github.io/LaclauGPT/) · [Research and citation](https://tomitoivio.github.io/LaclauGPT/research/) · [Read-only demo](https://laclaugpt.site/)

**Other repositories** · [Data Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection#readme) · [Data Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis#readme) · [Data Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization#readme)

How does a short video make AI look like a promise or a threat? LaclauGPT helps researchers trace an interpretation from the original material through model annotations to human review.

[Published short-video study](https://hrcak.srce.hr/352155) · [AI contestation draft](https://github.com/TomiToivio/LaclauGPT/blob/main/LaclauGPT_Ideological_Contestation_Over_AI.md) · [HEPP slides, 21 December 2026 (HTML)](https://tomitoivio.github.io/LaclauGPT/hepp-2026/)

Anyone can [contribute](CONTRIBUTING.md) to the public software, documentation and tests.
Use synthetic examples in public. University projects, including their code, issues and results,
belong in the private repository. See [where to contribute](docs/PUBLIC_PRIVATE_BOUNDARY.md).

AI (愛) - Don't Collapse The Wave Function!

[![Meta-repo checks](https://github.com/TomiToivio/LaclauGPT/actions/workflows/ci.yml/badge.svg)](https://github.com/TomiToivio/LaclauGPT/actions/workflows/ci.yml)

[![DOI](https://zenodo.org/badge/github/1008913507.svg)](https://doi.org/10.5281/zenodo.24714838)

[![Read the paper](https://img.shields.io/badge/Publication-Read%20the%20paper-blue)](https://hrcak.srce.hr/352155)

## Software citation and archival

LaclauGPT releases are archived in Zenodo.

- Software DOI: https://doi.org/10.5281/zenodo.24714838
- Citation metadata: [CITATION.cff](CITATION.cff)

<!-- shared-description:start -->
**LaclauGPT** is the research hub of **Discourse Machine** — the Anarcho-Computational/Discourse-Theoretical
Machine (AC/DT) — an open-source pipeline for collecting, analysing and visualising research data.
[Tomi Toivio](https://orcid.org/0000-0002-1335-0478) created it in
[HEPP at the University of Helsinki](https://www.helsinki.fi/en/conferences/emotions-populism-and-polarised-politics-media-and-culture)
for the 2024 European Parliament election study (EP24). It brings social science and social data science
together through multimodality, Laclau and Mouffe's discourse theory, and large language models.

Credit the collective research design separately from software authorship. [Palonen et al.](https://doi.org/10.20901/an.23.06)
describe AC/DT as an interpretive practice. Drawing on Feyerabend, researchers choose and revise methods as the
material and research question demand. In EP24, researchers observed what curated feeds showed during a
common collection period, kept field notes and used computational annotation to revisit the videos. A feed
observation, an LLM annotation and a researcher's interpretation each have a different evidential status.
Preserve those distinctions when documenting how a political claim was inferred from speech, images or sound.
The paper credits researchers from [CO3](https://www.co3socialcontract.eu/), [PLEDGE](https://www.pledgeproject.eu/),
[MORES](https://mores-horizon.eu/about) and [ENDURE](https://www.endure-project.org/project/index.html). See
[Palonen et al., pp. 168–171](https://hrcak.srce.hr/file/508014) and the
[Helka record](https://helka.helsinki.fi/permalink/358UOH_INST/1ict7no/cdi_crossref_primary_10_20901_an_23_06).
<!-- shared-description:end -->

The canonical copy of this description, with the credit rules that follow from it, is
[docs/PROJECT_DESCRIPTION.md](docs/PROJECT_DESCRIPTION.md). The module repositories carry the same block.
For methodology, repository roles and research-data stewardship in one page, see
[AC/DT research stewardship](docs/ACDT_RESEARCH_STEWARDSHIP.md); the routing table and inventory are in
[docs/REPOSITORY_ROLES.md](docs/REPOSITORY_ROLES.md).

### The name: Discourse Machine

**AC/DT is Discourse Machine** — properly the *Anarcho-Computational/Discourse-Theoretical Machine* — and
this repository is its research hub. The name was decided by Tomi Toivio on 2026-12-11 and is recorded with
its rationale in [Discourse-Machine](https://github.com/TomiToivio/Discourse-Machine) ([#1](https://github.com/TomiToivio/Discourse-Machine/issues/1),
[`docs/NAMING.md`](https://github.com/TomiToivio/Discourse-Machine/blob/main/docs/NAMING.md)); the parallel
documentation change here is [#325](https://github.com/TomiToivio/LaclauGPT/issues/325).

It is a **tribute to Simon Lindgren's** forthcoming *Discourse Machines: Power and Knowledge in the Age of
Large Language Models* (Polity, 2026) and **a question, not a claim**: nobody here has read the book, so
whether this apparatus is a discourse machine in his sense stays open until someone does.

The name is also deliberately wider than one author. Discourse Theory is **Laclau and Mouffe** —
*Hegemony and Socialist Strategy* (1985) is co-authored — and our reading runs through their post-Marxist
and post-structuralist ancestors (Saussure, Althusser, Lacan, Foucault), their disagreements (Butler,
Negri, Žižek), later work in the tradition (Stavrakakis, Howarth, Glynos, Palonen, HEPP/HSSH, the AC/DT
team). The [two-stage core](docs/THREE_PAPER_REQUIREMENTS.md) uses Kress and van Leeuwen’s
Multimodal Social Semiotics for description, followed by Laclau’s Discourse Theory for interpretation.
Leif Weatherby’s *Language Machines* supports the methodological discussion of relational meaning.
The Discursive-Material Knot remains a future extension.

Renaming **documents and prose**. It does not rename repositories, packages, modules, environment
variables, Mongo collections, dashboard fields or data fields: those need a separate, authorised migration
with a data-steward record, and the four manuscripts are human-written and untouched by naming.

Project-wide research practice and agent attribution are defined in [`docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md`](docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md); implementation coverage is in [`docs/AGENT_POLICY_COVERAGE.md`](docs/AGENT_POLICY_COVERAGE.md). The canonical programming-language hierarchy is defined in [`docs/LANGUAGE_POLICY.md`](docs/LANGUAGE_POLICY.md) (Python-first; see [#412](https://github.com/TomiToivio/LaclauGPT/issues/412), extended by [#415](https://github.com/TomiToivio/LaclauGPT/issues/415)).

## Current project repositories

LaclauGPT is a distributed research infrastructure. Its components have different deployment requirements: collection needs a desktop environment for browser-based acquisition, large-scale textual and multimodal analysis requires supercomputing or substantial GPU resources, and visualization needs a web server to make results accessible to researchers. Separate repositories allow each component to be developed and deployed on suitable infrastructure while interoperating through shared data contracts. Co-located deployments are also possible when resources permit.

| Repository | Responsibility | Typical deployment |
| --- | --- | --- |
| [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) | Scientific hub, theory, manuscript and shared contracts | Researcher workspace |
| [LaclauGPT-Data-Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection) | Source acquisition, normalization and provenance | Desktop workstation with browser access |
| [LaclauGPT-Data-Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis) | Evidence-linked LLM-assisted discourse analysis | Supercomputer or GPU-equipped compute server |
| [LaclauGPT-Data-Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization) | Dashboards, exploration and human review | Web server |



**Where to read the code:** each component keeps one plain-language map from research step to Python file and to its inputs and outputs — [Data-Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection#where-the-code-lives) and [Follow one record](https://github.com/TomiToivio/LaclauGPT-Data-Collection#follow-one-record), [Data-Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis#active-analysis-pipeline--one-main-file-per-step) and [Trace one statement offline](https://github.com/TomiToivio/LaclauGPT-Data-Analysis#trace-one-statement-offline), [Data-Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization#where-to-find-the-dashboard-code). Shared standards: [AGENTS.md](AGENTS.md#research-code-and-documentation-standards-issue-421-shared-floor).
`Collection → Analysis → Visualization` · Shared [canonical data contract](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/CANONICAL_DATA_CONTRACT.md).

The four rows above are the working surface. [Repository roles and handoff](docs/REPOSITORY_ROLES.md) adds the
supporting and archival repositories, states what each one owns, and gives the rule for deciding where a
change goes. Two EP24 repositories are archival: they produced the published results and are not developed
further.

## December 2026 release

The year-end release target was **31 December 2026**: finish and freeze the simple generic
pipeline, the first AI26 paper and the datasets. The point-in-time checklist and evidence
are in [December 2026 release status](docs/releases/december-2026-status.md); the page is a
snapshot, not a live countdown.
The tracker measures status; it does not edit the issue, the manuscript or a release.

## Legacy repositories — EP24

The following repositories contain the original 2024 European Parliament election (EP24) implementation. They are retained for historical reference and reproducibility, rather than forming part of the current modular pipeline.

- [LaclauGPT-Multimodal-Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) — **archived**: the original multimodal pipeline, kept for paper reproducibility; its successor is Data Analysis `multimodality/`.
- [LaclauGPT-TikTok-Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) — **archived**: the original TikTok capture tooling; Data Collection owns acquisition and already carries the extension and collector.

## Research projects

**AI26 — Global first-order observation, local second-order observation.**

AI26 observes global paradigm shifts and how Finnish society and politics observe, interpret and respond to them. Over time, discourse trends can be compared with mainstream news, opinion polls and socioeconomic indicators to contextualize discursive change without assuming causation.

| Project | Status | Focus |
| --- | --- | --- |
| AI26 | Active | Ideological contestation over AI; longitudinal research |
| FI27 | Planned / disabled | Finnish parliamentary election discourse |
| EP24 | Historical | European Parliament elections; multimodal methodological case |

One generic pipeline is the approved direction: projects are versioned configurations and research views, not software forks. Multi-project support is being introduced incrementally; AI26 remains the active runtime. FI27 is not yet activated and restricted EP24 data remain separate. [Multi-project architecture](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/architecture/MULTI_PROJECT_RESEARCH.md).

Separate from the empirical pipeline, agent-society and ideological-formation experiments are exploratory: they are labelled as simulations wherever they appear, and their outputs stay visibly separate from observed research data.

## Research and methodology

Palonen et al. (2026) describe AC/DT in a published study of short videos during the 2024 European elections.
Toivio’s draft asks how elite, parliamentary and grassroots actors give AI competing meanings.
Critical AI studies, accelerationism and existential risk are starting points for inquiry. The draft
proposes a research design and makes no claim about which position is most common.

Digital ethnography adds field observations to post-API collection. After technical preprocessing,
multimodal social semiotics examines how words, images and sound work together. Laclau and Mouffe’s
discourse theory guides the second stage, linking those observations to demands and collective identities.
Additional analytical strategies are optional and experimental. Researchers revisit the evidence,
record uncertainty and decide which interpretations hold.

- [Public bibliography](sources/README.md)
- [AI26 project plan](https://github.com/TomiToivio/LaclauGPT/blob/main/LaclauGPT_Ideological_Contestation_Over_AI.md) — unpublished, written and edited only by Tomi Toivio.
- [Four-manuscript publication plan](docs/PUBLICATION_PLAN.md) — scopes and deadlines.
- [Author-led open writing and publication](docs/OPEN_WRITING_AND_PUBLICATION.md) — who writes, how agents propose changes, and how preprints and venues are decided.
- [Theory and methodology](https://github.com/TomiToivio/LaclauGPT/blob/main/THEORY.md) — Ernesto Laclau and Chantal Mouffe, supported by computational social science.
- [Public bibliography](sources/BIBLIOGRAPHY.md) — metadata and DOIs only; the reading notes are private.
- [Roadmap](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/ROADMAP.md).

The [public demo](https://laclaugpt.site/) is the AI26 dashboard reading an approved, disclosure-reviewed
extract: AI26 records only, an explicit field allowlist, no EP24, no row-level research data and no private
operational fields. It is a demonstration of the visualization layer, not a data release, and publishing it
does not authorise an AI26 dataset deposit. See [data publication policy](docs/DATA_PUBLICATION_POLICY.md).

Software evolves continuously on `main`; historical phase labels are archival, not milestones. Model outputs are provisional evidence-linked interpretations for human review, not autonomous scientific conclusions. Keep research data, credentials and private operational configuration outside public Git.

## Citation

Palonen, M. E. E., Alekseev, A., Toivio, T., Koljonen, J., Carrilho, K., & Agarwal, V. (2026). Studying the 2024 European Elections through Short Videos: An AC/DT Approach. *Anali Hrvatskog politološkog društva*, 23(1). [https://doi.org/10.20901/an.23.06](https://doi.org/10.20901/an.23.06).

See [CITATION.cff](CITATION.cff) for machine-readable citation metadata and software version. The published article is distinct from the current unpublished manuscript.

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

## Documentation

- [Shared project description](docs/PROJECT_DESCRIPTION.md) · [Repository roles and handoff](docs/REPOSITORY_ROLES.md)
- [Research-data lifecycle](docs/DATA_LIFECYCLE.md) · [Data publication policy](docs/DATA_PUBLICATION_POLICY.md)
- [Public examples and schemas](docs/SCHEMA_EXAMPLES.md) — with the RDF, MongoDB, FalkorDB and Pydantic specifications they follow
- [Author-led open writing and publication](docs/OPEN_WRITING_AND_PUBLICATION.md) · [Public bibliography](sources/BIBLIOGRAPHY.md)
- [Full-system installation](docs/installation/FULL_SYSTEM.md)
- [Architecture](docs/architecture/MODULAR_ARCHITECTURE.md) · [Plugin architecture](docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md)
- [AI26 execution architecture](docs/AI26_EXECUTION_ARCHITECTURE.md) · [Deployment profiles](docs/DEPLOYMENT_PROFILES.md)
- [Runtime data](docs/RUNTIME_DATA.md) · [Canonical data contract](docs/CANONICAL_DATA_CONTRACT.md)
- [Artifact locations](docs/ARTIFACT_LOCATIONS.md) — where datasets, codebooks, knowledge, sources, settings and entity rules live, and what may never be tracked
- [Historical research](docs/LEGACY_RESEARCH.md) · [Research archive](research/README.md)
- [Code and Markdown inventory](docs/CODE_AND_MARKDOWN_INVENTORY.md) — tracked files, sizes, largest functions and the triage state of the hub documents
- [Python pipeline walkthrough](docs/PYTHON_PIPELINE_WALKTHROUGH.md) — the hub scripts and a runnable synthetic record fixture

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

## Branch model: main is the development branch until a stable version (2026-12-11)

- **`main` is the up-to-date development and integration branch.** There is no separate integration branch: reviewed pull requests land on `main`, and `main` is the state every agent reads before starting work.
- **`main` becomes stable only when Tomi declares a stable version.** Until then `main` is development; production and reproducible research use a pinned, validated commit or release. Do not treat current `main` as a stable release, and do not deploy it automatically.
- **Development branches are named after the issue: `issue-<n>`** (for example `issue-177`), cut from current `main` with one reviewed pull request against `main`. Do not invent another naming scheme for ordinary work, and do not open a second branch for an issue that already has one — work that needs its own branch needs its own issue.
- **All agents working an issue collaborate in that same `issue-<n>` branch.** Fetch it before your first commit, continue on it instead of creating a parallel branch, and push early; check the issue comments before starting and before pushing, say which files you are touching, and pull before you push. Two branches for one issue are two half-answers the reviewer has to join by hand.
- **`develop` and `development` are retired.** Their history is preserved; they are not advanced, synchronized, branched from or merged into, and no pull request targets them.
- **`stable` is reserved** for a version Tomi explicitly declares after validation. It is a decision, not a rename of `main`.
- Agents must not commit directly to `main`, merge their own PRs without human review, or force-push shared branches. Run the existing quality gates and relevant integration tests before requesting review.
- Historical `phase-*`, `feature/*` and legacy branches are archival: read them for history, never develop on them. Manuscript ownership and all privacy, provenance and TOMI-LOCKED rules remain unchanged.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
