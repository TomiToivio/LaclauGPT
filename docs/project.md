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

## Optional experimental projects

These two associated projects are highly experimental, entirely optional and separate from the scientific and academic LaclauGPT framework. Neither is required to install, operate, validate or reproduce the core pipeline.

- [Panpsychic Cyborg Multitude (PCM)](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude) — experimental distributed agent coordination framework.
- [NoöPunk](https://github.com/TomiToivio/NooPunk) — experimental agent-based social simulation framework.

Experimental outputs are not empirical findings of the core research programme.

## Start here

- [Multi-project architecture](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/architecture/MULTI_PROJECT_RESEARCH.md)
- [Canonical data contract](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/CANONICAL_DATA_CONTRACT.md)
- [Full-system installation](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/installation/FULL_SYSTEM.md)
- [Deployment profiles](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/DEPLOYMENT_PROFILES.md)
- [Roadmap](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/ROADMAP.md)

Continuous software development on `main`; no publication phases.
