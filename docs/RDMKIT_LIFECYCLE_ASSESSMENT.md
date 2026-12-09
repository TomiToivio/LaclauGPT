---
document: docs/RDMKIT_LIFECYCLE_ASSESSMENT.md
status: assessment
source: https://rdmkit.elixir-europe.org/data_life_cycle
accessed: 2026-12-09
owner: Tomi Toivio
---

# RDMkit data-lifecycle assessment

This document adds ELIXIR RDMkit's **Data life cycle** to the project's method sources, states what it says,
checks the tools it implies, and estimates how well LaclauGPT is doing against it. It also records Tomi's
proposed extensions: public scholarship as part of Sharing, an iterative Plan, a public/private dashboard
split, a processing/analysis distinction, a genuinely human-in-the-loop analysis loop, and external
qualitative-analysis tools.

The source is living documentation, not a peer-reviewed paper. It is cited by URL and access date; it is
not empirical evidence and it cannot settle social-science ethics by itself.

## 1. What RDMkit requires

RDMkit treats data as “any information or materials that are collected, observed, generated, or used during
the research process” and organises research-data management as a cycle. The stages overlap; a project may
enter at different points.

| Stage | Requirement |
|---|---|
| **Plan** | Define the strategy before collection, normally in a Data Management Plan (DMP). The DMP is a **living document**, updated when infrastructures, software or collaborations change. Identify standards, roles, costs, risks, funder requirements and support. |
| **Collect** | Record provenance, ensure quality, define the collection plan and permissions/consent, and choose formats, volume, metadata standards and a repository. |
| **Process** | Convert to a usable format, check quality, remove bad data, harmonise formats/ontologies and document every transformation. Processing produces a clean dataset and a reproducible record of what was done. |
| **Analyse** | Explore the data and generate knowledge; the workflow is iterative. Document software versions, parameters and the computing environment. Manual manipulation complicates reproducibility. |
| **Preserve** | Preservation is more than storage or backup: it ensures integrity, accessibility and usability over time, including format migration and metadata. Preserve what policy, law, uniqueness or reuse value justifies. |
| **Share** | Make data known to others. Sharing does **not** mean open data: access may be open, registered, controlled or closed. “As open as possible, as closed as necessary”; publish metadata even when data are restricted; check rights, ethics, licences and funder rules. |
| **Reuse** | Check licence, metadata, quality, ethical provenance and version; cite data with a persistent identifier. |

Two distinctions do most of the work for LaclauGPT:

- **Sharing is not the same as open data, and data sharing is not the same as publishing a paper.**
- **Preservation is not the same as backup.**

## 2. How well LaclauGPT is doing

The score is a judgement against the RDMkit requirement, not a measured audit. Scale: 0 absent, 1 ad hoc,
2 partial, 3 operational with gaps, 4 operational and evidenced.

| Stage | Score | Evidence in the current project | Main gap |
|---|---|---|---|
| **Plan** | **2 / 4** | `docs/DATA_LIFECYCLE.md`, `DATA_PUBLICATION_POLICY.md`, `CANONICAL_DATA_CONTRACT.md`, arena contracts and the research-practice policy exist. | No single living DMP; theory and method revisions are not versioned as a plan; costs, roles, retention and review dates are scattered. |
| **Collect** | **3 / 4** | Collectors, provenance fields, canonical records and source contracts are implemented; collection is documented and monitored. | Coverage, platform terms, local-language gaps and retention decisions remain uneven; collection stopped before the Finnish pilot was validated. |
| **Process** | **3 / 4** | Stage 1 multimodality, preprocessing, ASR/OCR/frames, evidence checks and canonical postprocessing exist. | Stage 1 is not complete across media; processing and analysis are still described as one “Analysis” repository in places; manual transformation is not fully logged. |
| **Analyse** | **3 / 4** | Stage 2 discourse coding, evidence-linked proposals, uncertainty and abstention rules exist. | Human review is record-level and sits in a separate review store; it does not yet feed the next analysis cycle. |
| **Preserve** | **2 / 4** | Backup sets, hash verification, Zenodo releases and public code are preserved. | Backup is not a preservation plan: no format migration, no named long-term repository for restricted data, and Allas quota has blocked off-site deposit. |
| **Share** | **2 / 4** | Public code, papers, documentation and a read-only public dashboard exist. | Public scholarship and participation are not planned as a Share activity; data are correctly restricted, but the public surface is mostly one-way presentation. |
| **Reuse** | **3 / 4** | Open code, contracts, schemas, prompts and synthetic examples support reuse. | Restricted data reuse is limited to a future governance route; licences and metadata records are not yet consistently published. |

