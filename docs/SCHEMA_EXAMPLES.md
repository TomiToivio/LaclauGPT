# Public examples, schemas and the tool documentation behind them

**Status:** index of every publication-safe example in this repository, with the upstream specification each
one follows ([#244](https://github.com/TomiToivio/LaclauGPT/issues/244)).
**Rule:** an example here is invented, secret-free and reproducible. It is not a sample of research data.

A public example is a promise: *this is the shape of the record, and you can check it without our data.* That
promise only holds if the example also names the tool whose specification it follows, so a reader who does not
use our code can still read our objects. This page is that index, plus a walkthrough that follows one
synthetic record from collection to annotation to a rendered view.

Checked by `scripts/verify_schema_examples.py` (runs in CI): every path on this page must exist, the four
tool documentation links must be present, and the trace below must still validate.

## 1. The tools, and the documentation that defines them

| Layer | What LaclauGPT uses it for | Upstream documentation | LaclauGPT profile |
| --- | --- | --- | --- |
| **RDF / Linked Data** | Optional semantic interchange: canonical records and analysis results materialised as triples, never as the source of truth | [RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/) · [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/) · [SHACL](https://www.w3.org/TR/shacl/) | `schemas/laclaugpt-rdf-profile.ttl`, `schemas/laclaugpt-rdf.shacl.ttl`, `schemas/laclaugpt-context.v1.jsonld`, `docs/RDF_APPLICATION_PROFILE.md` |
| **MongoDB** | Durable storage of collection records under a JSON Schema validator; Redis and S3-compatible storage sit beside it, not inside it | [MongoDB documentation](https://www.mongodb.com/docs/) · [Schema validation](https://www.mongodb.com/docs/manual/core/schema-validation/) | `schemas/mongodb_source_record_v1.json`, `docs/MONGODB_SOURCE_RECORD_CONTRACT.md` |
| **FalkorDB** | Optional graph store for the discourse-graph projection, disabled unless a project enables it | [FalkorDB documentation](https://docs.falkordb.com/) | `docs/DISCOURSE_GRAPH_SCHEMA.md`, `fixtures/knowledge_graph/` |
| **Pydantic** | Typed models for canonical records and analysis output; the same objects the JSON Schemas describe | [Pydantic documentation](https://docs.pydantic.dev/) | `schemas/research-record.schema.json`, `schemas/acdt_result.v1.schema.json`, and the module models they mirror |

Two constraints follow from this table. RDF, MongoDB and FalkorDB are **adapters**: the canonical object stays
the source of truth, and a storage choice never changes record semantics
(`docs/CANONICAL_DATA_CONTRACT.md`, `docs/STORAGE_BACKEND_CONTRACT.md`). And a Pydantic model or a JSON Schema
is a contract only when the other side can validate it — which is why each of these has a validator under
`scripts/` and a CI step, not just a document.

Implementation lives in the modules: Data Analysis carries the `rdf` extra (`rdflib`, `pyshacl`) and the
optional `falkordb` extra, and its phase models are the Pydantic side of the contract. This repository
publishes the profile and the examples, not a second implementation.

## 2. Every public example, by directory

| Path | What it is | Follows |
| --- | --- | --- |
| `fixtures/cross_module/canonical_parity_v1.json` | The Collection → Analysis → Visualization parity fixture: one synthetic record with multimodal-shaped content, an evidence-linked analysis object, provenance stages and provisional review state | `docs/CANONICAL_DATA_CONTRACT.md` |
| `fixtures/cross_module/README.md` | The invariant list each module must preserve, and which module checks what | `docs/CANONICAL_DATA_CONTRACT.md` |
| `fixtures/cross_module/ai26_arena_v1.json`, `fixtures/cross_module/ai26_arena_cases_v1.json` | Synthetic arena definitions and the boundary cases that must be refused or classified | `docs/AI26_ARENA_CONTRACT.md` |
| `fixtures/acdt/*.json` | Six synthetic AC/DT result objects exercising different methods (`laclau_theoretical_output`, `hashtag_ecosystem`, `ep_actor_topic_sna`, `multimodal_timecoded`, `manifesto_scaling_emotion`, `tweet_peak_close_reading`). Two declare `acdt-result/1.0` and validate against the current schema; the other four are deliberately **legacy-shaped inputs** that must survive the compatibility adapter — see the rule below | `schemas/acdt_result.v1.schema.json`, `docs/ACDT_METHOD_CONTRACT.md` |
| `fixtures/knowledge_graph/example.jsonld`, `nodes.csv`, `edges.csv` | The discourse graph as JSON-LD with a node/edge export, using `w3id.org` demo IRIs | `schemas/laclaugpt-context.v1.jsonld`, `docs/DISCOURSE_GRAPH_SCHEMA.md` |
| `fixtures/interoperability/rdf_profile_example.ttl` | The RDF profile applied to one synthetic post, with provenance and schema.org typing | `schemas/laclaugpt-rdf-profile.ttl`, [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/) |
| `fixtures/interoperability/dats_roundtrip.json`, `fixtures/interoperability/dna_roundtrip.json` | Interchange round trips for DATS and DNA metadata, kept beside the RDF example | `docs/INTEROPERABILITY_SPEC.md` |
| `docs/examples/ai26-ideologies.example.yaml` | A synthetic AI26 sampling profile: strata, arenas and source groups with no real watch list | `docs/AI26_ARENA_CONTRACT.md` |
| `codebooks/ai26/`, `codebooks/examples/` | Public codebooks and their synthetic examples | `schemas/codebook.v1.schema.json` |
| `schemas/research-record.schema.json`, `schemas/phase1-annotation.v1.schema.json`, `schemas/social-semiotic-preanalysis.v1.schema.json` | Canonical record, annotation and Stage 1 pre-analysis shapes | `docs/CANONICAL_DATA_CONTRACT.md` |
| `schemas/mongodb_source_record_v1.json` | The MongoDB validator for source records (17 required keys, null for unavailable) | `docs/MONGODB_SOURCE_RECORD_CONTRACT.md` |
| `schemas/distributed-project.schema.json`, `schemas/distributed-run.schema.json`, `deploy/ai26-distributed/*.example.json` | Distributed deployment profiles: role, services, backend environment names | `docs/DEPLOYMENT_PROFILES.md` |
| `schemas/messaging-task.schema.json` | Optional Redis messaging/task envelope | `docs/MESSAGING_TASK_QUEUE.md` |
| `schemas/laclaugpt-rdf-profile.ttl`, `schemas/laclaugpt-rdf.shacl.ttl`, `schemas/laclaugpt-context.v1.jsonld`, `schemas/rdf-project-settings.v1.schema.json` | The RDF profile, its SHACL shapes, the JSON-LD context and the project switch | `docs/RDF_APPLICATION_PROFILE.md` |
| `schemas/acdt_method_registry.v1.yaml` | Registered analysis methods with their interpretation mode | `docs/ACDT_METHOD_CONTRACT.md` |
| `schemas/ai26_arena_v1.json` | The public arena schema | `docs/AI26_ARENA_CONTRACT.md` |
| `schemas/ontology_crosswalk.v1.yaml` | Every RDF-profile term mapped to an external vocabulary, or kept local with a stated reason; checked by `scripts/verify_ontology_crosswalk.py` in CI | `docs/ONTOLOGY_CROSSWALK.md` |
| `schemas/nhi_attribution.v1.schema.json` | One attributed capacity claim about a non-human system, with claimed evidence, verbatim span and review state; three conditional rules refuse a denied claim as a verified capability, a speculatively anomalous referent as verified at all, and a signifier role without its evidence | `docs/topics/NHI_CONTESTED_SIGNIFIERS.md` |
| `schemas/laskin-service-ports.json` | Declared service ports for a deployment (no hosts, no credentials) | `scripts/verify_reported_ports.py` |
| `schemas/codebook-entry.v2.schema.json` | One codebook entry whose aliases carry language, scope and validity, with explicit provenance and review state; validated by `tools/entity_resolution/codebook.py` | `docs/DATA_STEWARD_PROTOCOL.md` |
| `schemas/lg-source.v1.schema.json` | Private evidence view for the two scientific phases: access, account, provenance, tags, context, legacy and the Phase 1/Phase 2 sections as one record | [`docs/ontology/UNIFIED_LAYERS.md`](ontology/UNIFIED_LAYERS.md) |
| `schemas/ontology_layers.v1.yaml` | The three-layer ontology contract: what each layer may and may never assert, the Schema.org term and destination for every captured field, the spaCy interop map and the assertion unit; enforced by `scripts/verify_ontology_layers.py` | [`docs/ontology/UNIFIED_LAYERS.md`](ontology/UNIFIED_LAYERS.md) |

| `schemas/ai26_parliamentary_layers.v1.yaml` | Draft machine-readable layered parliamentary-context and NGO-arena configuration (AI26); captures the agreed #321 design so codebooks, prompts and tests validate against one surface | `docs/LAYERED_CONFIGURATION_AND_IMAGINARIES.md` |

### The fixture set is two-sided on purpose

A compatibility contract has an input side and an output side, and the fixtures have to cover both. Two of the
six AC/DT fixtures declare `acdt-result/1.0` and are validated against `schemas/acdt_result.v1.schema.json`.
The other four carry no `schema_version`: they are the legacy shapes — manifesto scaling with sentiment,
temporal hashtag peaks, an EP-style actor/topic/SNA result, timecoded transcript/OCR/frame evidence — that a
reader's old export still has. Their job is to prove that the adapter normalises them without losing source
identity, provenance or methodological semantics, which is why they are *not* made schema-conformant: rewriting
them to fit the schema would delete the test. `scripts/verify_schema_examples.py` checks that both sides still
exist and that the current-schema side still validates.

## 3. Trace one synthetic record end to end

The record is invented. Its URL is `example.invalid`, its codebook is `synthetic-codebook`, its model provider
is `fake`. That is deliberate: the trace has to work on a machine with no network and no research data.

```bash
python scripts/verify_cross_module_fixture.py     # parity invariants, all adapters
python scripts/verify_schema_examples.py          # this page vs the files on disk, plus the trace
```

What the trace asserts, and why each step matters:

| Step | Field | Why a reader should care |
| --- | --- | --- |
| Collection | `source_url`, `source_native_ids`, `source.raw_metadata` | Identity survives normalisation and every storage round trip. If this drifts, two modules count one post twice or lose the original. |
| Collection | `provenance[stage=collection]` | The record can say when and by what it was acquired. |
| Processing | `content.transcripts` / `ocr` / `frames` / `media_references` | Multimodal derivatives are optional and are references, not embedded media. |
| Analysis | `analysis.codebook_refs`, `analysis.model_runs` | A label can be traced to a codebook version and a model. A label without these is an assertion. |
| Analysis | `analysis.analysis_objects[].epistemic_type`, `.review_status` | The object says what kind of claim it is (`CANDIDATE_INTERPRETATION`) and that a human has not accepted it (`PROVISIONAL`). |
| Analysis | `analysis.uncertainty[]` | Uncertainty is data, not a footnote. |
| Review | `review.status` | Human adjudication is a field, and nothing in the pipeline may promote it silently. |
| Visualization | the same fields, read generically | A view renders the record without a project-specific adapter, and may only expose the approved allowlist in a public demo. |

The same record also appears as RDF: `fixtures/knowledge_graph/example.jsonld` uses the shared context, so a
triple store and a MongoDB collection describe the same object. The graph projection adds Laclaudian
relations — articulation, frontier, nodal point — as *contextual assignments* linked to evidence, never as
permanent classes (`docs/DISCOURSE_GRAPH_SCHEMA.md`).

## 4. What may never appear in an example

- a real post, transcript, frame, OCR text, account handle or URL that resolves to a person;
- a real codebook row, watch list, source list or sampling frame;
- an API key, cookie, hostname, port map, database URI or bucket name;
- a model output presented as a finding, or a filled-in results section;
- EP24 material of any kind.

If an example needs to look real to be useful, invent it and say so in the file. A synthetic example that
states its own status is more useful than a de-identified real one, because the second cannot be published at
all.

## 5. Maintenance

Adding an example is three edits: the file, a row in the table above, and — if it introduces a shape — a
check in `scripts/verify_schema_examples.py` or an existing validator. `scripts/verify_schema_examples.py`
fails when this page names a file that does not exist, so the index cannot rot into a list of dead links.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
