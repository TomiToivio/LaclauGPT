# Artifact location contract: where datasets, codebooks, knowledge, settings and rules live

**Status: canonical reference (#337). Bindings:** `AGENTS.md`, `README.md`,
`skills/laclaugpt/SKILL.md`, `skills/cross-module-contracts/SKILL.md`, CI
(`scripts/verify_artifact_locations.py`). This contract is **the** shared rule
set; earlier prose elsewhere is retained for history but this document wins where
the two disagree.

**Scope.** Applies to the LaclauGPT public repository family (hub + Collection +
Analysis + Visualization) and to private runtime roots. It says where an artifact
**must** live, what may never be tracked, and who owns the change.

**Golden rules.**

1. **Runtime data is never in Git.** Raw/derived datasets, logs, local settings,
   caches, media, transcripts, browser state and private research material live
   under the module's repository-local `data/` root (gitignored) or in
   MongoDB/Redis/S3-object storage per `docs/STORAGE_BACKEND_CONTRACT.md`.
2. **Private material is never in a public working tree.** Private codebooks,
   source notes, literature, target lists, credentials and operational state live
   under `LACLAUGPT_PRIVATE_ROOT` (`TomiToivio/LaclauGPT-Private`) or the module's
   private runtime root. `tools/hermes/private_root.py check` is the guard.
3. **Public artifacts have one canonical location.** The tables below are the
   authoritative paths. Do not scatter a family across two roots (one fixture
   root, one asset root, one schema root).
4. **Reuse first, own only what is ours.** Imported vocabularies are reused
   (`docs/ONTOLOGY_CROSSWALK.md`); local terms stay local with a stated reason.
5. **Contracts and verifiers travel together.** A location rule without a check
   is a suggestion; CI runs `scripts/verify_artifact_locations.py` so a rule
   violation fails the merge.

---

## 1. Datasets and data artifacts

| Artifact | Canonical location | Never | Authority |
|---|---|---|---|
| Live runtime datasets (raw/derived/intermediate) | module `data/` root, gitignored; MongoDB/Redis/CSC Allas per storage contract | any public Git tree | `docs/RUNTIME_DATA.md`, `docs/STORAGE_BACKEND_CONTRACT.md`, `docs/CANONICAL_DATA_CONTRACT.md` |
| Public synthetic fixtures (test/example data, round trips) | `fixtures/` (one root; `fixtures/acdt/`, `fixtures/cross_module/`, `fixtures/knowledge_graph/`, `fixtures/interoperability/`) | `docs/fixtures/`, repo root, module src trees | `docs/SCHEMA_EXAMPLES.md`, `scripts/verify_schema_examples.py` |
| Small governance CSVs (inspection candidates, fixture node/edge lists) | exactly `docs/ontology/inspection/*.csv` and `fixtures/**/*.csv` | anywhere else in Git | this contract + `scripts/verify_artifact_locations.py` |
| Denied-in-Git formats | — | `*.csv` outside the two allowed roots; `*.jsonl`, `*.parquet`, `*.sqlite*`, `*.db`, `*.tiktok`, `*.warc`, `*.har`, media binaries, archives | `.gitignore` + CI |
| Real research datasets for publication | private store / Zenodo DOI / documented repository | public Git | `docs/ACDT_RESEARCH_STEWARDSHIP.md`, publication plan |

## 2. Codebooks

| Artifact | Canonical location | Never | Authority |
|---|---|---|---|
| Public shared codebooks (hub) | `codebooks/<study>/<name>.v<N>.yaml` with `codebooks/audit/<name>.v<N>.audit.json` beside them | unversioned `codebooks/…/latest.yaml`; codebook files inside `data/` | `codebooks/README.md`, `docs/CODEBOOK_CONTRACT.md` (if present), `scripts/verify_codebooks.py`, `tools/codebook_audit.py` |
| Study-overlay/private codebooks | private runtime root / `LACLAUGPT_PRIVATE_ROOT` | public Git | `docs/RUNTIME_DATA.md`, `codes/AGENTS.md` of owning module |
| Empty/example codebook template | `codebooks/examples/empty.codebook.yaml` | — | `scripts/verify_codebooks.py` |

## 3. Knowledge bases, ontology and topic notes

| Artifact | Canonical location | Never | Authority |
|---|---|---|---|
| Canonical ontology term registry | `docs/ontology/terms.yaml`; validated crosswalk `schemas/ontology_crosswalk.v1.yaml`; RDF profile `schemas/laclaugpt-rdf-profile.ttl` + `laclaugpt-rdf.shacl.ttl` | parallel registries elsewhere | `docs/ONTOLOGY_CROSSWALK.md`, `scripts/verify_ontology_crosswalk.py` |
| Ontology theory note and glossary | `docs/ontology/THEORY.md`, `docs/ontology/GLOSSARY.md` (auditable per #287) | duplicating `THEORY.md` at root | `scripts/verify_ontology_theory.py`, `scripts/verify_ontology_glossary.py` |
| Project-wide theory/methodology contract | root `THEORY.md` (CI-pinned, copied to Pages) | a second root-level theory contract | `AGENTS.md`, `.github/workflows/ci.yml`, `pages.yml` |
| Glossary source notes (semiotics etc.) | `docs/glossary-sources/` one file per source | full PDFs/extracted text | `docs/GLOSSARY.md` link table |
| Topic notes and contested-signifier notes | `docs/topics/` | — | `docs/research.md`, `sources/BIBLIOGRAPHY.md` links |
| Runtime graph stores (FalkorDB etc.) | deployment runtime, derived and rebuildable | committed graph dumps | `docs/DISCOURSE_GRAPH_SCHEMA.md`, optional only |

## 4. Sources and literature

| Artifact | Canonical location | Never | Authority |
|---|---|---|---|
| Public bibliographic metadata | `sources/BIBLIOGRAPHY.md` (metadata only) | full PDFs, extracted text, long quotations | `AGENTS.md` (source-reading workspace), `sources/README.md` |
| Reading notes, hashes, private annotations | `LaclauGPT-Private/literature/` (one note per source + `archive/SOURCES.md`) | public Git; `docs/glossary-sources/` is public note territory, not reading notes | `AGENTS.md`, `LaclauGPT-Private` AGENTS.md |
| Source PDFs | private store; `sources/pdfs/` is gitignored | public Git | `.gitignore` |

## 5. Settings, configuration and deployment examples

| Artifact | Canonical location | Never | Authority |
|---|---|---|---|
| Public example settings/run profiles | `deploy/<surface>/<name>.example.json` / `.example.yaml` / `.sbatch.example` (existing: `deploy/ai26-distributed/`) | real endpoint values, host-specific secrets | `docs/installation/FULL_SYSTEM.md`, this contract |
| Local/private settings | module `data/` or `config/` with `*.local.*` / `*.private.*` suffixes | Git, any public working tree | `.gitignore` (`config/*.local.yaml`, `config/secrets/`, `deploy/**/*.private.*`), `docs/RUNTIME_DATA.md` |
| Environment secrets | `.env` / shell environment, never a file | `.env*` (except `.env.example`), credentials, tokens, cookies | `.gitignore` |
| Declared service ports | `schemas/laskin-service-ports.json` | undocumented ports | `scripts/verify_reported_ports.py` |

## 6. Entity-normalization rules and validation

| Artifact | Canonical location | Never | Authority |
|---|---|---|---|
| Entity-normalization rules, cascade, codebook matcher | `tools/entity_resolution/` (`rules.py`, `normalise.py`, `cascade.py`, `codebook.py` + tests) | logic duplicated in another repo path | `scripts/verify_entity_resolution.py` (CI), `tools/entity_resolution/test_entity_resolution.py`, `docs/DATA_STEWARD_PROTOCOL.md` |
| Entity-layer validation/measurement checklists | `docs/validation/ENTITY_LAYER.md`, `docs/validation/ENTITY_LAYER_MEASUREMENT.md` | — | `docs/DATA_STEWARD_PROTOCOL.md` |

## 7. Schemas, scripts, proposals, reports, skills

| Artifact | Canonical location | Never | Authority |
|---|---|---|---|
| Machine-readable schemas/contracts | `schemas/` (JSON Schema, YAML, JSON-LD, TTL, SHACL) | schema files in `data/` or module src | `docs/CANONICAL_DATA_CONTRACT.md`, `docs/SCHEMA_EXAMPLES.md` |
| Verifier/tooling scripts | `scripts/` (CI verifiers), `tools/` (entity resolution, hermes helpers) | — | CI |
| Proposals and design notes | `docs/proposals/` | — | issue conventions |
| Manuscript-adjacent agent drafts | `research/drafts/` (never the manuscripts themselves) | manuscript edits | `AGENTS.md` (manuscript lock) |
| Dated reports | `docs/reports/YYYY-MM-DD.md` | date-less junk in repo root | daily-report skill |
| Skills | `skills/<skill>/SKILL.md` + `skills/<skill>/references/`; canonical umbrella = `skills/laclaugpt/SKILL.md` | parallel duplicate skills | `AGENTS.md`, `#171` |
| Brand/public assets | `assets/` (root; referenced by README, e.g. `assets/co3-logo.svg`) | — | README |
| Docs-site assets | `docs/assets/` (GitHub Pages, e.g. `laclaugpt.css`) | — | `pages.yml` |

## 8. Never in any public repository (summary)

- Row-level research data, private watch/source lists, researcher notes
- Credentials, cookies, browser profiles, private endpoints, `.env*` values
- PDFs/extracted full text/long copyrighted passages
- Runtime databases, media binaries, transcripts, OCR/frames, caches
- Anything under `data/` (the whole tree is gitignored; no `.gitkeep`/README inside)
- Unversioned "latest" codebooks

## 9. Reorganization rules (from this contract)

- Exactly **one fixture root** at `fixtures/`; `docs/fixtures/` is retired — the
  interoperability fixtures moved to `fixtures/interoperability/` (see
  `docs/SCHEMA_EXAMPLES.md` and `docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md`).
- Exactly **one schema root** at `schemas/`; new contracts land there or in
  `codebooks/` — never in `docs/` or at root.
- Root is **not a dumping ground**: root holds only the four CI-pinned
  manuscripts, `README.md`, `LICENSE`, `CITATION.cff`, `AGENTS.md`,
  `CONTRIBUTING.md`, `MANUSCRIPTS.md`, `THEORY.md`, `PROPOSED_CONCEPTS.md`,
  agent config files and top-level directories defined in the tables above.
- New files must match one of the tables; `scripts/verify_artifact_locations.py`
  refuses anything that does not.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.