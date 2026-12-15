# Repository roles: what each LaclauGPT repository is for

**Status:** canonical inventory ([#244](https://github.com/TomiToivio/LaclauGPT/issues/244)).
**Scope:** the public repositories of the LaclauGPT project family. Private repositories are listed by role
only; their inventory and operational detail stay in `TomiToivio/LaclauGPT-Private`.

A project that has grown to four working repositories and two legacy ones needs a page that answers one
question plainly: *given this task, which repository owns it, and what does it hand to whom?* Without that
page, work gets duplicated in the hub and implementation leaks into documentation. The rule underneath the
table is the ordinary one: **the repository that owns the code owns the change.**

## 1. Role vocabulary

| Role | Meaning | What an agent may assume |
| --- | --- | --- |
| **Active** | Under current development; receives work now. | Changes are welcome through a reviewed PR; CI and the repository's `AGENTS.md` apply. |
| **Supporting** | Not the main line, but maintained when the active pipeline needs it: adapters, one legacy compatibility surface, a documentation artefact. | Fix what the active pipeline depends on; do not start new development here. |
| **Archival** | Kept for reproducibility and provenance. Its code describes how earlier results were produced. | Read it, cite it, run it to reproduce; do not modernise it. No new features. |

## 2. The current working surface

| Repository | Role | Responsibility | Hands to | Canonical document for its boundary |
| --- | --- | --- | --- | --- |
| [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) (this repository) | Active | Scientific methods, theory, open scholarship, public codebooks, schemas, system prompts, RDF/graph profiles, Pydantic output models, cross-module contracts, stewardship of the pipeline as a whole | Shared contracts, codebooks and public-safe examples to all three modules | `docs/CANONICAL_DATA_CONTRACT.md`, `THEORY.md` |
| [LaclauGPT-Data-Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection) | Active | Acquisition under the research protocol, provenance capture, normalisation, canonical record construction | Canonical records to Analysis through the handoff contract | `docs/CANONICAL_DATA_CONTRACT.md` (hub) |
| [LaclauGPT-Data-Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis) | Active | Evidence-linked multimodal description and discourse-theoretical interpretation; records codebook, prompt and schema versions per run | Analysis objects, evidence links and review state to Visualization | `docs/CANONICAL_DATA_CONTRACT.md` (hub), `docs/ACDT_METHOD_CONTRACT.md` |
| [LaclauGPT-Data-Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization) | Active | Research views, dashboards, human review surfaces, the public demo | Rendered views to researchers and the public demo to readers | `docs/CANONICAL_DATA_MODEL.md` (module) |

Two deployment notes follow from this table and are not negotiable in a README rewrite: Collection needs a
desktop session for browser-based acquisition, Analysis needs HPC or GPU capacity, Visualization needs a web
server. A single-machine deployment is possible; a single-repository deployment is not, because the module
boundaries are also the permission boundaries.

## 3. Supporting and archival repositories

| Repository | Role | Why it still exists |
| --- | --- | --- |
| [LaclauGPT-Multimodal-Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) | Archival (paused) | The original EP24 multimodal pipeline, run as batch jobs on CSC Roihu. Active development was paused when Stage 1 social semiotics was consolidated into Data Analysis; the repository remains the record of how the published EP24 results were produced. |
| [LaclauGPT-TikTok-Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) | Archival (unmaintained) | The EP24 TikTok collector, published for research documentation. Platform changes have made it unreliable; Data Collection owns acquisition now. |

Harvest status for both archival repositories — what was ported with per-file provenance, the eleven unported modules and a decision for each, and what remains: [`LEGACY_HARVEST_382.md`](LEGACY_HARVEST_382.md).
| [ACDT](https://github.com/TomiToivio/ACDT) | Archival (placeholder) | A reserved name with a one-line description and no content. It exists so the acronym is not claimed by someone else; it is not a codebase and nothing should be built there without an owner decision. |

Neither archival repository accepts code changes. Authorized reproduction runs do not authorize changes to archival code. All fixes belong in active destinations.

## 4. Private and adjacent surfaces

- **`TomiToivio/LaclauGPT-Private`** — restricted sources, the literature workspace, private codebooks,
  authorised datasets, backups and distribution records. It is the only home for source notes and for
  operational evidence that this public inventory deliberately omits. Its own `AGENTS.md` governs it.
- **Additional private repositories** — a set of private repositories holds experimental and operational
  components (storage experiments, acquisition agents, a simulation laboratory, bots). They are recorded by
  name, role and owner in `LaclauGPT-Private`; this public page does not enumerate them, because a role list
  is not a directory and publishing one would disclose operational topology for no scientific benefit.
- **Adjacent public projects** — [Panpsychic_Cyborg_Multitude](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude)
  and [NooPunk](https://github.com/TomiToivio/NooPunk) are the project's philosophical and artistic frame.
  They are not pipeline components, they are not cited as scientific evidence, and a change in them never
  triggers a pipeline change.

## 5. Handoff, stated once

```text
 source platform ──▶ Collection ──▶ canonical record ──▶ Analysis ──▶ analysis objects ──▶ Visualization
                     provenance      (public contract)   evidence    + review state        (public views)
```

Each arrow is a contract, not a file copy:

1. **Collection → Analysis.** The canonical record, defined in the hub's `docs/CANONICAL_DATA_CONTRACT.md`
   and validated by `schemas/` + the module's handoff code. Stable source identity survives every storage
   backend. Analysis must be able to read a Collection record without knowing which collector produced it.
2. **Analysis → Visualization.** Analysis objects carry evidence references, provenance, uncertainty and
   review state. A view may not draw a claim whose evidence reference does not resolve, and a public demo may
   only read the approved allowlist.
3. **Hub → modules.** Contracts, codebooks, prompts, schemas and public-safe examples. A module that needs a
   contract change asks the hub; the hub does not implement the module's fix.

The synthetic record in `fixtures/cross_module/canonical_parity_v1.json` is the executable version of this
diagram; `docs/SCHEMA_EXAMPLES.md` explains how to trace it end to end.

## 6. Deciding where a change goes

Ask in this order, and stop at the first yes:

1. Is it a change to a research finding, a manuscript or a codebook's concepts? → the hub, and the manuscript
   is Tomi's alone.
2. Is it collection, acquisition, normalisation or provenance capture? → Data Collection.
3. Is it transcription, annotation, interpretation or model output? → Data Analysis.
4. Is it a chart, a view, a dashboard or the public demo? → Data Visualization.
5. Is it a contract that two modules must obey? → the hub, as a contract document plus a validator, and then
   an issue in each module that has to implement it.

If the answer is "it is urgent and I do not know", open the issue in the hub and say so. That is cheaper than
a duplicated implementation.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.

## Owner directive #382 (2026-12-15)

[Multimodal-Analysis](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis) and [TikTok-Scraper](https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper) are read-only paper-cited archives. All fixes and useful ports belong in Data Analysis and Data Collection respectively. No code changes or routine maintenance in the archives. Preserve citations, privacy and optional EP24 compatibility; formal archival is tracked in [#382](https://github.com/TomiToivio/LaclauGPT/issues/382).

AI (愛) - Don't Collapse The Wave Function!
