---
document: codebooks/README.md
status: canonical
format_version: "1"
owner: Tomi Toivio
---

# Codebooks: one human-readable format for Collection, Analysis and Visualization

A codebook is the controlled vocabulary a LaclauGPT module reads: stable identifiers, plain-language
labels and definitions, coding guidance, examples and references. This directory holds the **format**
and the **shared codebooks**; each module keeps its settings (storage, dashboard tabs, model options,
credentials) separate.

Two versions are distinct and both are required:

- **`format_version`** — the shape of the file (this document). Bumping it is a migration.
- **`version`** — the content of one codebook (its date). Bumping it is an edit, not a migration.

A module that cannot load a file must refuse rather than guess. A module that loads it must report which
`codebook_id` and `version` it used, in the record, the analysis result and the dashboard.

## 1. File shape

```yaml
codebook_id: ai26                  # stable project/study id
format_version: "1"                # this document
version: "2026-12-08"              # content date
title: AI26 — Finnish parliamentary arena
project: ai26
description: >-
  What this codebook is for, in two or three sentences.
supersedes:                        # optional; the previous version, so earlier results stay readable
  path: LaclauGPT-Data-Analysis:codebooks/public/ai26_v2.yaml
  version: "2026-12-08"
scope:                             # optional; what the study currently collects/processes
  arenas: [parliamentary]          # only these arenas are active
  pause_other_arenas: true         # out-of-scope sources are paused, never deleted
entries:                           # the vocabulary
  - kind: sign
    ...
```

Unknown top-level keys are allowed, so a module may carry its own section (`sections:`) without breaking
the others. Validation checks the required keys and the entry shape, not the module-specific sections.

## 2. Entries

Every entry has `kind`, `id` and `english`; `finnish` is optional but required for `kind: sign` in this
project, because a Finnish parliamentary study that cannot say what a term is called in Finnish is not
sharing one vocabulary.

| field | rule |
| --- | --- |
| `kind` | one of `sign`, `formation`, `topic`, `actor_role` (extend only through a format bump) |
| `id` | stable, lowercase `snake_case`, unique across the file; **never** translated or renamed between languages |
| `english` / `finnish` | object with `label` (or `signified` for signs) and `definition`; optional `wikipedia`, `aliases` |
| `provenance` | `public-paper`, `public-theory`, `researcher`, or `model`; `model` entries stay `state: discovered` |
| `state` | `PROVISIONAL` (default) or `CANONICAL`; promotion is a human act, never a model's |

Ids are the contract. Labels may change; ids may not, without a version bump and a migration note.

## 3. `kind: sign`

Saussurean sign: an observable **form** (signifier) linked to a **concept** (signified). For a multimodal
study, the form is a semiotic resource in context (van Leeuwen, *Introducing Social Semiotics*, 2005,
pp. 3–4), not a string in isolation.

```yaml
- kind: sign
  id: artificial_intelligence
  english:
    signified: Artificial intelligence
    definition: "Artificial intelligence is the most important empty signifier in the AI26 study."
    wikipedia: https://en.wikipedia.org/wiki/Artificial_intelligence
    signifiers:
      symbols: ["artificial intelligence", "super intelligence"]
      indices: []
      icons: []
  finnish:
    signified: Tekoäly
    definition: "Tekoäly on tärkein tyhjä merkitsijä AI26-tutkimuksessa."
    wikipedia: https://fi.wikipedia.org/wiki/Teko%C3%A4ly
    signifiers:
      symbols: ["tekoäly"]
  candidates: [empty_signifier]      # a candidate function, not a finding
  stages: [collection, phase1]
```

- **Where a Wikipedia article exists**, its language-specific title is the label and its URL is the
  reference for that label. Do not invent titles: if no article exists, omit `wikipedia`.
- **Signifiers are grouped** under `icons`, `indices` and `symbols` (Peirce's trichotomy, as van Leeuwen
  presents it). Symbols will be the most common in this corpus.
