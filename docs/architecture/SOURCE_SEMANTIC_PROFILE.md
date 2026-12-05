# Source-level Semantic Web application profile — proposal v0.1

**Status:** review required; no runtime activation. Issue [#163](https://github.com/TomiToivio/LaclauGPT/issues/163), first milestone only. Coordinate with [#161](https://github.com/TomiToivio/LaclauGPT/issues/161), [#160](https://github.com/TomiToivio/LaclauGPT/issues/160), [Multimodal #438](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/438) and [#445](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/445).

## Decision

One canonical research record, one shared semantic mapping, multiple storage adapters. MongoDB remains operational storage; Allas holds media; CSV/SQLite remain usable. This is a proposed source-only subset of the existing [RDF application profile](../RDF_APPLICATION_PROFILE.md), not a new storage schema, ontology package or replacement graph database. It makes no new fields mandatory in the Multimodal input. Keep graph export opt-in and analytical extensions independent.

## Inventory (5 December 2026)

Read-only review of meta-repository `develop` and module default branches. No live database or restricted dataset accessed.

| Existing implementation | Reuse / findings |
|---|---|
| [Canonical data contract](../CANONICAL_DATA_CONTRACT.md) and [storage contract](../STORAGE_BACKEND_CONTRACT.md) | Nested logical record, canonical source identity, source units/evidence/provenance; backend-neutral graph already specified. No change. |
| [RDF profile](../RDF_APPLICATION_PROFILE.md), [KG architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md), [JSON-LD context](../../schemas/laclaugpt-context.v1.jsonld), profile/SHACL and fixtures | Existing standards and project-scoped identity convention from #37/#60. Reuse rather than add a second context or vocabulary. Historical feature/phase roadmap is not reactivated. |
| [Collection kg.py](https://github.com/TomiToivio/LaclauGPT-Data-Collection/blob/c189d465594afa81e8f02b0e8531ae286eb72efd/src/laclaugpt_data_collection/kg.py) | Existing `project_record`, `stable_uri`, JSON-LD/RDFLib and CSV/SQLite projections. Uses `https://laclaugpt.org/id/` and `https://laclaugpt.org/ns/`, hashes source_url without project scope. Current JSON-LD uses reified rdf:Statement relations while RDFLib emits direct triples; do not assume semantic parity across these exports. It types authors as Person even when only an account is known and can expose raw/media refs; review before reuse for private data. |
| [Analysis RDF module](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/200b658a442bc7ea5d4042d905f3c454b90bb7c8/src/laclaugpt_data_analysis/rdf.py) and [docs](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/200b658a442bc7ea5d4042d905f3c454b90bb7c8/docs/RDF_INTEROPERABILITY.md) | Existing project-scoped stable_uri, named graph and source URL as literal; optional RDFLib and SHACL. Candidate common identity implementation, not a reason to require the Analysis package in all modules. |
| [Multimodal input v1](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/blob/64670812c46a064a82e66bc9a3abdc0679baa465/social_semiotics/INPUT_FORMAT.md) / input.schema.json | Minimal flat handoff with text and/or typed attachments, optional source_url/source_id/record_id/metadata. #445 owns import adapters. Metadata-free EP24 is legitimately valid. |
| [Flat storage source_record.py](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/blob/64670812c46a064a82e66bc9a3abdc0679baa465/source_record.py) | 17-key storage contract with EP24 exemption; source_date can fall back to insertion date, therefore not automatically a publication date. #161 owns storage schema. |
| [Legacy EP24 RDF exporter](https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/blob/64670812c46a064a82e66bc9a3abdc0679baa465/docs/RDF_EXPORT.md), roihu_rdf.py and roihu_csv_rdf.py | Existing post-analysis projection including legacy fields; valuable historical compatibility, not the new minimal source-only export. Must not expose all legacy columns by default. |

## Identity: review before coding

- Logical identity stays the canonical source locator (`source_url`) if known, unchanged after upstream canonicalization, or existing trusted project-local recording identity for metadata-free digital ethnography (`record_id`, qualified by country/collection if needed). The recording is not claimed to be an original platform post. Never generate an original URL or native platform ID.
- Prefer the existing meta/Analysis project-scoped resource base `https://w3id.org/laclaugpt/resource/{project}/{kind}/{stable-id}` for new graph resources. Before implementation, confirm exact existing Analysis kind and hashing/escaping algorithm with the owning module, and add cross-module golden identity vectors; do not independently invent a third algorithm. Preserve existing legacy graph identifiers as aliases/provenance, not automatic owl:sameAs. No rewrite of existing graphs. Do not expose readable private identifiers in public IDs; restricted graphs stay local and access-partitioned.
- Trusted project configuration supplies namespace; an unassigned standalone item can be processed normally but is not eligible for shared-graph export until it has a trusted project and stable identity. Never generate identity from MongoDB ObjectId, row order, temporary paths, signed URLs or current time. Fail clearly if identity is genuinely unavailable, without blocking ordinary analysis.
- Do not use author display-name equality to infer real-world identity. Account, person and organization are distinct. No external resolution until #160 is approved.

## Shared mapping v0.1 (proposed)

Paths are read-only input mappings from the existing flat storage contract, nested canonical record and Multimodal handoff, respectively. Absent/null values emit no statement. Metadata paths in the handoff are documented examples, not newly required fields. Only allowlisted source semantics are projected; this is intentionally a lossy source view, not a replacement for the canonical record.

| Meaning | Flat / nested / handoff input | RDF mapping and restriction |
|---|---|---|
| Source object | known source type; actual content kind | schema:CreativeWork + prov:Entity; schema:SocialMediaPosting only when it is a post; schema:VideoObject for ethnographic recording; schema:Article only when known, not every RSS entry |
| Stable original locator | source_url / source_url / source_url | dcterms:identifier literal preserving the canonical locator; schema:url IRI only for a known original web locator cleared for export |
| Native source ID | source_id / source_native_ids / source_id | schema:identifier as literal or qualified PropertyValue if namespace known; preserve string, not an integer |
| Recording ID | legacy local ID / source_native_ids (legacy alias) / record_id | dcterms:identifier on recording when no original locator; keep project-local and distinct from native platform ID |
| Project membership | source_project / project_id or trusted configuration / source_project | existing project resource via schema:isPartOf (only where membership is known); project scope also in URI; do not force change to existing context's project alias |
| Title | source_title / content.title / metadata.title | dcterms:title |
| Original main text | source_text / content.text / source_text | schema:text, preserve Unicode/newlines; do not attach translated text or a model summary as source text |
| Language | available source_language / content.language or source.language / metadata.language | dcterms:language; language-tag source literals only when a valid known language applies; no autodetection here |
| Platform | source_type where it really names a platform / source.platform / source_type | reuse existing dcterms:source link to a known platform resource; do not treat a routing label such as rss or unknown as a confirmed platform identity |
| Source type | source_type / source.source_type / source_type | dcterms:type literal only if known; routing code is not an ontology class |
| Original creation/publication | source_date **only with evidence of meaning** / source.created_at / metadata.published_at | dcterms:created for known creation; schema:datePublished (or dcterms:issued for known publication); never map fallback insertion date to either |
| Capture/recording time | actual legacy recording metadata or known capture event / source.collected_at, provenance[].captured_at / actual collection/recording context | prov:Activity and prov:startedAtTime only if start is known, otherwise appropriate recorded event time (e.g. prov:atTime on qualified generation only when generation time known); distinguish capture from source creation, and avoid inventing a collection event |
| Storage insertion/update | source_added_date, source_updated_date / actual storage provenance / not part of input content | keep operational values in storage; omit from source graph unless mapped to explicit provenance of stored representation, never claim publication |
| Author | source_author_name, source_author_username / source.author, author_fullname / allowed metadata author fields | schema:author link only to authorized known actor/account resource; otherwise dcterms:creator literal only if approved for this export. Account may be schema:Thing, person or organization only if established. No private handles or descriptions in public graph. |
| Attachment | source_multimodal_allas, verified durable ref / content.media_references and file_references / attachments[].type, ref | schema:associatedMedia for media objects with known modality (VideoObject, AudioObject, ImageObject, MediaObject for PDF); schema:contentUrl only for authorized durable URLs; do not publish paths/signed URLs. IDs use stable asset identity, never temporary location. A standalone recording is itself a VideoObject, not a fictitious post with a second video. |
| Original/raw input provenance | preserved source_json/storage ref / raw_capture.ref or source.raw_ref and provenance / authorized original-backpointer in import context | prov:wasDerivedFrom only with known lineage, prov:wasGeneratedBy only for actual import/collection activity; redact or omit restricted raw reference in graph, preserve original in authorized source storage |
| Researcher note and private raw metadata | source_researcher_note / protected original record / source_researcher_note and selected metadata | retained in canonical protected input; excluded from initial source graph, not represented as a source assertion |
| Country or recording sequence | available legacy metadata / source.country / metadata.country or recording context | retain in handoff; do not infer author's nationality or publication location. Defer graph mapping until the exact meaning is verified. |

Reuse [Schema.org](https://schema.org/), [DCMI Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), [PROV-O](https://www.w3.org/TR/prov-o/), and [RDF](https://www.w3.org/TR/rdf11-concepts/) / [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/). [SIOC](https://www.w3.org/Submission/sioc-spec/) and [ActivityStreams](https://www.w3.org/TR/activitystreams-vocabulary/) are candidates for account/community/action relationships when actual interaction data exists, not needed to make the source-only pilot work. No custom classes/properties proposed. Web Annotation, SKOS, analytical relations and SHACL analytical shapes are deferred to their actual steps.

## Synthetic handoff examples

These are deliberately invented source records, not real study rows. Both conform to the existing Multimodal input schema without changing it.

```json
{"source_project":"DEMO","source_type":"tiktok","source_url":"https://example.org/post/123","source_id":"123","source_text":"Synthetic caption.\nSecond line.","metadata":{"language":"en","published_at":"2026-01-01T10:00:00Z"},"attachments":[{"type":"video","ref":"s3://example-bucket/123.mp4"}]}
```

```json
{"source_project":"DEMO","record_id":"synthetic-fi-recording-001","attachments":[{"type":"video","ref":"s3://example-bucket/clip-001.mp4"}]}
```

Expected graph differences: first is a SocialMediaPosting with text, native ID, original locator and known publication date, linked to a video; second is a VideoObject with only local recording ID and project membership. Neither asserts an author. Neither requires raw payload or analysis fields. Asset refs are synthetic; for real data export requires explicit authorization.

## Next bounded milestone (after review)

Use #445 for source-boundary adapters in Multimodal, #161 for storage schema coordination, and existing Collection/Analysis exporters as references. First demonstrate a handful of synthetic source records using optional JSON-LD or RDFLib; don't implement a new meta-repository runtime package. Verify:
- stable source and project IDs across CSV/JSON/Mongo-shaped inputs; same project+source is reproducible and different projects cannot collide;
- metadata-free video, text-only and mixed modalities; no fabricated URLs, private person identity, timestamps or platform;
- fallback insertion dates never become publication dates;
- graph query for known posted videos in a selected project, excluding the metadata-free recording from the original-post count;
- RDF parse and consistency of JSON-LD/Turtle projections, explicit omissions and no secrets, raw payloads or private identifiers;
- normal processing unchanged when RDF is disabled; no network calls, real data or infrastructure changes.

A source graph alone does not establish assemblages, political claims or causal relations. This proposal is ready for Tomi's mapping/identity review; no exporter implementation until that gate. No later graph layer is started.

Validation performed: both synthetic handoff examples passed the current Multimodal v1 JSON Schema with jsonschema Draft 2020-12 locally. RDF serialization and cross-module identity tests remain the next milestone; no live data or runtime code tested.
