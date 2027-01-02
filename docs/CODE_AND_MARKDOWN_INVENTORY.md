# Code and Markdown inventory — LaclauGPT hub (issue #421)

Snapshot 2027-01-02 on `origin/main`; measured with `git ls-tree` and an `ast` pass over the hub's
Python. This is the recorded inventory the #421 acceptance criteria ask for: what exists, where the
reader starts, and what is still a gap. Component repositories keep their own inventories
(Data-Analysis #1064, Data-Collection #819, Data-Visualization #503, LaclauGPT-Private #647).

## Files by area

Totals: **448 files — 37 Python, 302 Markdown**.

| Area | Files | Markdown |
| --- | --- | --- |
| `docs/` | 273 | 230 |
| `research/` | 46 | 42 |
| `scripts/` | 30 | – |
| `schemas/` | 22 | – |
| `fixtures/` | 18 | 2 |
| `codebooks/` | 11 | 1 |
| `skills/` | 10 | 10 |
| `tools/` | 10 | – |
| `.github/` | 5 | 3 |
| `deploy/` | 5 | 1 |
| `sources/` | 2 | 2 |
| `assets/` | 1 | – |

`docs/`: 102 files at the root (97 Markdown) plus subfolders — `reports/` 98, `hepp-2026/` 26,
`ontology/` 18, `architecture/` 8, `proposals/` 6, `glossary-sources/` 4, `examples/` 3,
`validation/` 2, and one each for `_layouts`, `assets`, `installation`, `releases`, `templates`,
`topics`. `research/` keeps the four manuscript material folders (drafts, pilots) and the archival
`PHASE_*` filenames — historical names, not a current phase programme (see AGENTS.md).

## Python

37 Python files, 30 of them under `scripts/` (verification, reporting and watchdog helpers;
none is a research step). The largest functions by `ast` (lines / branches):

| Function | Lines | Branches |
| --- | --- | --- |
| `scripts/december_release_status.py::build_report` | 117 | 6 |
| `scripts/verify_artifact_locations.py::main` | 112 | 24 |
| `scripts/ai26_stage_watchdog.py::main` | 95 | 11 |
| `scripts/report_ontology_coverage.py::render` | 94 | 7 |
| `scripts/verify_codebooks.py::check_codebook` | 91 | 47 |
| `scripts/verify_stage3_knot_409.py::check_fixture` | 68 | 32 |
| `scripts/verify_schema_examples.py::check_trace` | 62 | 19 |

None of them is on the critical research path; the hub is documentation and contract checks.
The code simplifications in PR #427 (`tools/entity_resolution/codebook.py`,
`scripts/verify_editing_policy.py`) are the start of this list's readability work.

## Markdown — entry points and triage state

