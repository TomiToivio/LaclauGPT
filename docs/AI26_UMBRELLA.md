# AI26 as the umbrella programme

Owner directive, 2026-12-10: *"Treat AI26 as an umbrella project including EP24 and FI27. We will use it to
reprocess the EP24 dataset and other old datasets."*

## What that changes

AI26 stops being "the AI-contestation corpus" and becomes the **programme** under which several studies run on one
pipeline. Three consequences, in order of importance:

1. **One pipeline, several cases.** The pipeline is not per-project code; the *study* is a case configured into it.
   A case declares its frame (time window, languages, arenas, inclusion rules), its codebook revision and its data
   class. Two cases may share a store and must never share a frame silently.
2. **The store stops being "the AI26 database".** It holds records belonging to different studies, distinguished by
   project identity and provenance. Any query that omits project scoping is now a bug, not a convenience — the same
   failure the RAG scope work (#825) closed for retrieval.
3. **Legacy data becomes first-class input rather than archaeology.** EP24's 2024 material and other older corpora
   can be reprocessed through the current workflow, which is the point of the directive — but reprocessing is a
   **secondary use** under the data-steward protocol, with its own recorded permission.

## The cases

| case | what it covers | data class | home |
|---|---|---|---|
| **AI26** | contestation over AI: elite, grassroots, parliamentary arenas, 2025– | C1/C2 | shared store; public aggregate exports only |
| **FI27** | the Finnish national arena, merged *into* AI26 as a within-study partition with its own provenance tag | C1/C2 | same store, distinct project identity |
| **EP24** | the 2024 European Parliament election corpus (TikTok/Instagram, ten countries), legacy and reprocessing | **C2/C3 restricted** | **`LaclauGPT-Private` only** |

EP24's restriction is not a preference. No EP24 record, count, identifier, dataframe slice or derived export may
appear in a public repository, an issue, a report or a prompt. What may be public is the *mechanism*: schemas,
protocols, synthetic fixtures and aggregate statements approved for release.

## What "one programme" does not mean

- **It does not mean one frame.** A case's inclusion rules are its own; merging frames is how a coverage figure
  becomes uninterpretable.
- **It does not mean one data class.** The umbrella inherits the strictest applicable rule per record, and EP24 sets
  the floor for anything it touches.
- **It does not mean pooling in reporting.** A cross-case result is a comparison, and comparisons state their case
  definitions; they are not a bigger N.

## Operational implications already in place

- Records carry `project_id`; retrieval fails closed without a scope (`#825`).
- Studies are cases, not arena samples: FI27 enters AI26 as a partition, not as extra rows without provenance.
- Codebooks are versioned per case, and the audit gate (`tools/codebook_audit.py`) reports signed share per
  codebook rather than for "the codebook" in aggregate. It runs against the shared codebooks in the shape they
  actually have, and its recorded baselines are the measurement: in `ai26.v6` all 60 entries carry a definition,
  and none can record a scope, an authority id, a validity bound or a reviewer. That is the gap a v2 entry closes,
  stated as four numbers instead of an adjective.

## What a reprocessing run must record

1. the source case and the frame it was collected under, with its original inclusion rules — not reinterpreted;
2. the permission for secondary use, naming who granted it and when;
3. the transformation chain from legacy fields to current schema, with unmapped fields listed rather than dropped
   silently;
4. the codebook revision applied, and which legacy labels were treated as aliases rather than definitions;
5. the output class, which is the higher of source class and any new sensitivity introduced by linking.

LaclauGPT

Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.
