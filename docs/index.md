---
layout: default
title: LaclauGPT
description: Open research infrastructure for computational discourse analysis.
---

<section class="hero">
<div class="kicker">SOCIAL DATA SCIENCE / DISCOURSE THEORY / OPEN RESEARCH</div>
<h1>LACLAU<span>GPT</span></h1>
<p class="tagline">One pipeline. Many research projects.</p>
<p class="lede">Open-source AC/DT (Anarcho-Computational/Discourse-Theoretical) research data collection, analysis and visualization. Originally created by Tomi Toivio in HEPP for EP24. Human interpretation remains at the centre.</p>
<div class="actions"><a class="button primary" href="{{ '/research/' | relative_url }}">Research &amp; citation</a><a class="button" href="{{ '/project/' | relative_url }}">Explore the pipeline</a><a class="button" href="https://github.com/TomiToivio/LaclauGPT">GitHub ↗</a><a class="button" href="https://doi.org/10.5281/zenodo.24714838">Zenodo DOI ↗</a><a class="button" href="https://hrcak.srce.hr/352155">Published study ↗</a></div>
<p><a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/ACDT_RESEARCH_STEWARDSHIP.md">Methodology and data stewardship</a> · <a href="https://laclaugpt.site/">Public demo</a> (approved public material only; no EP24 data).</p>
<div class="signal" aria-hidden="true"><span>DA</span></div>
</section>
<section class="section">
<div class="kicker">01 / CURRENT PROJECT REPOSITORIES</div>
<h2>Distributed research infrastructure</h2>
<p>LaclauGPT is a distributed research infrastructure. Its components have different deployment requirements: collection needs a desktop environment for browser-based acquisition, large-scale textual and multimodal analysis requires supercomputing or substantial GPU resources, and visualization needs a web server to make results accessible to researchers. Separate repositories allow each component to be developed and deployed on suitable infrastructure while interoperating through shared data contracts. Co-located deployments are also possible when resources permit.</p>
<div class="cards">
<article><span>SCIENTIFIC HUB</span><h3>LaclauGPT</h3><p>Theory, methodology, manuscript and shared data contracts.</p><a href="https://github.com/TomiToivio/LaclauGPT#readme">README ↗</a></article>
<article><span>01 / COLLECTION · DESKTOP</span><h3>Data Collection</h3><p>Pair post-API collection with digital ethnography. Preserve the source and context of each observation.</p><a href="https://github.com/TomiToivio/LaclauGPT-Data-Collection#readme">README ↗</a></article>
<article><span>02 / ANALYSIS · GPU / HPC</span><h3>Data Analysis</h3><p>Study how speech, images and sound work together, then trace how they connect political demands.</p><a href="https://github.com/TomiToivio/LaclauGPT-Data-Analysis#readme">README ↗</a></article>
<article><span>03 / VISUALIZATION · WEB SERVER</span><h3>Data Visualization</h3><p>Compare provisional annotations with the evidence. Researchers decide which interpretations hold.</p><a href="https://github.com/TomiToivio/LaclauGPT-Data-Visualization#readme">README ↗</a></article>
</div>
<p>Collection → Analysis → Visualization · <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/CANONICAL_DATA_CONTRACT.md">Shared canonical data contract</a>.</p>
</section>
<section class="section">
<div class="kicker">02 / RESEARCH STATUS</div>
<h2>One architecture. Distinct studies.</h2>
<h3>AI26 — Global first-order observation, local second-order observation.</h3>
<p>AI26 observes global paradigm shifts and how Finnish society and politics observe, interpret and respond to them. Over time, discourse trends can be compared with mainstream news, opinion polls and socioeconomic indicators to contextualize discursive change without assuming causation.</p>
<div class="cards">
<article><span class="active">ACTIVE</span><h3>AI26</h3><p>Ideological contestation over AI. The current operational research programme.</p></article>
<article><span>PLANNED · DISABLED</span><h3>FI27</h3><p>Finnish parliamentary election discourse. Not yet activated.</p></article>
<article><span>HISTORICAL</span><h3>EP24</h3><p>European Parliament elections and the methodological origins of LaclauGPT. Restricted data stay separate.</p></article>
</div>
<p>Multi-project support is an approved architecture being implemented incrementally, not a claim that every study is live. <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/architecture/MULTI_PROJECT_RESEARCH.md">Read the architecture ↗</a></p>
</section>
<section class="section">
<div class="kicker">03 / PUBLIC DEMO</div>
<h2>Explore the read-only dashboard</h2>
<p><a href="https://laclaugpt.site/">laclaugpt.site</a> runs the AI26 dashboard on a disclosure-reviewed demo extract. Try a filter and compare the network with the available evidence in the records view. A connection is a prompt for investigation. The demo does not publish the research dataset.</p>
<div class="cards">
<article><span>DATASET SCOPE</span><h3>AI26 only</h3><p>AI26 records from the approved platforms and window, reduced to an explicit field allowlist: source URL, timestamps and the analysis fields the views draw. EP24 is refused rather than filtered, and no other study enters the bundle.</p></article>
<article><span>WHAT IS HELD BACK</span><h3>Everything else</h3><p>Raw payloads, media references, native ids, review state, provenance internals and all row-level research data stay in controlled storage. Captions, quotations and small groups were reviewed for re-identification before release.</p></article>
<article><span>WHAT IT PROVES</span><h3>The pipeline, end to end</h3><p>That a synthetic or approved record can be traced from collection through annotation to a rendered view using the documented schemas. <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/SCHEMA_EXAMPLES.md">Follow the trace ↗</a></p></article>
</div>
<p>Publishing a demo does not authorise an AI26 dataset deposit. The boundary is stated in the <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/DATA_PUBLICATION_POLICY.md">data publication policy</a> and the <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/DATA_LIFECYCLE.md">research-data lifecycle</a>.</p>
</section>
<section class="section">
<div class="kicker">04 / HOW THIS PROJECT KNOWS WHAT IT KNOWS</div>
<h2>AC/DT is an interpretive practice</h2>
<p>LaclauGPT is an open-source AC/DT (Anarcho-Computational/Discourse-Theoretical) pipeline for collecting, analysing and visualising research data. <a href="https://orcid.org/0000-0002-1335-0478">Tomi Toivio</a> created it in <a href="https://www.helsinki.fi/en/conferences/emotions-populism-and-polarised-politics-media-and-culture">HEPP at the University of Helsinki</a> for the 2024 European Parliament election study (EP24). It brings social science and social data science together through multimodality, Laclau and Mouffe’s discourse theory, and large language models.</p>
<p>Credit the collective research design separately from software authorship. <a href="https://doi.org/10.20901/an.23.06">Palonen et al.</a> describe AC/DT as an interpretive practice: drawing on Feyerabend, researchers choose and revise methods as the material and research question demand. In EP24, researchers observed what curated feeds showed during a common collection period, kept field notes and used computational annotation to revisit the videos. A feed observation, an LLM annotation and a researcher’s interpretation each have a different evidential status, and the documentation preserves that distinction.</p>
<p>The paper credits researchers from <a href="https://www.co3socialcontract.eu/">CO3</a>, <a href="https://www.pledgeproject.eu/">PLEDGE</a>, <a href="https://mores-horizon.eu/about">MORES</a> and <a href="https://www.endure-project.org/project/index.html">ENDURE</a>; see <a href="https://hrcak.srce.hr/file/508014">Palonen et al., pp. 168–171</a>. The canonical text and the credit rules are in <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/PROJECT_DESCRIPTION.md">the shared project description</a>, and the repository roles and handoff in <a href="https://github.com/TomiToivio/LaclauGPT/blob/main/docs/REPOSITORY_ROLES.md">repository roles</a>.</p>
</section>

## Legacy repositories — EP24

The following repositories contain the original 2024 European Parliament election (EP24) implementation. They are retained for historical reference and reproducibility, rather than forming part of the current modular pipeline.

- [LaclauGPT-Multimodal-Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) — original multimodal analysis pipeline.
- [LaclauGPT-TikTok-Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) — original TikTok data collection tooling.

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

[Current unpublished manuscript](https://github.com/TomiToivio/LaclauGPT/blob/main/LaclauGPT_Ideological_Contestation_Over_AI.md) · [Theory and methodology](https://github.com/TomiToivio/LaclauGPT/blob/main/THEORY.md) · [Citation metadata](https://github.com/TomiToivio/LaclauGPT/blob/main/CITATION.cff)

Tomi Toivio’s draft proposes a study of competing interpretations of AI across elite, parliamentary and grassroots discourse. The published paper above examines election videos.

[HEPP seminar slides, 21 December 2026 (PowerPoint)](https://github.com/TomiToivio/LaclauGPT/raw/refs/heads/main/presentations/HEPP-2026-12-21-LaclauGPT.pptx) · [How the analysis works]({{ '/project/' | relative_url }})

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

See the [four-manuscript publication plan](PUBLICATION_PLAN.md) for all drafts and deadlines.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
