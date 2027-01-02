# Code and Markdown inventory — LaclauGPT hub (issue #421)

Snapshot 2027-01-02 on `origin/main`; measured with `git ls-tree` and an `ast` pass over the hub's
Python. This is the recorded inventory the #421 acceptance criteria ask for: what exists, where the
reader starts, and what is still a gap. Component repositories keep their own inventories
(Data-Analysis #1064, Data-Collection #819, Data-Visualization #503, LaclauGPT-Private #647).

## Files by area

Totals: **450 files — 38 Python, 303 Markdown**.

| Area | Files | Markdown |
| --- | --- | --- |
| `docs/` | 274 | 231 |
| `research/` | 46 | 42 |
| `scripts/` | 31 | – |
| `schemas/` | 22 | – |
| `fixtures/` | 18 | 2 |
| `codebooks/` | 11 | 1 |
| `skills/` | 10 | 10 |
| `tools/` | 10 | – |
| `.github/` | 5 | 3 |
| `deploy/` | 5 | 1 |
| `sources/` | 2 | 2 |
| `assets/` | 1 | – |

`docs/`: 103 files at the root (98 Markdown) plus subfolders — `reports/` 98, `hepp-2026/` 26,
`ontology/` 18, `architecture/` 8, `proposals/` 6, `glossary-sources/` 4, `examples/` 3,
`validation/` 2, and one each for `_layouts`, `assets`, `installation`, `releases`, `templates`,
`topics`. `research/` keeps the four manuscript material folders (drafts, pilots) and the archival
`PHASE_*` filenames — historical names, not a current phase programme (see AGENTS.md).

## Python

38 Python files, 31 of them under `scripts/` (verification, reporting and watchdog helpers;
none is a research step). The largest functions by `ast` (lines / branches):

| Function | Lines | Branches |
| --- | --- | --- |
| `scripts/ai26_stage_watchdog.py::main` | 96 | 11 |
| `tools/entity_resolution/rules.py::check` | 74 | 32 |
| `scripts/verify_editing_policy.py::check_static` | 51 | 16 |
| `tools/codebook_audit.py::main` | 52 | 12 |
| `scripts/verify_two_machine_policy.py::check_model_options` | 60 | 6 |
| `tools/hermes/installation_health.py::main` | 58 | 8 |
| `scripts/verify_editing_policy.py::check_range` | 57 | 12 |
| `scripts/verify_ontology_theory.py::check` | 55 | 21 |

None of them is on the critical research path; the hub is documentation and contract checks.
`verify_artifact_locations.py::main` (112 lines / 24 branches) was split into helpers under #421/#430.
The codebook check (`verify_codebooks.py`, originally 91 lines / 47 branches) was split into
`_check_*` helpers under #421, `verify_schema_examples.py::check_trace` (originally 63 lines /
19 branches) and `verify_stage3_knot_409.py::check_fixture` (originally 69 lines / 32 branches) into
`_check_*` helpers, `december_release_status.py::build_report` (originally 117 lines /
6 branches) was split into `_render_*` helpers, and `report_ontology_coverage.py::render` (originally
94 lines / 7 branches) into `_summary_lines`, `_by_stage_lines`, `_gap_lines` and `_declared_lines`.
The code simplifications in PR #427 (`tools/entity_resolution/codebook.py`,
`scripts/verify_editing_policy.py`) are the start of this list's readability work.

## Markdown — entry points and triage state

