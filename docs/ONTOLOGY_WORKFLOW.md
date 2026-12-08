---
document: docs/ONTOLOGY_WORKFLOW.md
status: canonical_process
issue: 228
owner: Tomi Toivio
---

# Term-by-term ontology workflow (Phase 1: multimodality)

The ontology is built **one term at a time**, and each term must exist in every representation before the
next one starts. Tomi defines and reviews the terms; the agent translates an agreed term into consistent
documentation and implementation.

**No theory is added by the agent.** A term enters only with the sources Tomi supplies — for Phase 1, the
social-semiotic canon (van Leeuwen, *Introducing Social Semiotics*; Kress & van Leeuwen, *Reading Images*;
Kress, *Multimodality*; and the populism application). Discourse-theoretical, assemblage-theoretical or
systems-theoretical vocabulary does **not** belong in Phase 1 unless Tomi puts it there.

## The eight steps (from #228)

| # | Step | Artefact | Owner |
| --- | --- | --- | --- |
| 1 | Tomi supplies the term, definition, sources, intended analytical meaning | this issue / a comment | Tomi |
| 2 | Agree the stable id, definition, labels (EN/FI), examples, counterexamples, allowed relations, evidence requirements; name ambiguities instead of resolving them silently | the term's review thread | both |
| 3 | Glossary entry with references and coding guidance | `docs/GLOSSARY.md` | agent |
| 4 | Codebook entry (`kind: concept`) in the shared format | `codebooks/<project>/` | agent |
| 5 | System-prompt alignment (only where prompts are not TOMI-LOCKED) | the module's prompt files | agent, reviewed |
| 6 | Structured output schema + validation | `schemas/phase1-annotation.v1.schema.json` and the module's models | agent |
| 7 | Graph schema mapping (node/relationship, properties, constraints) | `docs/DISCOURSE_GRAPH_SCHEMA.md` section | agent |
| 8 | End-to-end test on synthetic examples, change note, request Tomi's review | test + PR | agent |

A term is **not done** if it exists only in the glossary. Equally, a term is not done if the code calls it
something the glossary does not define.

## The term record (what step 2 must settle)

| Field | Question it answers |
| --- | --- |
| `id` | stable snake_case identifier, never translated |
| `english.label` / `finnish.label` | what the term is called in each language |
| `definition` | what it means *for this study*, in one or two sentences |
| `sources` | citation + locator for every claim in the definition (page or section, verified) |
| `examples` | one or two instances that clearly are the term |
| `counterexamples` | one or two that are not, and why — this is where most ambiguity lives |
| `relations` | which other term ids it may legitimately be linked to, and with what relationship |
| `evidence_requirements` | what must be visible in the material for an annotation to count |
| `coding_guidance` | how an annotator (human or model) should decide, including abstention |
| `must_not_license` | the inference the term must never be used to make |
| `status` | `draft` until Tomi agrees; `agreed` afterwards |

## Where the term lives

```
docs/GLOSSARY.md                     human-readable entry + sources + guidance
codebooks/<project>/<version>.yaml   machine entry, kind: concept
schemas/phase1-annotation.v1.json    the annotation a coder produces for it
docs/DISCOURSE_GRAPH_SCHEMA.md       node/edge mapping for the same id
<module>/prompts/…                   prompt wording, only where not TOMI-LOCKED
```

All five use the **same `id`**. Labels may change; ids may not.

## Review gate

Nothing is published past step 4 until Tomi has read the entry and said it is right. After step 8 the term
is frozen for the running codebook version; a later change is a new codebook version, never an in-place
edit.

## Current terms

| Term | Status | Codebook version | Notes |
| --- | --- | --- | --- |
| *(none yet)* | — | — | Tomi writes the first entry |
