# MongoDB source-record storage contract v1

Parent: https://github.com/TomiToivio/LaclauGPT-Multimodal-Analysis/issues/438

This is an additive **storage** contract, not an API or analysis methodology change. The existing nested canonical interchange contract and older collections remain supported until adapters and migrations are reviewed. The normative MongoDB validator is [mongodb_source_record_v1.json](../schemas/mongodb_source_record_v1.json).

## Scope

Apply only to records acquired through LaclauGPT Data Collection. Manually collected digital ethnography (including EP24 mobile screen recordings) is expressly exempt: keep its existing schema, IDs, CSV, recordings, available metadata and notes. Do not fabricate metadata, backfill, rescrape or enforce this validator on its collections. Select the contract at the trusted collection/deployment boundary, not by accepting an arbitrary exemption marker supplied by an incoming record.

MongoDB stores durable records; Redis holds settings, tasks, transient messages and coordination; CSC Allas stores media binaries. No media blobs in MongoDB. Local CSV interchange remains available. All runtime material is permissioned; no raw records, signed URLs or researcher notes in public Git or demo exports.

## Field semantics

All 17 keys in the validator must be present. Null means unavailable/not applicable. Stable nonblank source_url identifies the original item (or deterministic stable URI for non-web material); source_project identifies the current project. Source_id is the platform-native ID as a string, never a fabricated ID. Source_type is the extensible platform/service (web, rss, tiktok, etc.). Title, main text and author fields preserve available source data and original language. Source_json preserves the entire available original JSON as a nested document, not a reduced mapping.

Source_date is publication date in UTC, or initial insertion date if unavailable; source_added_date is initial insertion and source_updated_date tracks latest update. Persist BSON UTC dates in MongoDB and ISO 8601 UTC strings on interchange. TikTok mapping: itemStruct.id, desc, createTime (post, not author), video.downloadAddr, author.nickname, author.uniqueId, author.signature. Verify the URL and source ID refer to the same post. Never use an expiring media URL as primary identity.

Source_researcher_note is human-authored and must survive automated updates. Keep anonymization requirements and selection rationale separate from raw evidence and computed classifications.

## Collection and update invariants

- After read-only duplicate/missing-field audits, create a unique index on source_url per participating collection. This guarantees local uniqueness only; distributed global deduplication requires coordination. Do not overwrite another project membership; escalate conflicts rather than change the singular project field.
- Ingestion uses an atomic upsert keyed by stable URL; use set-on-insert for the initial timestamp and initial note/defaults, update only collector-owned fields, never replace entire documents. Analysis stages append their own fields, preserve earlier fields and results; explicit versioned reruns must preserve provenance.
- Source_multimodal_url may expire. For one available attachment set downloaded=false; if none, null and schedule nothing. Update Allas path and downloaded=true together only after verified upload; retry failure/expiry without claiming success. Do not replace verified archive state on repeat ingestion. Multi-attachment arrays are deferred.
- Project ID selects approved prompt/configuration only, without introducing RAG, codebooks or ontology cleaning into core analysis.
- Validate key presence and types using the shared validator; application tests must also enforce the cross-field and temporal invariants, which JSON Schema alone does not establish.

## Adoption gates

1. Audit field mappings, duplicate URLs and existing collections by authorized project without exporting raw records; review unresolved identity/membership collisions and missing values.
2. Adopt in isolated synthetic stores first. Test valid/missing/null keys, native IDs, timestamps, raw nested JSON, repeated upserts, preservation of notes and previous outputs, media retry/expiry and verified upload, EP24 exemption, module handoff and private demo filtering.
3. Review additive migration and rollback plan with Tomi before modifying existing research records, indexes or validators. Do not enable strict validation on existing live collections until the audit and compatibility review pass.
4. Retain the existing nested logical representation and handoff names until the separate module-interface/naming decision in #436 is reviewed and implemented. This specification does not migrate live data.

Implementation tracking: [Collection #607](https://github.com/TomiToivio/LaclauGPT-Data-Collection/issues/607), [Analysis #726](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/issues/726), [Visualization #423](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/issues/423). The schema alone is not evidence that these modules or production are compliant.
