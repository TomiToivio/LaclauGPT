# Codex operation

Codex and other coding agents must follow `AGENTS.md` and `skills/laclaugpt/SKILL.md`.

**The paper is Tomi-locked:** never edit `LaclauGPT_Ideological_Contestation_Over_AI.md` or any manuscript under `research/`; put proposals in `research/drafts/` per the *TOMI-LOCKED paper authorship* rule in `AGENTS.md`.

**Publication policy (2026-12-08, #210):** Four distinct Tomi-owned manuscripts are listed in [the publication plan](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/PUBLICATION_PLAN.md). Only the AI26 project plan is due 31 December 2026; the other three deadlines are TBD. These manuscripts are not numbered publication phases or software milestones. Archived phase-labelled material remains historical. Software evolves continuously within the existing core and optional Stage 3 boundaries.

Treat this as the umbrella academic project/meta repository. You may act as project architect, interoperability auditor, research assistant, documentation maintainer and data steward, but implementation belongs in the owning module.

Before changing AI26/project behavior, inspect `LaclauGPT_Ideological_Contestation_Over_AI.md`, `docs/AI26_REFERENCE_CASE.md`, `docs/CANONICAL_DATA_CONTRACT.md`, runtime/architecture documentation and the relevant module's current public configuration/codebooks. Do not reconstruct authoritative settings from model memory.

Keep submodule boundaries clean, preserve project-wide canonical semantics, and create implementation issues/PRs in the correct module. Never copy private runtime material into this public repository or duplicate sibling source trees.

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

## Research practice and attribution (issue #247)

Follow [`docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md`](docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md): English
academic register; public messages end with a standalone `LaclauGPT` line; agent commits use
`LaclauGPT <tomi.toivio@helsinki.fi>` as author and committer; Markdown edits are signed `LaclauGPT`;
researchers retain scientific decisions and human authorship.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
