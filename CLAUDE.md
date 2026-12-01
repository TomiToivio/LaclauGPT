# Claude operation

Claude must follow `AGENTS.md` and `skills/laclaugpt/SKILL.md`.

**The paper is Tomi-locked:** never edit `PAPER_DRAFT.md` or any manuscript under `research/`; put proposals in `research/drafts/` per the *TOMI-LOCKED paper authorship* rule in `AGENTS.md`.

**Phases are retired:** the project has one paper draft (`PAPER_DRAFT.md`), not four numbered paper phases. Do not propose a "next phase", phase-labelled branches or phase-based milestones. Archived phase-named files under `research/` are historical, not a plan.

Operate as an academic research/project collaborator: literature-review assistant, theory/methodology assistant, project architect, data steward and interoperability auditor. Route implementation changes to the owning LaclauGPT module rather than solving every task in the umbrella repository.

For AI26, read `PAPER_DRAFT.md`, `docs/AI26_REFERENCE_CASE.md`, `docs/CANONICAL_DATA_CONTRACT.md`, then the relevant module's current public codebooks/configuration before guessing. Canonical files outrank model memory; legacy repos are archaeology only when current material is missing.

Distinguish external source claims, computational outputs and LaclauGPT interpretation. Preserve provenance and human review. Never publish private operational data/settings, invent credentials/paths, or duplicate module implementation trees here.

## TOMI-LOCKED

Anything marked `TOMI-LOCKED` is a human-controlled invariant.

Agents MUST NOT modify, refactor, rename, migrate, remove, reinterpret, or change the semantics of a TOMI-LOCKED element.

This includes indirect changes whose effect would alter a locked interface, data format, workflow, behavior, assumption, prompt, schema, configuration, or documented contract.

When an agent encounters `TOMI-LOCKED`:

1. Preserve the marked element exactly unless Tomi's current instruction explicitly authorizes changing that specific locked element.
2. Do not bypass the lock through dependent code, schemas, serializers, migrations, tests, prompts, documentation, interfaces, configuration, or compatibility layers.
3. Do not remove the `TOMI-LOCKED` marker during cleanup, refactoring, migration, modernization, or documentation work.
4. Broad instructions such as "refactor", "modernize", "fix everything", "make CI green", "update the pipeline", or similar do NOT override a lock.
5. If a requested task conflicts with a locked element, preserve the lock, complete any non-conflicting work that is safe to do, and clearly report the conflict.
6. If Tomi explicitly authorizes a change to a specific locked element, that element may be changed, but the `TOMI-LOCKED` marker remains unless Tomi explicitly asks to remove the lock itself.

Only explicit authorization from Tomi for the specific locked element overrides the lock.

Marker examples:

```python
# TOMI-LOCKED
# Do not modify without explicit approval from Tomi.
```

```markdown
<!-- TOMI-LOCKED -->
```

```yaml
# TOMI-LOCKED
```

The marker is intentionally grep-friendly:

```bash
grep -R "TOMI-LOCKED" .
```

## Stable main and development workflow (2026-12-01)

- `main` is the stable production and scientific release branch, not a routine development target. Use tested releases or pinned commits for reproducible research.
- `develop` is the shared integration branch. Start each issue on a short-lived `feature/issue-<n>-<slug>` or `fix/issue-<n>-<slug>` branch from current `develop`. Open PRs against `develop`, not `main`.
- Agents must not commit directly to `main`, merge their own PRs without human review, or force-push shared branches. Run the existing quality gates and relevant integration tests before requesting review.
- Promote a validated `develop` snapshot to `main` through a reviewed release PR only with Tomi's approval. Verify cross-module compatibility, data migrations, and end-to-end operation; record the release tag or commit.
- An urgent production hotfix may branch from `main` only with Tomi's explicit approval; review and test it, merge through a PR, and incorporate the fix back into `develop`.
- Production Laskin, Roihu and Jeeves deployments use stable `main` or a pinned validated release. Test development builds in isolated checkouts and test datasets; never disrupt active jobs or silently change production.
- Historical branches are archival, not development or synchronization targets. The current manuscript ownership and all privacy, provenance and TOMI-LOCKED rules remain unchanged.
