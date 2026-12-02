---
layout: default
title: LaclauGPT
description: Open research infrastructure for computational discourse analysis.
---

<section class="hero">
<div class="kicker">SOCIAL DATA SCIENCE / DISCOURSE THEORY / OPEN RESEARCH</div>
<h1>LACLAU<span>GPT</span></h1>
<p class="tagline">One pipeline. Many research projects.</p>
<p class="lede">Computational discourse analysis of textual and multimodal corpora, grounded in Ernesto Laclau’s discourse theory. Human interpretation remains at the centre.</p>
<div class="actions"><a class="button primary" href="{{ '/research/' | relative_url }}">Research &amp; citation</a><a class="button" href="{{ '/project/' | relative_url }}">Explore the pipeline</a><a class="button" href="https://github.com/TomiToivio/LaclauGPT">GitHub ↗</a><a class="button" href="https://doi.org/10.5281/zenodo.24714838">Zenodo DOI ↗</a><a class="button" href="https://hrcak.srce.hr/352155">Open access paper ↗</a></div>
<div class="signal" aria-hidden="true"><span>DA</span></div>
</section>
<section class="section">
<div class="kicker">01 / CURRENT PROJECT REPOSITORIES</div>
<h2>Distributed research infrastructure</h2>
<p>LaclauGPT is a distributed research infrastructure. Its components have different deployment requirements: collection needs a desktop environment for browser-based acquisition, large-scale textual and multimodal analysis requires supercomputing or substantial GPU resources, and visualization needs a web server to make results accessible to researchers. Separate repositories allow each component to be developed and deployed on suitable infrastructure while interoperating through shared data contracts. Co-located deployments are also possible when resources permit.</p>
<div class="cards">
<article><span>SCIENTIFIC HUB</span><h3>LaclauGPT</h3><p>Theory, methodology, manuscript and shared data contracts.</p><a href="https://github.com/TomiToivio/LaclauGPT">Repository ↗</a></article>
<article><span>01 / COLLECTION · DESKTOP</span><h3>Data Collection</h3><p>Acquire and normalize source material and retain provenance.</p><a href="https://github.com/TomiToivio/LaclauGPT-Data-Collection">Repository ↗</a></article>
<article><span>02 / ANALYSIS · GPU / HPC</span><h3>Data Analysis</h3><p>Evidence-linked LLM-assisted discourse analysis.</p><a href="https://github.com/TomiToivio/LaclauGPT-Data-Analysis">Repository ↗</a></article>
<article><span>03 / VISUALIZATION · WEB SERVER</span><h3>Data Visualization</h3><p>Research dashboards, networks and human review.</p><a href="https://github.com/TomiToivio/LaclauGPT-Data-Visualization">Repository ↗</a></article>
</div>
<p>Collection → Analysis → Visualization · <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/CANONICAL_DATA_CONTRACT.md">Shared canonical data contract</a>.</p>
</section>
<section class="section">
<div class="kicker">02 / OPTIONAL EXPERIMENTAL SIBLINGS</div>
<h2>Adjacent explorations, not academic dependencies.</h2>
<p><a href="https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude">Panpsychic Cyborg Multitude (PCM)</a> is an optional posthumanist philosophy and distributed human–AI collective-intelligence experiment. <a href="https://github.com/TomiToivio/NooPunk">NoöPunk</a> is an optional, extremely experimental agent-based social simulation with future fiction and RPG layers.</p>
<p>Neither is required to install, run, validate, publish or reproduce the <code>Collection → Analysis → Visualization</code> pipeline. Their outputs are separate from observed research data and are never empirical evidence.</p>
</section>
<section class="section">
<div class="kicker">03 / RESEARCH STATUS</div>
<h2>One architecture. Distinct studies.</h2>
<div class="cards">
<article><span class="active">ACTIVE</span><h3>AI26</h3><p>Ideological contestation over AI. The current operational research programme.</p></article>
<article><span>PLANNED · DISABLED</span><h3>FI27</h3><p>Finnish parliamentary election discourse. Not yet activated.</p></article>
<article><span>HISTORICAL</span><h3>EP24</h3><p>European Parliament elections and the methodological origins of LaclauGPT. Restricted data stay separate.</p></article>
</div>
<p>Multi-project support is an approved architecture being implemented incrementally, not a claim that every study is live. <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/architecture/MULTI_PROJECT_RESEARCH.md">Read the architecture ↗</a></p>
</section>