**Overall estimate: 18 / 28, or about 2.6 / 4 — “operational, uneven”.** The project is strongest where
RDMkit meets software engineering (collection provenance, processing, code reuse) and weakest where it
requires an institutional research-data plan, preservation, and public scholarship.

## 3. What Tomi's proposals change

### 3.1 Sharing includes public discourse and participation

RDMkit's Sharing stage is about data. Tomi's point is normative and belongs beside it, not inside it:
social scientists have a duty to participate in public discourse and politics. Sharing should therefore
cover:

- papers, data, source code and metadata;
- public-facing explanation: blog posts, briefings, public talks, teaching, media contributions;
- participation in the public controversy being studied, with a clear boundary between research evidence
  and the researcher's political voice.

The public dashboard is one Share channel, not the whole of Sharing. A read-only dashboard **is** sharing;
an editing interface is not: it is Analysis, Collecting or Planning depending on what it edits.

### 3.2 Plan is iterative

The DMP should be a living document. Theory and method choices should have versions, decision records and
review dates, so that a change in the coding scheme or the sampling frame is visible as a planned revision,
not an unrecorded drift. This connects RDMkit's Plan to the project's existing ADR/contract culture.

### 3.3 Public and private dashboards are different lifecycle surfaces

| Surface | Lifecycle role | Allowed functions |
|---|---|---|
| **Public dashboard** | Share | Read-only approved aggregates, source links where lawful, methodology, provenance, uncertainty, download of public artifacts. No editing, no row-level personal data. |
| **Private research workbench** | Plan + Collect + Process + Analyse + Preserve | Collection status, processing runs, analysis settings, human review, corrections, reruns, preservation checks and audit trail. |

A private dashboard can cover the whole cycle; a public dashboard should not. The current visualization
repository already separates a public demo (`Explore`, `Networks`, `Records`) from a private review surface,
which is the right direction. The missing piece is an explicit lifecycle contract, not another UI.

### 3.4 Stage 1 is Processing; Stage 2 is Analysis

This is the correct reading of RDMkit and of the current pipeline:

- **Stage 1 — Multimodality** converts source material into analysable evidence: transcripts, OCR, frames,
  descriptions, alignment and provenance. That is processing.
- **Stage 2 — Discourse Theory** interprets the processed evidence: articulation, demands, nodal points,
  signifiers, subjects and frontiers. That is analysis.
- **Stage 3 — Analytical Strategies** is optional analysis, not a third data-processing stage.

The documentation and dashboard labels should say this consistently. The repository name
`Data-Analysis` can remain; the internal lifecycle role should be explicit.

### 3.5 Human-in-the-loop must be a loop, not a comment box

The current review store records status, notes, corrections, flags and rerun requests. That is a good
audit record, but it is not yet a learning loop. A real loop needs:

1. a researcher can change analysis settings and re-run a step;
2. a researcher can add a manual coding or interpretation as a first-class object, with evidence span,
   reviewer, timestamp and confidence;
3. every LLM/analysis step reads the current approved knowledge base and codebook version;
4. reviewed decisions are written back as **new versions**, never overwriting the machine proposal;
5. the next run records which knowledge-base version it used, so improvement or drift is measurable.

“Improve the knowledge base” must not mean silent self-training on model output. Human-approved decisions
are the only legitimate feedback signal; unreviewed model text must never become training data or “evidence”.

### 3.6 External tools should exchange files, not write the live database

Jupyter, RStudio and Marimo are analysis environments, not sources of truth. Atlas.ti is a qualitative
analysis environment with a campus licence at the University of Helsinki and QDPX/REFI-QDA exchange.

The safe pattern is:

```text
canonical store -> read-only export (CSV / JSON / QDPX) -> external tool
external tool -> reviewed annotation file -> import adapter -> review event / new version
```

Direct writes from a notebook or Atlas.ti into the live database would bypass validation, provenance and
the human-review boundary. A notebook may query a read replica; an import adapter must validate the schema
and record the tool, version, file hash and researcher.

## 4. Tool check