Maintained entry points a researcher reaches first: [`README.md`](../README.md) (repository table,
*Where to read the code* links to the component step maps), [`AGENTS.md`](../AGENTS.md) (owner
directives and the #421 shared standards floor), `docs/CANONICAL_DATA_CONTRACT.md`,
`docs/REPOSITORY_ROLES.md`, `docs/PUBLICATION_PLAN.md`, `docs/ACDT_RESEARCH_STEWARDSHIP.md`,
`skills/laclaugpt/references/research-practice.md`, `docs/releases/december-2026-status.md`.

302 Markdown files: `docs/` 230, `research/` 42, `skills/` 10, `.github/` 3, `fixtures/` 2,
`sources/` 2, `codebooks/` 1, `deploy/` 1, root README/AGENTS and others.

**Triage status (keep / revise / combine / retire): not yet recorded.** The first candidates to
review:

- `docs/reports/` — 98 report pages, likely overlapping with the component repositories' own
  reports; archival reports are respected and not rewritten.
- `docs/hepp-2026/` — 26 pages of the HEPP 2026 conference material (archival context).
- `docs/ontology/` (18) and `docs/architecture/` (8), `docs/proposals/` (6) — cross-referenced by
  the consolidation already merged in PR #427/#428.
- `research/` — archival manuscript filenames; **human manuscripts are never agent-edited**.

### First-pass triage — ontology, architecture and proposals (23 files)

These are title-level decisions for the three small cross-cutting groups; a full per-file table for the
remaining `docs/` files is still open.

| File | Decision | Basis |
| --- | --- | --- |
| `docs/ontology/CORE_TERMS_PHASES_0_2.md` | Keep | current ontology term inventory |
| `docs/ontology/COVERAGE.md` | Keep | ontology coverage contract (#293) |
| `docs/ontology/GLOSSARY.md` | Keep | Stage 2 glossary (#287) |
| `docs/ontology/SEMPARL_CROSSWALK.md` | Keep | vocabulary crosswalk (#321) |
| `docs/ontology/SOURCE_PROFILE.md` | Keep | one source view for two phases |
| `docs/ontology/STAGE_0_TIKTOK_EXAMPLE.md` | Keep | worked Stage 0 example |
| `docs/ontology/THEORY.md` | Keep | theory lineage (#287) |
| `docs/ontology/TWO_PHASE_APPLICATION_PROFILE.md` | Keep | owner application-profile directive |
| `docs/ontology/UNIFIED_LAYERS.md` | Keep | unified ontology authority (#293) |
| `docs/architecture/ENTRY_POINT_INVENTORY.md` | Keep | entry-point inventory |
| `docs/architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md` | Keep | cross-module graph architecture |
| `docs/architecture/MODULAR_ARCHITECTURE.md` | Keep | modular architecture |
| `docs/architecture/MULTI_PROJECT_RESEARCH.md` | Keep | multi-project architecture (#140) |
| `docs/architecture/PLUGIN_PLATFORM_ARCHITECTURE.md` | Keep | plugin platform architecture |
| `docs/architecture/SOURCE_SEMANTIC_PROFILE.md` | Keep | Semantic Web source profile proposal |
| `docs/architecture/TECHNOLOGY_RADAR.md` | Keep | technology radar |
| `docs/architecture/THIN_SLICE_DESIGNS.md` | Keep | thin-slice design notes |
| `docs/proposals/DMAGT_RESEARCH_ROADMAP.md` | Keep (proposal record) | research roadmap |
| `docs/proposals/NEURO_SYMBOLIC_CYBERNETIC_QUANTUM.md` | Keep (proposal record) | optional strategy frames (#284) |
| `docs/proposals/QUANTUM_SOCIAL_SCIENCE_IMPLEMENTATION.md` | Keep (proposal record) | implementation plan |
| `docs/proposals/SAUSSUREAN_SIGNIFIER.md` | Keep (proposal record) | Stage 1 signifier definition (#228) |
| `docs/proposals/STAGE1_MINIMAL_ONTOLOGY_MAPPING.md` | Keep (proposal record) | Stage 1 mapping review draft (#228) |
| `docs/proposals/STAGE3_KNOT_GAME_409.md` | Keep (proposal record) | optional Stage 3 game (#409) |

### Directory-level triage — `docs/reports/` (98 files)

All 98 dated report pages under `docs/reports/` are **Retain** as issue-window evidence. They are
historical records of what was verified on a given day and are not rewritten or merged into later
reports; new findings go to new dated pages.

## Gaps

- The full per-file keep/revise/combine/retire table for the remaining `docs/` files (and `research/` read-only review); the first pass covers ontology/architecture/proposals above and the directory-level retention policy for `docs/reports/` (98 files).
- Timeboxed reading of `docs/reports/` for overlap with component docs (no edits to archival text).
- Hub-level synthetic walkthrough: added as `docs/PYTHON_PIPELINE_WALKTHROUGH.md`, built on the
  existing `fixtures/cross_module/canonical_parity_v1.json` and `scripts/verify_cross_module_fixture.py`;
  the component walkthroughs stay linked from the README.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.