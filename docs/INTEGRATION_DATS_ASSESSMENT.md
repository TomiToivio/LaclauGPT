---
document: docs/INTEGRATION_DATS_ASSESSMENT.md
status: research assessment — no implementation
issue: "#265"
upstream: https://github.com/uhh-lt/dats
upstream_commit: 25ac4d211356
upstream_date: 2026-12-02
upstream_licence: Apache-2.0
accessed: 2026-12-09
owner: Tomi Toivio
---

# DATS: annotation workbench, review, timelines — what transfers and what does not

Assessment for #265. The Discourse Analysis Tool Suite (DATS, University of Hamburg) is a collaborative
web application for managing, searching, annotating, analysing and interpreting research material. It is
the closest existing system to the part of LaclauGPT that is *not* theory: the coding surface, the review
loop, and the researcher's notes.

Read at commit `25ac4d211356` (2026-12-02). Licence verified twice: `LICENSE` is Apache-2.0 and
`backend/pyproject.toml:16` declares `license="Apache-2.0"` with `license-files = ["../LICENSE"]`.

**Bottom line:** the annotation *tool* is not what we need to import; the **exchange format** and three
specific mechanisms are — per-entity export/import, inter-annotator agreement, and concept-over-time
windows. We already have a review-state model that is stricter than DATS's; the gap is that almost nothing
enforces it, and DATS has the workflows that would.

## 1. Stack (verified from the repository)

| Component | Where | Consequence for us |
|---|---|---|
| FastAPI backend, SQLAlchemy, Postgres | `backend/src/`, `backend/src/repos/db/sql_repo.py` | not adoptable; ours is Mongo/SQLite + Python packages |
| RQ worker pool over Redis (CPU/API/GPU queues) | `backend/src/repos/redis_repo.py` | we have Redis + a different job model |
| Weaviate vector store | `backend/src/repos/vector/weaviate_repo.py` | we do not adopt a vector DB |
| Elasticsearch text search | `backend/src/repos/elastic/elastic_repo.py` | search is Mongo-native for us |
| Ray Serve ML models (spacy, clip, coref, detr, glotlid, quote, whisper) | `backend/src/repos/ray/ray_repo.py` | external service per model; not our architecture |
| vLLM (OpenAI-compatible) for LLM + embeddings | `backend/src/repos/llm_repo.py` | we already call OpenAI-compatible endpoints |
| Docling for document conversion | `backend/src/repos/docling_repo.py` | out of scope |
| React/Vite front end, OpenAPI-generated client | `frontend/src/api` | not adoptable |

DATS documents itself as Docker-first (`docker/`, `justfile`), which the issue rules out. None of the stack
is a candidate; the value is in the domain modules below.

## 2. Feature-to-code matrix

Twenty-six modules under `backend/src/modules/`, each with a consistent `*_dto.py` / `*_endpoint.py` /
`*_service.py` / `*_crud.py` shape:

| Module | Path | What it does | Our counterpart | Decision |
|---|---|---|---|---|
| `eximport` | `modules/eximport/` | per-entity export and import: `sdocs`, `codes`, `sent_annotations`, `span_annotations`, `bbox_annotations`, `tags`, `memos`, `cota`, `whiteboards`, `prompts`, `project_metadata`, `timeline_analysis`, `experiments`, `folder`, `user` | `integrations/interoperability.py::import_dats_document` (documents only) | **interop** — the anchor |
| `agreement` | `modules/agreement/` | inter-annotator agreement computation | none | **adapt** — we have no agreement measure at all |
| `concept_over_time_analysis` | `modules/concept_over_time_analysis/` (`cota_service.py`, `cota_refinement_job.py`) | concept definitions → temporal occurrence → timeline | `network.py::fixed_windows` | **adapt** — compare definitions, do not copy code |
| `whiteboard` | `modules/whiteboard/` | graph canvas of research objects, edges, free text/shapes | `analytical_graph_export.py`, `portable_exchange.py` | **reject** as a component; **adapt the idea** of a researcher-authored graph layer |
| `simsearch` | `modules/simsearch/` | cross-modal similarity search over embeddings | `rag` retrieval | **reject** |
| `classifier` | `modules/classifier/` | trainable document classifiers | strategies + codebooks | **reject** |
| `llm_assistant` | `modules/llm_assistant/` (`strategies/`, `tasks/`) | LLM proposals as suggestions awaiting accept/reject | `strategies/` with `PROVISIONAL` state | **adapt the review contract**, reject the prompt content (ours is TOMI-LOCKED theory) |
| `document_sampler` | `modules/document_sampler/` | sampling strategies for documents | sampling decisions in study configs | **adapt** — our sampling is documented, not tool-supported |
| `duplicate_finder` | `modules/duplicate_finder/` | near-duplicate detection | `deduplicate_captures()` (exact identity only) | **adapt** later; near-duplicate is a real corpus problem |
| `search_annotate` | `modules/search_annotate/` | search results → annotation queue | `ai26_review_delta.py` | **reject** |
| `annoscaling` | `modules/annoscaling/` | (annotation scaling experiments) | none | **reject** — experimental |
| `perspectives` | `modules/perspectives/` | saved views over the corpus | dashboard surfaces | **reject** |
| `code_frequency`, `word_frequency`, `keyword_statistics`, `statistics`, `timeline_analysis` | `modules/*` | descriptive counts over codes/tokens/time | our statistics stage | **reject** — locked stage |
| `quotation_detection`, `coreference_resolution`, `object_detection`, `entity_annotations`, `tag_recommendation`, `rag`, `crawler`, `experiment`, `search_view` | `modules/*` | ML and UI features | multimodal repo / strategies | **reject** |