| Tool | Status on 9 December 2026 | Consequence |
|---|---|---|
| **RDMkit** | Public, live, reachable; overview and all stage pages read. | Usable as a practice standard; cite with access date, not as peer-reviewed evidence. |
| **ATLAS.ti** | University of Helsinki campus licence confirmed by the IT Helpdesk; it covers university and home computers. The download centre is SSO-gated, so the listing was not independently opened from this host. Cloud/AI features transfer data outside the EU (US); personal data requires informing subjects and assessing the transfer, and Secret material must use the no-cloud/no-AI mode in Umpio. QDPX export/import exists but is a lowest-common-denominator format that loses product-specific features. | Feasible for human coding with an import/export adapter, an explicit data-transfer review and a licence check for the specific user. Do not send EP24 or confidential AI26 material to the cloud/AI features. |
| **Jupyter** | Not installed on NooPunk (`jupyter` absent). | Install in an isolated environment; use for exploratory analysis, not production writes. |
| **RStudio / R** | Not installed on NooPunk (`R`, `Rscript`, `rstudio` absent). | Install only when an R analysis is actually needed; the project already keeps optional R scripts separate. |
| **Marimo** | Not installed (`marimo` module absent); open-source, Git-friendly Python notebooks, Apache-2.0. | Good fit for reproducible, reviewable notebooks; still needs the same export/import boundary. |
| **Current public dashboard** | Read-only `Explore`, `Networks`, `Records`; public demo allowlist. | Correct Share surface; add methodology/provenance and public-scholarship links, not editing. |
| **Current private review** | SQLite/Mongo review store; record-level status, notes, corrections, rerun flags. | Good audit seed; needs versioned write-back and a knowledge-base contract. |

## 5. What would raise the score

| Change | Stage | Minimum evidence |
|---|---|---|
| Write one living DMP with owners, retention, costs and review dates. | Plan | A versioned `DMP.md` with a review cadence and decisions log. |
| Rename the lifecycle roles in docs/UI: Stage 1 = Processing, Stage 2 = Analysis. | Process / Analyse | One contract and consistent labels in Data-Analysis and Visualization. |
| Add a versioned review-event model and knowledge-base version stamp. | Analyse | A reviewed decision changes the next run's recorded knowledge-base version. |
| Add a manual-annotation import adapter (CSV/JSON/QDPX). | Analyse / Reuse | A file exported from an external tool round-trips through validation without direct DB writes. |
| Publish a public methodology/provenance page alongside the dashboard. | Share | A read-only page stating sampling, denominators, uncertainty and restrictions. |
| Add a public-scholarship plan (briefings, talks, teaching, media) with the same evidence boundary. | Share | A dated plan and at least one published public output. |
| Move from backup to preservation: format policy, named repository, restoration drill. | Preserve | A preservation record and a successful restore test. |
| Publish licence/metadata records for restricted datasets. | Share / Reuse | Metadata records with access route and retention, no row-level data. |

## 6. Sources and limits

- ELIXIR RDMkit, “Data life cycle”, <https://rdmkit.elixir-europe.org/data_life_cycle>, accessed
  9 December 2026. The overview and the Plan, Collect, Process, Analyse, Preserve, Share and Reuse pages
  were read.
- University of Helsinki IT Helpdesk, “Atlas.ti licence activation”,
  <https://helpdesk.it.helsinki.fi/en/instructions/computer-and-printing/software/atlasti-licence-activation>,
  and “ATLAS.ti's cloud and AI features available for University staff and students from 14 August 2025”,
  <https://helpdesk.it.helsinki.fi/en/news/atlastis-cloud-and-ai-features-available-university-staff-and-students-14-august-2025>.
- ATLAS.ti manual, “QDPX — Universal Data & Project Exchange”,
  <https://manuals.atlasti.com/Win/en/manual/Export/ExportQDPXUniversalDataExchange.html>; the manual notes
  that QDPX is a lowest-common-denominator format.
- Marimo project documentation, <https://marimo.io/> and <https://docs.marimo.io/>.
- Jupyter, <https://jupyter.org/>; RStudio/Posit, <https://posit.co/products/open-source/rstudio/>.

RDMkit is life-science-oriented and does not settle platform ethics, GDPR special-category inference or
EP24 confidentiality. The ATLAS.ti campus licence does not make its cloud/AI processing GDPR-safe for
personal data; the Helpdesk page explicitly records transfer outside the EU and requires subject information
and risk assessment. It does not require open data, and it cannot be used to justify publishing restricted
material. The scores are a project-internal estimate, not an external audit.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
