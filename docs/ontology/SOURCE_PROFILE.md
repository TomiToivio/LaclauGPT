# One source view for two scientific phases

[Issue #293](https://github.com/TomiToivio/LaclauGPT/issues/293) owns [lg-source/1](../../schemas/lg-source.v1.schema.json). This additive profile implements the scope of [#372](https://github.com/TomiToivio/LaclauGPT/issues/372). It sits beside the existing canonical record. Keep the original, its stable source identity, capture permissions, evidence IDs, snapshot and run versions together. The view is private. It cannot authorize collection, processing or disclosure.

## Read the layers in order

1. **Source.** Map incoming social metadata to [Schema.org SocialMediaPosting](https://schema.org/SocialMediaPosting). Use Article, DiscussionForumPosting or CreativeWork where appropriate. Preserve identifier as text, URL, headline, original text, inLanguage, datePublished, platform, typed author, InteractionCounter and VideoObject, ImageObject or AudioObject where known. Keep handles, internal references, capture dates and uncertain bylines in local metadata. A recording date cannot establish publication. A platform account may represent several speakers.
2. **Context.** Keep original [spaCy spans](https://spacy.io/api/span), native labels, model and language with the source run. Half-open character offsets reference the original text. PER/PERSON suggest Person, ORG Organization, GPE/LOC/FAC Place, EVENT Event, PRODUCT Product, LANGUAGE Language, LAW Legislation and WORK_OF_ART CreativeWork. Retain specialized and unknown labels, including NORP, DATE and MONEY, without forcing a class. A mention, a resolved entity and a represented actor are distinct. Keep alias candidates, alternatives and abstentions. Anonymous people remain outside the reusable registry.
3. **Phase 1 • Multimodal Social Semiotics.** Kress and van Leeuwen guide observations of representation, interaction, composition, language, intermodal relations, narrative and displayed affect, actors and signifiers. Link to available text spans, frames, audio or timestamps in the parent evidence record. Record missing modes and competing readings. A gaze directed at the viewer does not establish a political demand.
4. **Phase 2 • Discourse Theory.** Laclau and Mouffe guide candidate articulations, signifiers, demands, subject positions, identities, equivalence and difference, nodal points, antagonism, frontiers, empty or floating roles, hegemony and populism. Each role belongs to a reading of specific evidence. A frequent word, negative sentiment or Wikidata relationship alone supports none of these conclusions. Preserve uncertainty and review status. Corpus claims require separate evidence and review.

Only the last two layers are scientific phases. Null means no attached result. Empty lists require interpretation alongside limitations. The profile carries the existing December structured output from Analysis #905. Other versions keep their original envelopes pending explicit crosswalks. Existing draft glossary entries retain their review status. Phase 3 is deferred.

## Reuse across studies

One approved catalogue supplies stable local IDs, multilingual labels, aliases, scope, validity dates and reviewed external IDs. Select global defaults and applicable geography, language, arena and thematic resources by version. Union by stable ID. A collision between two IDs stays ambiguous until resolved with role, country and time evidence. Never promote private mentions, automatically inferred aliases or project interpretations to public defaults.

Refresh the public catalogue independently via [Wikibase API](https://www.mediawiki.org/wiki/Wikibase/API) wbgetentities. Join by approved QID locally. Preserve revision, labels, descriptions, aliases and qualified statements for class, subclass, country, office, party, part and membership. Check ranks, dates and sources before using a claim. A missing match leaves context unknown. Never query external services with restricted names, source text, identifiers or sample-derived batches.

An AI-related Hungarian post mentioning Finland may carry AI, HU, FI and EU. Language can establish HU or FI routing independently of location. Keep existing reviewed tags and add EU for FI/HU or EP24 replay. AI requires relevance evidence. Apply other country rules upstream. Record tagging reasons there. Tag overlap creates views of one item. Deduplicate work by canonical ID, authorized evidence scope, input and phase versions. Separate captures keep separate permissions. Never use a tag to grant access or merge analytical samples.

## EP24 compatibility

Analysis #866 adds a private column alongside the historical dataframe. The original columns remain the lossless reverse path. The following groups preserve legacy provenance and do not populate fresh model results.

| Historical fields | Destination |
| --- | --- |
| video_id or videoId, video_duration, whisper_language, whisper_transcript | Schema.org identifier, VideoObject duration in seconds when numeric, inLanguage, transcript |
| recording dates, author_username, source_recording, country, new_id | Local provenance or account |
| OCR, frames, summary, transcript and translation | legacy.observations |
| entities, spacy_entities, new_entity | legacy.mentions pending span and identity review |
| themes, topics, new_theme, political_themes | legacy.topics, separate from signifier roles |
| LDA and ManifestoBERTa | legacy.classifiers |
| positive, neutral, negative, sentiment | legacy.sentiment, keep target and voice unknown when absent |
| us, them, formula_of_populism fields | legacy.interpretations pending review |
| All other fields, including research notes | Unchanged original dataframe |

Use the published EP24 short-video study ([Palonen et al., p. 181](https://doi.org/10.20901/an.23.06)) as the human reconciliation baseline. For the AI26 question of ideological contestation, compare competing articulations with evidence. A cluster count cannot measure accuracy. Before rollout, verify per-source row counts, identifiers, nulls, original language, unsupported fields, media availability, duplicate handling, round-trip equality and authorized local review. No deployment or release follows from schema validation.

Edited collaboratively by Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.

AI (愛) - Don't Collapse The Wave Function!
