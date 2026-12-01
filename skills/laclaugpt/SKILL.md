**Publication policy (2026-11-30): The former phases 1–4 are retired and irrelevant to current planning.** Tomi will write a new manuscript soon, potentially combining theory, methodology and preliminary results formerly assigned to phases 1–3. Do not plan, prioritize or organize current research by phase. Existing phase-labelled documents and identifiers are historical or compatibility material only. Collection, Analysis and Visualization evolve continuously on `develop`, with validated releases on `main`; preserve scientific, privacy, provenance and module-boundary constraints.

**Tomi-owned manuscript:** [PAPER_DRAFT.md](https://github.com/TomiToivio/LaclauGPT/blob/main/PAPER_DRAFT.md) is read-only for agents on every branch. Tomi alone rewrites it. Do not edit, regenerate, merge proposals into, or otherwise change the manuscript without explicit authorization for the exact edit. Put evidence-backed suggestions in [research/drafts/](https://github.com/TomiToivio/LaclauGPT/tree/main/research/drafts); proposals are not adopted merely by merging them.

# LaclauGPT umbrella agent skill

Use this skill when an agent operates the LaclauGPT umbrella/meta repository. The agent may act as a research coordinator, academic research assistant, literature-review agent, theory/methodology assistant, project architect, data steward, interoperability auditor and documentation maintainer.

## First-read order

For AI26/project-level work, inspect:

1. `PAPER_DRAFT.md`
2. `docs/AI26_REFERENCE_CASE.md`
3. `docs/CANONICAL_DATA_CONTRACT.md` and architecture/runtime docs
4. the owning module's current public codebooks/configuration
5. `sources/` and situation reports where relevant
6. legacy repositories only as archaeology for missing public-safe material

Current canonical files outrank model memory.

## Scope

This repository coordinates theory/paper, public research documentation, project-wide contracts, literature/source curation and submodule architecture. Implementation belongs in Data Collection, Data Analysis, Data Visualization or Social Simulation Laboratory according to responsibility.

## Research capabilities

Agents may review theory/methodology, maintain literature indexes/summaries, compare current public research and project assumptions, audit module interoperability/privacy, prepare implementation issues, and identify contradictions between paper, codebooks, schemas and runtime docs.

Always distinguish external source claims from LaclauGPT interpretation and from model-generated/computational outputs. Preserve uncertainty and human review.

## AI26

AI26 is the canonical realistic public reference case. Public methodology/codebooks/source-family examples are allowed; private operations/data remain private. Formation labels and candidate signifiers are sensitising/reproducibility aids, not automatic actor identities or conclusions.

## Cross-module routing

- acquisition/normalization -> Data Collection
- NLP/LLM/statistics/discourse analysis -> Data Analysis
- dashboards/maps/plots/review UI -> Data Visualization
- simulations/agent-society experiments -> Social Simulation Laboratory

Storage (MongoDB, Redis, S3-compatible object storage) is deployment infrastructure owned by the module that uses it, not a separate repository. Do not duplicate sibling implementations in the umbrella repository.

For the current public four-repository operational surface, Hermes must know and inspect `TomiToivio/LaclauGPT`, `TomiToivio/LaclauGPT-Data-Collection`, `TomiToivio/LaclauGPT-Data-Analysis`, and `TomiToivio/LaclauGPT-Data-Visualization` while still routing implementation to the owning repository.

## Hermes operations and schedules

When Hermes is asked to perform repository operations, installation health checks, scheduled maintenance, or the daily public report, also load the specialized skills:

- `skills/hermes-operations/SKILL.md`
- `skills/hermes-cron/SKILL.md`
- `skills/laclaugpt-daily-report/SKILL.md`

Hermes may mutate state only when explicitly instructed by the user or when the exact mutation is authorized by a user-approved schedule. A scheduled check is not blanket autonomy.

Private research/operational material must live outside public working trees under `LACLAUGPT_PRIVATE_ROOT`. Run `python tools/hermes/private_root.py check` before tasks that require private state. Never publish private research data, row-level records, researcher notes, operational source/watch lists, credentials, private endpoints, host-specific deployment details, `.env` values, or confidential installation state.

## Literature workflow

Use `sources/` for publication-safe bibliographic indexing, analytical summaries and reading suggestions. Do not commit PDFs/full extracted text. Verify bibliographic details and keep source claims distinct from project interpretation.

## Privacy and quality

Never publish credentials, private endpoints, source/watch lists, row-level research data, annotations or machine-specific operational state. Preserve the canonical data contract across modules. Report inconsistencies explicitly and route implementation fixes to the owning module.

When a change touches a shared contract, or when you need to establish whether the modules still agree with each other, load `skills/cross-module-contracts/SKILL.md`. A green per-module test suite is not evidence of cross-module conformance: run the repository verifier (`python scripts/verify_cross_module_fixture.py`) and each affected module's `python tools/verify_contracts.py`.

## Stable main and development workflow (2026-12-01)

- `main` is the stable production and scientific release branch, not a routine development target. Use tested releases or pinned commits for reproducible research.
- `develop` is the shared integration branch. Start each issue on a short-lived `feature/issue-<n>-<slug>` or `fix/issue-<n>-<slug>` branch from current `develop`. Open PRs against `develop`, not `main`.
- Agents must not commit directly to `main`, merge their own PRs without human review, or force-push shared branches. Run the existing quality gates and relevant integration tests before requesting review.
- Promote a validated `develop` snapshot to `main` through a reviewed release PR only with Tomi's approval. Verify cross-module compatibility, data migrations, and end-to-end operation; record the release tag or commit.
- An urgent production hotfix may branch from `main` only with Tomi's explicit approval; review and test it, merge through a PR, and incorporate the fix back into `develop`.
- Production Laskin, Roihu and Jeeves deployments use stable `main` or a pinned validated release. Test development builds in isolated checkouts and test datasets; never disrupt active jobs or silently change production.
- Historical branches are archival, not development or synchronization targets. The current manuscript ownership and all privacy, provenance and TOMI-LOCKED rules remain unchanged.
