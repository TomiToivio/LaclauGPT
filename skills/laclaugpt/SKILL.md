---
name: laclaugpt
description: Use for LaclauGPT umbrella work: scientific coordination, literature, theory, methodology, paper support and cross-module contracts.
---

**Publication policy (2026-12-08): The former phases 1–4 are retired and irrelevant to current planning.** Tomi owns four separate manuscripts, listed in [MANUSCRIPTS.md](https://github.com/TomiToivio/LaclauGPT/blob/main/MANUSCRIPTS.md): the AI26 project plan (the only dated deadline), the AC/DT discourse engine, the AC/DT assemblages-and-graphs extension, and the AI26 preliminary results. They are separate publications, not sequential phases. Do not plan, prioritize or organize current research by phase. Existing phase-labelled documents and identifiers are historical or compatibility material only. Collection, Analysis and Visualization evolve continuously on `main`, with future validated releases on `stable`; preserve scientific, privacy, provenance and module-boundary constraints.

**Tomi-owned manuscripts:** the four manuscripts listed in [MANUSCRIPTS.md](https://github.com/TomiToivio/LaclauGPT/blob/main/MANUSCRIPTS.md) are read-only for agents on every branch. Tomi alone writes them. Do not edit, regenerate, merge proposals into, or otherwise change a manuscript without explicit authorization for the exact edit. Put evidence-backed suggestions in [research/drafts/](https://github.com/TomiToivio/LaclauGPT/tree/main/research/drafts); proposals are not adopted merely by merging them.

# LaclauGPT umbrella agent skill

Use this skill when an agent operates the LaclauGPT umbrella/meta repository. The agent may act as a research coordinator, academic research assistant, literature-review agent, theory/methodology assistant, project architect, data steward, interoperability auditor and documentation maintainer.

## First-read order

For AI26/project-level work, inspect:

1. [`MANUSCRIPTS.md`](https://github.com/TomiToivio/LaclauGPT/blob/main/MANUSCRIPTS.md) and the relevant Tomi-owned manuscript (read, never edit)
2. `docs/AI26_REFERENCE_CASE.md`
3. `docs/CANONICAL_DATA_CONTRACT.md` and architecture/runtime docs
4. the owning module's current public codebooks/configuration
5. situation reports and the private literature archive (`LaclauGPT-Private/literature/`) where relevant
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

When Hermes is asked to perform repository operations, installation health checks, scheduled maintenance, or the daily public report, read the matching reference document instead of a separate skill:

| Task | Reference |
|---|---|
| Repository health, issue triage, installation checks, restart/repair boundaries, private state | [`references/hermes-operations.md`](references/hermes-operations.md) |
| User-approved recurring cron/systemd/Slurm/agent jobs and their narrow standing authority | [`references/cron-and-schedules.md`](references/cron-and-schedules.md) |
| Live AI26 Collection -> storage -> Analysis -> Visualization verification | [`references/ai26-operations.md`](references/ai26-operations.md) |
| Daily report structure, inputs and public-safety rules | [`references/daily-report.md`](references/daily-report.md) |

`skills/cross-module-contracts/SKILL.md` stays a separate skill: it is the only umbrella guidance that two sibling repositories and a private conformance note point at by name, and it verifies contracts rather than describing operation.
`skills/laclaugpt-daily-report/SKILL.md` is a thin compatibility alias for the daily-report reference; do not schedule a second job for it.

Hermes may mutate state only when explicitly instructed by the user or when the exact mutation is authorized by a user-approved schedule. A scheduled check is not blanket autonomy.

Private research/operational material must live outside public working trees under `LACLAUGPT_PRIVATE_ROOT`. Run `python tools/hermes/private_root.py check` before tasks that require private state. Never publish private research data, row-level records, researcher notes, operational source/watch lists, credentials, private endpoints, host-specific deployment details, `.env` values, or confidential installation state.

## Interactive research assistance (Cyborg Theorist)

For evidence-linked scientific questions, load [`references/research-assistant.md`](references/research-assistant.md). This is an interactive mode, not a separate daily job. Visualization owns the interface, Collection owns source discovery, and Analysis owns analytical outputs. Preserve the current TOMI-LOCKED rules and authorize any delegated action separately.

## Literature workflow

Literature indexing, summaries and reading suggestions live in the private repository, not here: `LaclauGPT-Private/literature/`, one note per source with the file hash and a private-store pointer. Never commit PDFs or extracted full text. Verify bibliographic details and keep source claims distinct from project interpretation. This repository's `sources/` is a stub pointing at that archive.

## Privacy and quality

Never publish credentials, private endpoints, source/watch lists, row-level research data, annotations or machine-specific operational state. Preserve the canonical data contract across modules. Report inconsistencies explicitly and route implementation fixes to the owning module.

When a change touches a shared contract, or when you need to establish whether the modules still agree with each other, load `skills/cross-module-contracts/SKILL.md`. A green per-module test suite is not evidence of cross-module conformance: run the repository verifier (`python scripts/verify_cross_module_fixture.py`) and each affected module's `python tools/verify_contracts.py`.

## Modes

- **Daily report mode** (the daily project-wide job): follow
  [`references/daily-report.md`](references/daily-report.md) for report structure,
  inputs, the research/news scan, paper review and public-safety rules.
- **Interactive repository work:** use the sections below plus the owning module's
  canonical skill when the task crosses into Collection, Analysis or Visualization.

## Branch and daily-agent workflow (2026-12-07)

- `main` is the single active development and integration branch. Start each issue on a short-lived `issue-<n>` branch from current `main` and open a reviewed PR against `main`.
- `develop`/`development` are retired after being merged into `main`; preserve their history, never advance or synchronize them.
- `stable` is reserved for a future validated release Tomi explicitly declares. Production uses a validated release or a pinned commit.
- Agents must not commit directly to `main`, merge their own PRs without human review, or force-push shared branches. Run the existing gates and relevant tests before requesting review.
- One daily agent job per repository loads the repository-local canonical skill (`skills/laclaugpt/SKILL.md`) and the applicable `AGENTS.md` rules, runs bounded tasks with independent error handling, locks and idempotent run IDs, and reports outcomes without altering TOMI-LOCKED material.
