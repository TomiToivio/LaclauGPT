# Code and Markdown inventory — LaclauGPT hub (issue #421)

Snapshot 2027-01-02 on `origin/main`; measured with `git ls-tree` and an `ast` pass over the hub's
Python. This is the recorded inventory the #421 acceptance criteria ask for: what exists, where the
reader starts, and what is still a gap. Component repositories keep their own inventories
(Data-Analysis #1064, Data-Collection #819, Data-Visualization #503, LaclauGPT-Private #647).

## Files by area

Totals: **446 files — 36 Python, 301 Markdown**.

| Area | Files | Markdown |
| --- | --- | --- |
| `docs/` | 272 | 229 |
| `research/` | 46 | 42 |
| `scripts/` | 29 | – |
| `schemas/` | 22 | – |
| `fixtures/` | 18 | 2 |
| `codebooks/` | 11 | 1 |
| `skills/` | 10 | 10 |
| `tools/` | 10 | – |
| `.github/` | 5 | 3 |
| `deploy/` | 5 | 1 |
| `sources/` | 2 | 2 |
| `assets/` | 1 | – |

`docs/`: 115 entries at the root (96 Markdown) plus subfolders — `reports/` 98, `hepp-2026/` 26,
`ontology/` 18, `architecture/` 8, `proposals/` 6, `glossary-sources/` 4, `examples/` 3,
`validation/` 2, and one each for `_layouts`, `assets`, `installation`, `releases`, `templates`,
`topics`. `research/` keeps the four manuscript material folders (drafts, pilots) and the archival
`PHASE_*` filenames — historical names, not a current phase programme (see AGENTS.md).

## Python

36 Python files, 29 of them under `scripts/` (verification, reporting and watchdog helpers;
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

300 Markdown files: `docs/` 228, `research/` 42, `skills/` 10, `.github/` 3, `fixtures/` 2,
`sources/` 2, `codebooks/` 1, `deploy/` 1, root README/AGENTS and others.

**Triage status (keep / revise / combine / retire): not yet recorded.** The first candidates to
review:

- `docs/reports/` — 98 report pages, likely overlapping with the component repositories' own
  reports; archival reports are respected and not rewritten.
- `docs/hepp-2026/` — 26 pages of the HEPP 2026 conference material (archival context).
- `docs/ontology/` (18) and `docs/architecture/` (8), `docs/proposals/` (6) — cross-referenced by
  the consolidation already merged in PR #427/#428.
- `research/` — archival manuscript filenames; **human manuscripts are never agent-edited**.

## Gaps

- The per-file keep/revise/combine/retire table for `docs/` (and `research/` read-only review).
- Timeboxed reading of `docs/reports/` for overlap with component docs (no edits to archival text).
- Hub-level synthetic walkthrough: added as `docs/PYTHON_PIPELINE_WALKTHROUGH.md`, built on the
  existing `fixtures/cross_module/canonical_parity_v1.json` and `scripts/verify_cross_module_fixture.py`;
  the component walkthroughs stay linked from the README.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.