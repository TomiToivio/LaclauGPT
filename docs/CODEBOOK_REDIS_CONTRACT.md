---
document: docs/CODEBOOK_REDIS_CONTRACT.md
status: proposed
issue: 228
---

# Codebook over Redis: keys, versions and the editor contract

The private admin dashboard (Visualization, #424) edits the codebook; Redis distributes the **approved**
version to Collection, Analysis and Visualization. Git keeps public-safe templates and durable backups;
Redis is the operational channel, not the archive.

## Keys

Namespace by project so one Redis can serve several studies without collisions:

```
laclaugpt:{project}:codebook:active              -> version string, e.g. 2026-12-08.1
laclaugpt:{project}:codebook:{version}:yaml     -> the codebook text (format version 1)
laclaugpt:{project}:codebook:{version}:meta     -> JSON: codebook_id, version, sha256, approved_by, approved_at
laclaugpt:{project}:codebook:versions           -> list/set of known versions (history, not the pointer)
```

`{project}` is the study id (`ai26`), never a hostname or a person.

## One atomic pointer

Publishing is:

1. write `…:{version}:yaml` and `…:{version}:meta` in one `MULTI`;
2. validate the written text by reading it back and checking its sha256 against `meta`;
3. `SET …:active {version}` — the only operation that changes what modules consume.

A reader does `GET active`, then `GET {version}:yaml`; if the text is missing or the checksum fails it
treats the version as unavailable rather than falling back silently to an older one. A module therefore
never sees a half-written codebook.

## Version pinning

- Each job records `codebook_id` and `codebook_version` on every result (the field already exists in the
  Phase 1 annotation schema).
- A running job pins the version it started with; a publish mid-run affects the next job, not the current
  one.
- Rerunning an analysis is only reproducible against the pinned version, which is why the version is
  written into the result and never inferred.

## Availability and failure

| Situation | Behaviour |
| --- | --- |
| Redis reachable, active version valid | use it |
| Redis reachable, active version missing or checksum mismatch | fail the job with `codebook_unavailable`; do not silently use another version |
| Redis unreachable, `LACLAUGPT_CODEBOOK_FALLBACK` points at a validated local file | use the fallback, record `codebook_source: fallback` in the result |
| Redis unreachable, no fallback | fail closed |

Fail-closed is deliberate: a silently older codebook produces results that look current and are not.

## Who may write

- Only the private admin host, through the dashboard's server-side API. The editor is not a public page
  and Redis is not exposed beyond the private network.
- A publish requires an authenticated administrator, a validated codebook (the same checks as
  `scripts/verify_codebooks.py`), and an explicit approval action with a reason.
- No credentials, private source lists or EP24 material in Redis values that are exported to Git.

## Rollback and history

Rollback is `SET active {previous_version}` after the previous version has been verified to still exist.
Because the yaml and meta of every version stay in Redis and in the private backup, rollback is a pointer
change, never a re-edit. Public Git keeps the schema, the empty example and project-agnostic templates; a
private, dated export keeps the operational versions for recovery.

## Import / export

- **Export**: the dashboard writes the active version as YAML (format version 1) for backup and for the
  private Git archive.
- **Import**: a reviewed YAML file can be loaded as a *new* version; it never overwrites an existing
  version string, and it must pass validation before the pointer moves.

## What this contract does not decide

Whether a codebook may be edited while collection is running (the pinning rule above answers it for
results, not for the editor's UX); who the administrators are; and how backups are retained. Those are
owner decisions, recorded in the issue that implements the editor.