## Legacy repositories — EP24

The following repositories contain the original 2024 European Parliament election (EP24) implementation. They are retained for historical reference and reproducibility, rather than forming part of the current modular pipeline.

- [LaclauGPT-Multimodal-Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) — original multimodal analysis pipeline.
- [LaclauGPT-TikTok-Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) — original TikTok data collection tooling.

## Optional experimental projects

These two associated projects are highly experimental, entirely optional and separate from the scientific and academic LaclauGPT framework. Neither is required to install, operate, validate or reproduce the core pipeline.

- [Panpsychic Cyborg Multitude (PCM)](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude) — experimental distributed agent coordination framework.
- [NoöPunk](https://github.com/TomiToivio/NooPunk) — experimental agent-based social simulation framework.

Experimental outputs are not empirical findings of the core research programme.


## Cite the software

LaclauGPT is independently citable research software. The four repositories have their own Zenodo archives; cite the exact archived release used in your research. The DOI links below follow the repositories' README badges. Where citation metadata provides a different DOI, it is listed separately.

| Software | Zenodo archive | Additional DOI in citation metadata | Citation file |
| --- | --- | --- | --- |
| [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) | [10.5281/zenodo.24714838](https://doi.org/10.5281/zenodo.24714838) | — | [CITATION.cff](https://github.com/TomiToivio/LaclauGPT/blob/main/CITATION.cff) |
| [Data Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection) | [10.5281/zenodo.24714908](https://doi.org/10.5281/zenodo.24714908) | — | [CITATION.cff](https://github.com/TomiToivio/LaclauGPT-Data-Collection/blob/main/CITATION.cff) |
| [Data Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis) | [10.5281/zenodo.24714992](https://doi.org/10.5281/zenodo.24714992) | [10.5281/zenodo.24714993](https://doi.org/10.5281/zenodo.24714993) | [CITATION.cff](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/CITATION.cff) |
| [Data Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization) | [10.5281/zenodo.24715116](https://doi.org/10.5281/zenodo.24715116) | [10.5281/zenodo.24715117](https://doi.org/10.5281/zenodo.24715117) | [CITATION.cff](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/blob/main/CITATION.cff) |

Software author: [Tomi Toivio · ORCID 0000-0002-1335-0478](https://orcid.org/0000-0002-1335-0478), University of Helsinki. Initial pre-release: v0.1.0.

## Published research and current draft

Palonen, M. E. E., Alekseev, A., Toivio, T., Koljonen, J., Carrilho, K., & Agarwal, V. (2026). Studying the 2024 European Elections through Short Videos: An AC/DT Approach. *Anali Hrvatskog politološkog društva*, 23(1). [DOI: 10.20901/an.23.06](https://doi.org/10.20901/an.23.06).

[![Paper — Open Access](https://img.shields.io/badge/Paper-Open%20Access-orange)](https://hrcak.srce.hr/352155)

[Current unpublished manuscript](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md) · [Theory and methodology](https://github.com/TomiToivio/LaclauGPT/blob/main/THEORY.md) · [Citation metadata](https://github.com/TomiToivio/LaclauGPT/blob/main/CITATION.cff)

The draft is written and edited only by Tomi Toivio. Software evolves continuously; historical phases are archived.

> Model outputs are provisional evidence-linked interpretations, not final scientific findings. Human researcher validation is essential.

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

Developed by [Tomi Toivio](https://orcid.org/0000-0002-1335-0478) since 2023 · [Contact](mailto:tomi.toivio@helsinki.fi) · <a rel="me" href="https://mastodon.social/@toivio">Mastodon</a>.