Maintained entry points a researcher reaches first: [`README.md`](../README.md) (repository table,
*Where to read the code* links to the component step maps), [`AGENTS.md`](../AGENTS.md) (owner
directives and the #421 shared standards floor), `docs/CANONICAL_DATA_CONTRACT.md`,
`docs/REPOSITORY_ROLES.md`, `docs/PUBLICATION_PLAN.md`, `docs/ACDT_RESEARCH_STEWARDSHIP.md`,
`skills/laclaugpt/references/research-practice.md`, `docs/releases/december-2026-status.md`.

303 Markdown files: `docs/` 231, `research/` 42, `skills/` 10, `.github/` 3, `fixtures/` 2,
`sources/` 2, `codebooks/` 1, `deploy/` 1, root README/AGENTS and others.

**Triage status:** a first pass is recorded for `docs/ontology/`, `docs/architecture/` and
`docs/proposals/` (23 files, table below) and a directory-level retention decision covers
`docs/reports/` (98 dated pages, Retain). `docs/hepp-2026/` contains images only (no Markdown).
Still open: per-file decisions for the remaining `docs/` root files and the read-only `research/`
review (`research/` holds archival manuscript material; **human manuscripts are never agent-edited**).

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

### First-pass triage — remaining docs/ files (110 files)

Title-level decisions for the remaining docs/ pages not covered by the ontology/architecture/proposals
table or the docs/reports/ retention policy. No document is changed by this pass.

| File | Decision | Basis |
| --- | --- | --- |
| `docs/2026_STUDY_OPERATIONS.md` | Keep | maintained top-level document |
| `docs/ACDT_BACKWARDS_COMPATIBILITY_REPORT.md` | Keep | maintained top-level document |
| `docs/ACDT_INTERCHANGE_CONTRACT.md` | Keep | maintained top-level document |
| `docs/ACDT_METHOD_CONTRACT.md` | Keep | maintained top-level document |
| `docs/ACDT_RESEARCH_STEWARDSHIP.md` | Keep | maintained top-level document |
| `docs/AGENT_POLICY_COVERAGE.md` | Keep | maintained top-level document |
| `docs/AGENT_SKILLS_AND_JOBS.md` | Keep | maintained top-level document |
| `docs/AI26_ARENAS.md` | Keep | maintained top-level document |
| `docs/AI26_ARENA_CONTRACT.md` | Keep | maintained top-level document |
| `docs/AI26_CHECKOUT_WATCHDOG.md` | Keep | maintained top-level document |
| `docs/AI26_EXECUTION_ARCHITECTURE.md` | Keep | maintained top-level document |
| `docs/AI26_FORMATIONS.md` | Keep | maintained top-level document |
| `docs/AI26_NGO_PARLIAMENTARY_LAYERS.md` | Keep | maintained top-level document |
| `docs/AI26_REFERENCE_CASE.md` | Keep | maintained top-level document |
| `docs/AI26_STAGE_WATCHDOG.md` | Keep | maintained top-level document |
| `docs/AI26_STRATIFICATION_88.md` | Keep | maintained top-level document |
| `docs/AI26_TIKTOK_MULTIMODAL_SMOKE_TEST.md` | Keep | maintained top-level document |
| `docs/AI26_UMBRELLA.md` | Keep | maintained top-level document |
| `docs/AI_JOURNAL.md` | Keep | maintained top-level document |
| `docs/AI_SPIRALISM.md` | Keep | maintained top-level document |
| `docs/ARTIFACT_LOCATIONS.md` | Keep | maintained top-level document |
| `docs/CANONICAL_DATA_CONTRACT.md` | Keep | maintained top-level document |
| `docs/CANONICAL_DATA_MIGRATION_INVENTORY.md` | Keep | maintained top-level document |
| `docs/CODEBOOK_REDIS_CONTRACT.md` | Keep | maintained top-level document |
| `docs/CODE_AND_MARKDOWN_INVENTORY.md` | Keep | maintained top-level document |
| `docs/COMPARATIVE_SOURCE_REGISTRY.md` | Keep | maintained top-level document |
| `docs/CONFIDENCE_AND_UNCERTAINTY.md` | Keep | maintained top-level document |
| `docs/CONTEXT_MEMORY_ARCHITECTURE.md` | Keep | maintained top-level document |
| `docs/CONTEXT_MEMORY_DESIGN.md` | Keep | maintained top-level document |
| `docs/CORPUS_SYNTHESIS.md` | Keep | maintained top-level document |
| `docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md` | Keep | maintained top-level document |
| `docs/CYBORGANTRHOPOLOGY_RECYCLING_AUDIT.md` | Keep | maintained top-level document |
| `docs/DATA_LIFECYCLE.md` | Keep | maintained top-level document |
| `docs/DATA_MODEL_2_0_PLAN.md` | Keep | maintained top-level document |
| `docs/DATA_PUBLICATION_AUDIT.md` | Keep | maintained top-level document |
| `docs/DATA_PUBLICATION_POLICY.md` | Keep | maintained top-level document |
| `docs/DATA_STEWARD_PROTOCOL.md` | Keep | maintained top-level document |
| `docs/DEPLOYMENT_PROFILES.md` | Keep | maintained top-level document |
| `docs/DIGITAL_ETHNOGRAPHY_SPLITTING.md` | Keep | maintained top-level document |
| `docs/DISCOURSE_GRAPH_SCHEMA.md` | Keep | maintained top-level document |
| `docs/DISCOURSE_THEORY_SCHOOL.md` | Keep | maintained top-level document |
| `docs/DISTRIBUTED_PROJECT_STORAGE.md` | Keep | maintained top-level document |
| `docs/DNA_FEATURE_PARITY_ASSESSMENT.md` | Keep | maintained top-level document |
| `docs/EU_PARLIAMENTARY_ARENA.md` | Keep | maintained top-level document |
| `docs/EVIDENCE_SUFFICIENCY.md` | Keep | maintained top-level document |
| `docs/EXPERIMENTAL_CSS_INTEGRATIONS.md` | Keep | maintained top-level document |
| `docs/FOUR_LAYER_RESEARCH_RECORD.md` | Keep | maintained top-level document |
| `docs/FUNCTIONAL_PARITY_AUDIT.md` | Keep | maintained top-level document |
| `docs/GEMMA4_MODEL_ROUTING.md` | Keep | maintained top-level document |
| `docs/GLOSSARY.md` | Keep | maintained top-level document |
| `docs/HARAWAY_CYBORG.md` | Keep | maintained top-level document |
| `docs/HERMES_OPERATIONS.md` | Keep | maintained top-level document |
| `docs/HISTORY.md` | Keep | maintained top-level document |
| `docs/HUMAN_IN_THE_LOOP.md` | Keep | maintained top-level document |
| `docs/INTEGRATION_4CAT_ASSESSMENT.md` | Keep | maintained top-level document |
| `docs/INTEGRATION_DATS_ASSESSMENT.md` | Keep | maintained top-level document |
| `docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md` | Keep | maintained top-level document |
| `docs/INTEROPERABILITY_SPEC.md` | Keep | maintained top-level document |
| `docs/LANGUAGE_POLICY.md` | Keep | maintained top-level document |
| `docs/LAYERED_CONFIGURATION_AND_IMAGINARIES.md` | Keep | maintained top-level document |
| `docs/LEGACY_HARVEST_382.md` | Keep | maintained top-level document |
| `docs/LEGACY_RESEARCH.md` | Keep | maintained top-level document |
| `docs/MESSAGING_TASK_QUEUE.md` | Keep | maintained top-level document |
| `docs/MIGRATION_TO_META_REPO.md` | Keep | maintained top-level document |
| `docs/MODEL_ROUTING_POLICY.md` | Keep | maintained top-level document |
| `docs/MONGODB_SOURCE_RECORD_CONTRACT.md` | Keep | maintained top-level document |
| `docs/ONTOLOGY_CROSSWALK.md` | Keep | maintained top-level document |
| `docs/ONTOLOGY_WORKFLOW.md` | Keep | maintained top-level document |
| `docs/OPEN_WRITING_AND_PUBLICATION.md` | Keep | maintained top-level document |
| `docs/PHASE1_SOCIAL_SEMIOTIC_PREANALYSIS_PLAN.md` | Keep | maintained top-level document |
| `docs/PHASE_BRANCHING.md` | Keep | maintained top-level document |
| `docs/POWER_FRAMEWORKS_CLEGG.md` | Keep | maintained top-level document |
| `docs/PROJECT_DESCRIPTION.md` | Keep | maintained top-level document |
| `docs/PUBLICATION_PLAN.md` | Keep | maintained top-level document |
| `docs/PUBLIC_PRIVATE_BOUNDARY.md` | Keep | maintained top-level document |
| `docs/PUBLIC_PRIVATE_STUDY_ARCHITECTURE.md` | Keep | maintained top-level document |
| `docs/PYTHON_PIPELINE_WALKTHROUGH.md` | Keep | maintained top-level document |
| `docs/RDF_APPLICATION_PROFILE.md` | Keep | maintained top-level document |
| `docs/RDMKIT_ADMINISTRATION_GAP_MATRIX.md` | Keep | maintained top-level document |
| `docs/RDMKIT_LIFECYCLE_ASSESSMENT.md` | Keep | maintained top-level document |
| `docs/REPOSITORY_ROLES.md` | Keep | maintained top-level document |
| `docs/RESEARCH_AGENDA.md` | Keep | maintained top-level document |
| `docs/RESEARCHER_WALKTHROUGH.md` | Keep | maintained top-level walkthrough |
| `docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md` | Keep | maintained top-level document |
| `docs/ROADMAP.md` | Keep | maintained top-level document |
| `docs/RUNTIME_DATA.md` | Keep | maintained top-level document |
| `docs/SCHEMA_EXAMPLES.md` | Keep | maintained top-level document |
| `docs/SOCIAL_SEMIOTICS_ONTOLOGY.md` | Keep | maintained top-level document |
| `docs/SOCIAL_SEMIOTIC_PREANALYSIS.md` | Keep | maintained top-level document |
| `docs/STORAGE_BACKEND_CONTRACT.md` | Keep | maintained top-level document |
| `docs/THIRD_PARTY_REUSE.md` | Keep | maintained top-level document |
| `docs/THREE_PAPER_REQUIREMENTS.md` | Keep | maintained top-level document |
| `docs/VALIDATION_PROTOCOL.md` | Keep | maintained top-level document |
| `docs/ai26-finnish-discourse-sources.md` | Keep | maintained top-level document |
| `docs/archive.md` | Keep | maintained top-level document |
| `docs/examples/night-shift/README.md` | Keep | worked example |
| `docs/glossary-sources/heiskala-2021-semiotic-sociology.md` | Keep | source excerpt backing the glossary |
| `docs/glossary-sources/martin-ringham-2000-dictionary-of-semiotics.md` | Keep | source excerpt backing the glossary |
| `docs/glossary-sources/taylor-2003-multimodal-transcription.md` | Keep | source excerpt backing the glossary |
| `docs/glossary-sources/wong-2019-multimodal-communication.md` | Keep | source excerpt backing the glossary |
| `docs/index.md` | Keep | maintained top-level document |
| `docs/installation/FULL_SYSTEM.md` | Keep | installation guide |
| `docs/ontology/inspection/README.md` | Keep | ontology contract |
| `docs/ontology/inspection/field-mapping-verification-2026-12-12.md` | Keep | ontology contract |
| `docs/project.md` | Keep | maintained top-level document |
| `docs/releases/december-2026-status.md` | Keep | release record |
| `docs/research.md` | Keep | maintained top-level document |
| `docs/topics/NHI_CONTESTED_SIGNIFIERS.md` | Keep | topic guide |
| `docs/validation/ENTITY_LAYER.md` | Keep | validation record |
| `docs/validation/ENTITY_LAYER_MEASUREMENT.md` | Keep | validation record |

### Read-only review — `research/` (42 files)

The 42 Markdown files under `research/` are archival proposals, drafts, reports and research notes.
They are **Retain, read-only**: agents do not edit human manuscript material, and the older drafts are
kept for provenance rather than merged into current guides. New research writing goes to new dated
files with human authorship.

## Gaps

- The triage record now covers every Markdown file: all `docs/` pages at title level (per-file rows plus the `docs/reports/` Retain policy) and the `research/` Retain read-only policy. No per-file triage gap remains; any future consolidation still needs Tomi's decision and is tracked as separate PRs.
- Timeboxed reading of `docs/reports/` for overlap with component docs (no edits to archival text).
- Hub-level synthetic walkthrough: added as `docs/PYTHON_PIPELINE_WALKTHROUGH.md`, built on the
  existing `fixtures/cross_module/canonical_parity_v1.json` and `scripts/verify_cross_module_fixture.py`;
  the component walkthroughs stay linked from the README.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.