- **Collection** may use linguistic forms as keywords or search queries. **Phase 1** records the matched
  form and its location in the source. **Visualization** displays the selected language's label for the
  shared id.
- **`candidates`** records what the sign *may* later turn out to be (floating signifier, empty signifier).
  A keyword match alone never establishes that the term functions as one in a particular speech.

## 3b. `kind: concept` — an ontology term (Phase 1)

A `concept` is a term of the analytical vocabulary itself — the things an annotator is asked to recognise —
as opposed to a formation, which is a provisional aggregation label. Phase 1 terms (`sign`, and whatever
Tomi agrees next) are concepts.

```yaml
- kind: concept
  id: sign
  english: {label: Sign, definition: "..."}
  finnish: {label: Merkki, definition: "..."}
  sources:
    - {citation: "van Leeuwen (2005), Introducing Social Semiotics", locator: "p. XX"}
  evidence_requirements: "..."
  coding_guidance: "..."
  must_not_license: "..."
```

At least one `sources` entry with a verified locator is required: a concept without a citation is an
agent's invention, and this project does not add theory on its own. `examples`, `counterexamples`,
`relations` and `must_not_license` are strongly recommended — the counterexamples are where ambiguity is
made visible instead of quietly resolved.

## 4. `kind: formation`

A provisional sensitising concept for aggregation and retrieval, never an actor's ideology.

```yaml
- kind: formation
  id: accelerationist
  english: {label: Accelerationist, definition: "..."}
  finnish: {label: Kiihdytysajattelu, definition: "..."}
  aliases: [accelerationism, e/acc]
  provenance: public-paper
  state: PROVISIONAL
```

## 5. Scope, activation and pausing

`scope.arenas` is the **only** switch that decides what a study processes. Collection applies it to the
source manifest (a feed/web/account row whose `arena` is not in scope is paused), Analysis applies it to
queued and backlog records, Visualization applies it to what it renders.

Pausing is not deletion:

- the source keeps its configuration row (with `paused: true` written by the runtime overlay, not by
  editing the codebook);
- already collected records and queued jobs are retained;
- resuming is removing the arena from `scope.pause` — no migration, no code change.

Arena membership follows the **public role and context of the source** (#666). An MP's AI policy video and
an Eduskunta API speech both qualify as parliamentary; a lab's announcement does not.

## 6. Validation

`scripts/verify_codebooks.py` checks every codebook in this directory against `schemas/codebook.v1.schema.json`
and the rules above (unique ids, required bilingual definitions for signs, `model` entries not marked
`CANONICAL`, Wikipedia URLs well-formed). CI runs it. A module may run it too, before loading.

## 7. Adding a codebook or a version

1. Copy the previous version, change `version`, and record it in `supersedes`.
2. Edit entries; never change an existing `id` to fix a label.
3. Run `python scripts/verify_codebooks.py`.
4. Open a reviewed PR. A content change is a scientific change: state it in the PR body and keep the
   previous file in place, because earlier results were coded with it.


## AI26 v5 research topics (#309)

[ai26.v5.yaml](ai26/ai26.v5.yaml) preserves v4 and adds 37 discovered bilingual topic entries. Each has a research question, definitions, aliases and provenance. The data-centre topic links to the existing sign rather than replacing it. The topic identifiers are not entity identifiers or formation assignments. Research questions are optional metadata; do not activate retrieval or change analysis prompts without module review. Keep the existing deployment pin until tested and approved. Background reading leads require source verification; they are not evidence of prevalence. Operational source lists and literature notes remain private.

For validation, run `python scripts/verify_codebooks.py` and compare against v4; confirm all 37 questions remain bilingual, identifiers are unique, and all new entries have discovered status. Test Finnish morphological matching, ambiguous terms and multiple topic matches in the owning module before activation. Measure coverage separately by arena and language using a documented sample and denominator.

Collaboratively edited by the collective intelligence assemblage Tomi Toivio + LaclauGPT + Language + Internet.

LaclauGPT
