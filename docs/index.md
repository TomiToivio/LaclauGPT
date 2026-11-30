---
layout: default
title: LaclauGPT
description: Open research framework for LLM-assisted computational discourse analysis.
---

# LaclauGPT

**LLM-assisted computational discourse analysis for social and political research.**

LaclauGPT is an open social-science research framework for studying large textual and multimodal corpora with computational methods and LLM assistance. It keeps interpretation traceable to source evidence, uncertainty, provenance, and human researcher review.

## One paper, continuous software

The project has **one paper draft**, [`PAPER_DRAFT.md`](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md), written by Tomi Toivio. It is being rewritten and is expected to combine what earlier plans called Phases 1–3. **The four-phase division of the papers is retired:** there is no "next phase" to advance to.

Collection, Analysis and Visualization remain continuously maintained modules. Current priorities are sustained empirical AI26 collection, analysis, visualization, validation and incremental improvement.

## Research status

> **The paper.** [`PAPER_DRAFT.md`](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md) is Tomi Toivio's **latest draft and the only current version of the paper** — read-only for agents. It has not been published or peer reviewed, it is being rewritten, and its arguments, methods, scope and wording may change.

## About and authorship

LaclauGPT has been under development by [Tomi Toivio](https://github.com/TomiToivio) since **2023**.

Contact: [tomi.toivio@helsinki.fi](mailto:tomi.toivio@helsinki.fi) · [GitHub profile](https://github.com/TomiToivio)

The project was originally created for the **EP24 research project** in connection with the [Helsinki Hub on Emotions, Populism and Polarisation (HEPP)](https://www.helsinki.fi/en/researchgroups/emotions-populism-and-polarisation) and the [Helsinki Institute for Social Sciences and Humanities (HSSH)](https://www.helsinki.fi/en/helsinki-institute-social-sciences-and-humanities). The current version is guided primarily by the **AI26 research project**, while also supporting other research projects and methodological development.

## Project background and funding

LaclauGPT grew out of research-software work at the **[Helsinki Hub on Emotions, Populism and Polarisation (HEPPsinki)](https://www.helsinki.fi/en/researchgroups/emotions-populism-and-polarisation), University of Helsinki**, and has been developed in connection with the **CO3**, **PLEDGE**, and **ENDURE** research projects.

<p align="center">
  <a href="https://www.co3socialcontract.eu/"><img src="https://www.co3socialcontract.eu/favicon.ico" width="88" height="88" alt="CO3 project logo"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.pledgeproject.eu/"><img src="https://www.pledgeproject.eu/wp-content/uploads/2024/04/Pledge-Logo.png" height="88" alt="PLEDGE project logo"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.endure-project.org/"><img src="https://www.endure-project.org/_inhaltselemente/logo-kurz.png?width=500" height="88" alt="ENDURE project logo"></a>
</p>

<p align="center">
  <a href="https://european-union.europa.eu/principles-countries-history/symbols/european-flag_en"><img src="https://www.pledgeproject.eu/wp-content/uploads/2024/04/co-funded-by-european-union.png" height="64" alt="European Union flag and funding acknowledgement"></a>
</p>

- **[CO3](https://www.co3socialcontract.eu/)** — Continuous Construction of Resilient Social Contracts Through Societal Transformations.
- **[PLEDGE](https://www.pledgeproject.eu/)** — Politics of Grievance and Democratic Governance.
- **[ENDURE](https://www.endure-project.org/)** — Inequalities, Community Resilience and New Governance Modalities in a Post-Pandemic World.

**Funding.** CO3 and PLEDGE have been funded in the **Horizon Europe framework of the European Union (2024–27)**. ENDURE was a **Trans-Atlantic Platform funded consortium**; the work at the **University of Helsinki was funded by the Research Council of Finland (2022–25)**.

## Active project

The current LaclauGPT architecture consists of **four active repositories**:

| Repository | Role |
| --- | --- |
| [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) | **Project hub:** scientific paper, theory, architecture, shared contracts, roadmap, and complete-system documentation |
| [LaclauGPT Data Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection) | **Collect:** acquisition, capture, normalization, provenance, scheduling, and storage adapters |
| [LaclauGPT Data Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis) | **Analyze:** NLP, embeddings, LLM-assisted discourse analysis, statistics, uncertainty, and evidence-linked analytical proposals |
| [LaclauGPT Data Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization) | **Visualize and review:** dashboards, timelines, maps, graphs, corpus exploration, and human researcher review |

The research pipeline is:

```text
Data Collection → Data Analysis → Data Visualization
                       ↑
                 LaclauGPT hub
          theory · paper · contracts
```

## Research

The current flagship research programme is **LaclauGPT: Ideological contestation over AI**. The framework is grounded in discourse theory associated with Ernesto Laclau and Chantal Mouffe and is designed for human-in-the-loop computational social-science research.

- [Paper draft]({{ '/PAPER_DRAFT.html' | relative_url }})
- [Theory and methodology]({{ '/THEORY.html' | relative_url }})
- [Roadmap](ROADMAP.md)
- [Canonical data contract](CANONICAL_DATA_CONTRACT.md)
- [AI26 execution architecture](AI26_EXECUTION_ARCHITECTURE.md)
- [Plugin platform architecture](architecture/PLUGIN_PLATFORM_ARCHITECTURE.md)

## Historical research archive

Two earlier repositories are preserved as **historical research artifacts**. They document the lineage of LaclauGPT but are **not part of the current software architecture**.

| Repository | Historical role |
| --- | --- |
| [LaclauGPT Multimodal Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) | Legacy EP2024 multimodal analysis pipeline and research documentation |
| [LaclauGPT TikTok Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) | Legacy EP2024 TikTok collection tooling and research documentation |

For current development, start with the four repositories in **Active project** above.

## Research-use boundary

> **Human-in-the-loop academic research only.** Machine-generated interpretations are preliminary analytical proposals. Source evidence and interpretations must be verified by a human researcher before they are reported or cited as research conclusions.

## Source code

All active public development is organized under the [LaclauGPT GitHub project](https://github.com/TomiToivio/LaclauGPT).