Two facts about DATS that the issue states correctly and that we should not work around: annotation is for
**text (span and sentence) and images (bounding boxes)**, and *"annotating audio and video documents
directly is not (yet) supported"* (README, Annotation section). Video/audio therefore reaches DATS as a
transcript or not at all. Our TikTok material is video-first, so a DATS round trip carries our transcripts
and frames, never the media.

## 3. What exists on our side

| Object | File | State |
|---|---|---|
| `Annotation`, `HumanReview`, `Producer`, `ExternalRef` | `LaclauGPT-Data-Analysis/src/laclaugpt_data_analysis/interoperability.py` | present |
| `provisional_ai_annotation()`, `import_dats_human_correction()` | `src/laclaugpt_data_analysis/dats_review.py` | present; 2 functions, 59 lines |
| `import_dats_document()` | `LaclauGPT-Data-Collection/src/laclaugpt_data_collection/integrations/interoperability.py:298` | documents only |
| `dats_review_view()`, `export_dats_review()` | `LaclauGPT-Data-Visualization/src/laclaugpt_visualization/interoperability.py:91,156`; documented in `docs/DATS_DNA_VISUALIZATION_INTEROPERABILITY.md` | **a review view and an annotation export already exist in Visualization** |
| `EvidenceSpan` with `start_char`/`end_char` and exactness | `src/laclaugpt_data_analysis/discourse_network/models.py` | present |
| `Codebook`, `CodebookEntry`, `validate_codebook`, `merge_codebooks`, `entries_fingerprint` | `src/laclaugpt_data_analysis/codebooks.py` | present |
| Strategy result envelope with `review_state` | `src/laclaugpt_data_analysis/strategies/contract.py` | present (see #822) |
| Agreement between coders | — | **absent** |
| Annotation import beyond documents | — | **absent** (export exists in Visualization, import does not) |

So the exchange is **outbound but not inbound**: Visualization can already render a DATS-shaped review view
and export our reviewed annotations (`dats_review_view()`, `export_dats_review()`, see
`LaclauGPT-Data-Visualization/docs/DATS_DNA_VISUALIZATION_INTEROPERABILITY.md`), and Data-Collection can
ingest a DATS *document*; what is missing is the inbound direction — reading a DATS project's per-entity
export — and an agreement measure. The baseline is better than this assessment's first draft assumed, and
the corrected picture is what the ticket order below reflects.

## 4. Decisions, in order of value

1. **Interop: implement the `eximport` entity contract.** DATS already separates export/import per entity
   (`codes`, `sent_annotations`, `span_annotations`, `memos`, `tags`, `cota`, …). A LaclauGPT ↔ DATS
   adapter should map: DATS `code` → our `CodebookEntry`; DATS sentence/span annotation → our `Annotation`
   with `EvidenceSpan`; DATS memo → `ResearchNote`; DATS accept/reject → `HumanReview`; DATS user → `Producer`.
   Nothing else needs to move. This is *format* interop, which does not create a licence obligation.
2. **Adapt: inter-annotator agreement.** We ask researchers to review machine proposals and we record
   `ValidationStatus`, but we never compute whether two coders agree. DATS's `agreement` module is the
   existing implementation of a standard idea; we should implement agreement on our own review records
   (Cohen's κ for two coders, Fleiss' κ for more, Krippendorff's α where the measure is ordinal) with our
   data, our denominators, and a citation. Code is not copied; the concept is.
3. **Adapt: concept-over-time windows.** `cota_service.py` defines concepts and counts their occurrence over
   time. Our `fixed_windows()` does the arithmetic but has no notion of a researcher-defined concept list
   with a refinement loop. The transferable idea is the *refinement step* (`cota_refinement_job.py`): a
   concept definition can be revised and the timeline recomputed, with the revision recorded. That maps
   onto our `PROVISIONAL` → `ACCEPTED` review chain.
4. **Reject: the workbench itself.** Ray, Weaviate, Elasticsearch, Postgres, Docker and a React client are a
   different deployment model, and adopting any of them would violate the non-Docker constraint in
   `docs/DEPLOYMENT_PROFILES.md` and ACDT#1.
5. **Reject: `llm_assistant` content.** Its prompt strategies are generic qualitative-assistance prompts.
   Our Phase 1/2 prompts are TOMI-LOCKED; nothing from DATS may enter them.

## 5. Licence and dependency assessment

- **Apache-2.0.** Compatible with our CC0 repositories in the sense that Apache-2.0 files may be included in
  a larger work under other terms **if** the licence text, `NOTICE` file (if any) and attribution are
  preserved and any modified files are marked. Because every decision above is `interop` or `reject`, no
  Apache-2.0 code enters our tree and no notice obligation arises. If a future ticket copies a file, it must
  be recorded in `NOTICE` and the file kept Apache-2.0.
- No runtime dependency is inherited: we do not run DATS, we only read and write its export files.
- The export format is JSON produced by `export_service.py`; re-implementing a reader for it is interop, not
  copying.

## 6. Methodological limits

Importing a DATS annotation means importing **someone's coding decisions**. Two consequences must be stated
wherever the data lands: the annotation is `PROVISIONAL` until a researcher accepts it here (our contract
already defaults to that), and its `Producer` must be the DATS user, not "LaclauGPT". A round trip that
loses the coder identity turns a human judgement into an anonymous fact.

Agreement is not validity: κ measures consistency between coders, not correctness of the codebook. Any
agreement figure we publish must be accompanied by the codebook version (`entries_fingerprint`) and the
sampling frame it was computed on, or it is not reproducible.

## 7. Test plan (synthetic)

| Test | Fixture | Assertion |
|---|---|---|
| Annotation import | Hand-built DATS export with 3 codes, 10 sentence annotations, 2 memos | 3 `CodebookEntry`, 10 `Annotation` with exact spans, 2 `ResearchNote`; offsets verified against the document text |
| Span integrity | Annotation whose offsets do not match the text | rejected, not silently shifted |
| Producer preservation | Export with two users | `HumanReview.reviewer` and `Producer.id` preserved per annotation |
| Status mapping | Accept/reject in DATS | `ACCEPTED`/`REJECTED` in ours, never `CANONICAL` |
| Agreement | Two synthetic coders, known κ (hand-computed) | computed κ equals the hand value to 1e-9 |
| Agreement edge cases | one coder, all-agree, all-disagree, missing items | documented behaviour, no division by zero |
| COTA windows | concept list + dated documents | window counts match a hand-computed table |
| Export → DATS → import | round trip | no invented coder, no promoted status |

## 8. Proposed incremental tickets

| # | Ticket | Size | Depends on |
|---|---|---|---|
| A | DATS annotation/memo/code import adapter over `eximport` entities (extend `dats_review.py`) | M | — |
| B | Export of our reviewed annotations in the same shape | M | A |
| C | Inter-annotator agreement (κ/α) over our review records, with unit tests | S | — |
| D | Concept-over-time refinement: versioned concept list + recompute, mapped to review states | M | — |
| E | Near-duplicate detection spike on the corpus (DATS `duplicate_finder` as prior art) | S | — |
| F | Sampling-frame documentation fields in study config (DATS `document_sampler` as prior art) | S | — |

C is independent and cheap and closes a real gap; A/B are the interop core; D is the one with genuine
methodological content for the discourse work.

## 9. What this document does not claim

- DATS was not installed or executed. All statements are about source at `25ac4d211356` and its README.
- It does not claim DATS's agreement implementation is statistically correct; we will implement from the
  methodological literature and use DATS only as evidence that the workflow exists.
- The claim that DATS cannot annotate audio/video directly is DATS's own README statement, not a test
  result.
---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT. The tickets proposed here are proposals and require
human approval of scope before any implementation.
