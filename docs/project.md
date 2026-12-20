---
layout: default
title: Project
description: Architecture and research projects.
permalink: /project/
---

<div class="kicker">SYSTEM / ARCHITECTURE</div>

# One pipeline, many projects

LaclauGPT is a generic social data science pipeline, with independent research configurations and shared canonical evidence. A record may be relevant to more than one study. Study membership is not ideology or access authorization.

| Study | Status |
| --- | --- |
| AI26 — ideological contestation over AI | Active |
| FI27 — Finnish parliamentary elections | Planned, disabled |
| EP24 — European Parliament elections | Historical methodological case |

The multi-project architecture is being implemented incrementally. Existing AI26 operation and restricted data boundaries remain unchanged.

## From a video to an interpretation

Imagine a clip that pairs the words “AI saves time” with an empty office and a ticking clock.

1. **Collection.** Combine post-API collection with digital ethnography. Retain the source and record how the clip appeared in a feed.
2. **Analysis.** Technical preprocessing prepares the material. Multimodal social semiotics examines the tension between the promise and the images. Laclau and Mouffe’s discourse theory guides the next question. Whose demand does “saving time” express, and whose work might disappear?
3. **Visualization and review.** Compare candidate readings with the clip and field notes. Record uncertainty and let researchers make the final interpretation.

Additional analytical strategies are optional experiments. In the [read-only demo](https://laclaugpt.site/), visitors can explore the available views. Editing research records or changing settings requires an authorised workspace.

[Research, citation and seminar slides]({{ '/research/' | relative_url }})

## Current project repositories

LaclauGPT is a distributed research infrastructure. Its components have different deployment requirements: collection needs a desktop environment for browser-based acquisition, large-scale textual and multimodal analysis requires supercomputing or substantial GPU resources, and visualization needs a web server to make results accessible to researchers. Separate repositories allow each component to be developed and deployed on suitable infrastructure while interoperating through shared data contracts. Co-located deployments are also possible when resources permit.

| Repository | Responsibility | Typical deployment |
| --- | --- | --- |
| [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) | Scientific hub, theory, manuscript and shared contracts | Researcher workspace |
| [LaclauGPT-Data-Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection) | Source acquisition, normalization and provenance | Desktop workstation with browser access |
| [LaclauGPT-Data-Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis) | Evidence-linked LLM-assisted discourse analysis | Supercomputer or GPU-equipped compute server |
| [LaclauGPT-Data-Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization) | Dashboards, exploration and human review | Web server |

`Collection → Analysis → Visualization` · Shared [canonical data contract](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/CANONICAL_DATA_CONTRACT.md).

## Legacy repositories — EP24

The following repositories contain the original 2024 European Parliament election (EP24) implementation. They are retained for historical reference and reproducibility, rather than forming part of the current modular pipeline.

- [LaclauGPT-Multimodal-Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) — original multimodal analysis pipeline.
- [LaclauGPT-TikTok-Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) — original TikTok data collection tooling.

## Start here

- [Multi-project architecture](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/architecture/MULTI_PROJECT_RESEARCH.md)
- [Canonical data contract](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/CANONICAL_DATA_CONTRACT.md)
- [Full-system installation](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/installation/FULL_SYSTEM.md)
- [Deployment profiles](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/DEPLOYMENT_PROFILES.md)
- [Roadmap](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/ROADMAP.md)

Continuous software development on `main`; no publication phases.
