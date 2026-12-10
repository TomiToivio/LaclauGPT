# Stage 0: TikTok metadata and contextual enrichment

**Review draft, 2026-12-10 | [#293](https://github.com/TomiToivio/LaclauGPT/issues/293)**

One readable record for researcher review. No RDF editor, graph database or new runtime dependency is needed. This is a proposed combined view of Collection and Stage 0, not a claim that the current pipeline already produces every field.

## 1. Reference item

[Li Andersson's TikTok video](https://www.tiktok.com/@anderssonli/video/7716895997799992598). The URL supplies the handle and native ID. The actual TikTok payload and raw parliamentary API responses have not been obtained in this review; no caption, date, engagement counts, transcript or classifier output is fabricated. Profile links below are reference candidates; verify identity and dated affiliations against the authoritative sources before activation.

## 2. Collection: Schema.org projection

| Native TikTok field | Schema.org / canonical mapping | Example value |
|---|---|---|
| id / aweme_id | identifier / source_native_ids | 7716895997799992598 |
| shareUrl / derived URL | url / source_url | supplied URL |
| author.uniqueId | account handle / source.author | anderssonli (URL-derived) |
| author.nickname | original display name | unknown (do not assume Li) |
| author.id | account identifier | unknown |
| desc | articleBody / content.text | unknown |
| createTime | datePublished / source.created_at | unknown |
| textExtra | keywords and mention references | unknown |
| video.duration | VideoObject.duration (ISO 8601) | unknown |
| video.cover | thumbnailUrl | unknown |
| video.downloadAddr / playAddr | media reference, not permanent public URL | unknown |
| music.id/title/authorName | AudioObject reference and creator | unknown |
| stats.playCount/diggCount/commentCount/shareCount | interactionStatistic, typed actions | unknown |
| authorStats | account snapshot, not immutable person attributes | unknown |
| stickersOnItem, challenges, effects, warning, diversificationLabels | source-native supplementary metadata | unknown |
| duetInfo, isAd, adAuthorization, maskType | source-native contextual flags | unknown |
| locationCreated | source-native location hint | unknown |

The [actual TikTok parser](https://github.com/TomiToivio/LaclauGPT-Data-Collection/blob/main/src/laclaugpt_data_collection/collectors/platforms/tiktok.py) supports many of these native fields; Schema.org projection and completeness are not verified here. In particular missing flags must not become false facts merely because a parser defaults to 'no'. Keep raw payload and collection provenance in restricted storage; use canonical source_url unchanged, media references instead of binaries, and separate account from person.

Illustrative JSON-LD projection, omitting unknown properties:

```json
{
  "@context": "https://schema.org",
  "@type": "SocialMediaPosting",
  "@id": "https://www.tiktok.com/@anderssonli/video/7716895997799992598",
  "url": "https://www.tiktok.com/@anderssonli/video/7716895997799992598",
  "identifier": "7716895997799992598",
  "video": {"@type": "VideoObject"}
}
```

Add author Person only after account resolution; do not confuse account URL with a person ID. The minimal projection is deliberately incomplete, not a validated rich-result record.

## 3. Codebook enrichment

| Field | Candidate value / actual status |
|---|---|
| project | ai26 |
| canonical person | Li Andersson (owner-specified candidate) |
| local stable ID | person:li-andersson (proposed) |
| account mapping | TikTok anderssonli → canonical person, pending verification |
| original nickname | unknown; preserve when collected |
| source arena | parliamentary |
| arena contexts | FI, EU (owner-defined sampling tags; per-post relevance still assessed) |
| organization | Vasemmistoliitto / Left Alliance / Vänsterförbundet (reference candidate) |
| language policy | FI/EN/SV generally; all languages in EU parliamentary context; translate to English |
| original content language | und / unknown |
| shared sign vocabulary | AI26 v4, version 2026-12-08.2 (proposal) |
| candidate signifier matches | not evaluated |
| ManifestoBERTa topic codes | not evaluated |
| keyword topics | not evaluated |
| named entity mentions | not evaluated; author metadata is not a text mention |
| relevance | pending source retrieval and review |

The inspected [Stage 0 configuration](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/config/stage0/ai26.yaml) has seven entity entries, none for Li Andersson, five keyword topic rules, mode enrich_only, empty language allowlist and allow_unknown=true. The requested account mapping and arena-specific language policy therefore must not be presented as already deployed. The [shared codebook](https://github.com/TomiToivio/LaclauGPT/blob/main/codebooks/ai26/ai26.v4.yaml) is a deployment proposal; retain actual run pins. Finland all public political topics / outside Finland AI-only remains the current shared scope proposal. Do not infer topic geography from language, publisher or arena alone.

## 4. API and reference enrichment

| Source | Reference / intended join | Candidate context and fields to retrieve |
|---|---|---|
| Finnish Parliament | [profile 1310](https://www.eduskunta.fi/fi/kansanedustajat-ja-toimielimet/kansanedustajat/1310), [open data](https://www.parliament.fi/en/open-data) | historical MP mandate, constituency, party/group, committees, offices, speech IDs, dates |
| European Parliament | [profile 256805](https://www.europarl.europa.eu/meps/en/256805/LI_ANDERSSON/home), [history](https://www.europarl.europa.eu/meps/en/256805/LI_ANDERSSON/history/10), [API](https://data.europarl.europa.eu/) | MEP mandate, term, country, national party, political group, committees, functions, activities, dates |
| ParliamentSampo | [SemParl](https://seco.cs.aalto.fi/projects/semparl/en/) | person URI, dated roles, speech links, historical context |
| Wikidata | [entity search](https://www.wikidata.org/w/index.php?search=Li+Andersson) | verified QID, multilingual labels/aliases, external identifiers, statements with qualifiers/references |
| Wikipedia | [FI](https://fi.wikipedia.org/wiki/Li_Andersson), [EN](https://en.wikipedia.org/wiki/Li_Andersson), [SV](https://sv.wikipedia.org/wiki/Li_Andersson) | secondary background; revision ID, language, retrieval date, source attribution |
| National party | [Vasemmistoliitto](https://vasemmisto.fi/) | organization identity and dated affiliation |
| European party | [European Left Alliance](https://leftalliance.eu/) | organization identity; distinguish indirect affiliation via national party from personal membership |
| EP political group | [The Left](https://left.eu/) | parliamentary group, distinct from both parties |

Candidate background to verify: Finnish MP 2015–2024; MEP from July 2024; Finnish national party Vasemmistoliitto; EP group The Left / GUE-NGL. Keep membership intervals and source URLs; do not describe her as a current Finnish MP merely because the Finnish arena is relevant. All API payloads, native property names, exact dates and committee/office data remain unverified here. No fabricated Wikidata identifier. Store raw responses privately with endpoint, retrieval date, version and license; external facts are not claims made in the TikTok video.

## 5. Combined researcher view (illustrative YAML, not runtime schema)

```yaml
source_url: https://www.tiktok.com/@anderssonli/video/7716895997799992598
source_native_ids:
  tiktok_video_id: "7716895997799992598"
source:
  platform: tiktok
  source_type: video
  author: anderssonli
  author_fullname: null
  created_at: null
  collected_at: null
  language: null
  raw_ref: null
content:
  text: null
  translated_text: null
  transcripts: []
  media_references: []
review_context:
  status: proposed_not_executed
  project: ai26
  arena: parliamentary
  arena_contexts: [FI, EU]
  author_candidate:
    id: person:li-andersson
    type: Person
    name: Li Andersson
    external_id_candidates:
      eduskunta: "1310"
      european_parliament: "256805"
      wikidata: null
  codebook_version_candidate: "2026-12-08.2"
  text_mentions: null
  keyword_topics: null
  manifestoberta_topics: null
  signifier_matches: null
  language: und
  language_eligibility: unknown
  relevance: unknown
  recommended_routing: hold
  reason: source_payload_missing
  actual_stage0_result: null
```

Null means unavailable/not evaluated, not a measured zero or a negative finding. Empty transcript/media arrays indicate no references in this example, not that the source has none. review_context is documentation only, not a proposed unvalidated field to write into the strict runtime schema.

## 6. What current Stage 0 actually writes

The [Stage0Result contract](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/src/laclaugpt_data_analysis/stage0/contract.py) defines source_id, project_id, input_sha256, status, language (code/confidence/alternatives/detector/source_hint/mixed/uncertain/reasons), mentions (canonical_id/surface/start/end/method/score/alternatives/resolved/native_label), topics (topic_id/label/score/matched), features, routing, reason_codes, matched_rules, policy_version, tool_versions, review_history and processed_at. It forbids extra fields. No actual result exists for this example. The documented shipped mode enrich_only forwards records in shadow mode; the recommended hold above is a proposed review decision, not an observed runtime output.

Stage 0 does cheap normalization, language detection, aliases/entity matching, structural features and keyword relevance. Additional spaCy/ManifestoBERTa, API enrichment, translation and signifier candidate outputs require verification against the actual selected profile and version. Do not treat codebook matches as empty or floating signifier findings. Stage 1 describes media and salient signs; Stage 2 assigns contextual discourse roles.

## 7. Review checklist

- [ ] Retrieve the actual TikTok payload on an authorized collector.
- [ ] Verify and register account → canonical person, with evidence and date.
- [ ] Retrieve and inspect Finnish and EP API responses and Wikidata entity.
- [ ] Run Stage 0 on the actual caption; report actual codebook/entity/topic matches and language.
- [ ] Confirm scope and routing with Tomi; preserve the canonical record and provenance.

Sources: [Schema.org SocialMediaPosting](https://schema.org/SocialMediaPosting), [VideoObject](https://schema.org/VideoObject), [InteractionCounter](https://schema.org/InteractionCounter), [canonical data contract](../CANONICAL_DATA_CONTRACT.md), [Stage 0 documentation](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/docs/STAGE_0_PREPROCESSING.md). Documentation only; no manuscript edits, runtime changes or EP24 data.

Collaboratively edited by Tomi Toivio + LaclauGPT + Language + Internet.

LaclauGPT


## Explicit Wikidata and European Parliament semantic sources (2026-12-10)

- Wikidata is both an enrichment knowledge graph and a reusable community-maintained vocabulary/data model: https://www.wikidata.org/wiki/Wikidata:Data_model ; RDF https://www.wikidata.org/wiki/Wikidata:RDF ; data access https://www.wikidata.org/wiki/Wikidata:Data_access ; SPARQL https://query.wikidata.org/ . Reuse selected QIDs and properties (P31 instance of, P279 subclass of, P106 occupation, P102 party membership, P39 position held, P580/P582 start/end, P1186 MEP ID where verified). Preserve statement qualifiers, references, ranks, retrieval revision, multilingual labels and aliases. Do not equate fuzzy matches with owl:sameAs or flatten temporal statements. Schema.org remains the generic application profile; Wikidata is a complementary vocabulary, not a wholesale OWL import.
- Primary EU parliamentary authority: European Parliament Open Data Portal https://data.europarl.europa.eu/ ; API https://data.europarl.europa.eu/en/developer-corner/opendata-api ; developer documentation https://data.europarl.europa.eu/en/developer-corner . Reuse EPVOC https://europarl.github.io/epvoc/ , ELI-EP https://europarl.github.io/eli-ep/ , ORG-EP and DCAT-EP (via developer documentation), and official controlled vocabularies. Prefer official EP identifiers and dated mandates, group/party memberships, committees, activities, documents and votes where available; check actual endpoint coverage before coding. For the reference case use MEP ID 256805, verify identity and temporal affiliations. For historical speech research, optional ParlLawSpeech https://parllawspeech.org/about and EUPDCorp 1999–2024 https://zenodo.org/records/20085298 ; not live authority. Finnish counterpart remains ParliamentSampo/SemParl plus Eduskunta open data.
- Register these in the canonical source/ontology manifest and Stage 0 Markdown review; preserve provenance and distinguish proposed mappings from runtime implementation. Cache public reference data; no mandatory external calls during analysis and no private EP24 material sent to external APIs. No manuscript changes.
