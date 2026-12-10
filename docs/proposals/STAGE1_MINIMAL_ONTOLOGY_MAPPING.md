# Minimal Stage 1 ontology mapping (review draft, #228)

Owner's 2026-12-10 direction supersedes the ambition to formalize all of social semiotics.
Stage 1 produces a detailed evidence-linked textual account, not a second political analysis.
Retain existing five steps, descriptions, manifests, old outputs and versions. Stage 2 assigns
discursive roles; Stage 3 may project actor/action relations. No new external ontology import.

## Inventory inspected

| Resource | Actual status |
|---|---|
| Hub schemas/laclaugpt-rdf-profile.ttl | canonical w3id namespace; Signifier, actor predicate, evidence, contextual roles already present |
| Analysis ontology/laclaugpt.ttl | older https://laclaugpt.org/ontology/ namespace: Actor, Affect, expressesAffect, Signifier and legacy role classes |
| Analysis src/laclaugpt_data_analysis/rdf.py | implemented references to Schema.org, DCTERMS, PROV-O, OA, SKOS, RDF/RDFS; optional RDF exporter |
| Hub docs/RDF_APPLICATION_PROFILE.md | recommends OntoLex, AIF, DCAT, OWL-Time, GeoSPARQL, NIF where useful; references are not proof of installed imports |
| Analysis multimodality/ontology/multimodal_social_semiotics_v1.yaml and schemas/mm_analysis_v1.json | extensive proposal; retain as background, do not operationalize all categories |
| Analysis stage3/discourse_graphs/schema.py | implemented exchange Actor, Signifier, EvidenceSpan, CandidateInterpretation; not upstream OWL ontology |
| SemParl/ParliamentSampo | approved direction for public political identity enrichment; exact term mappings/import status not verified in this pass |
| Legacy EP24 docs/EP24_CANONICAL_SCHEMA.md, ep24_schema.py, docs/RDF_EXPORT.md | inspected public schema and export documentation only; no private rows |

## Crosswalk

| New field | Legacy EP24 | Existing mapping / decision |
|---|---|---|
| Detailed description | summary_analysis, frame_analysis_*, OCR, ASR | reuse Stage1Output.analysis, assets, evidence, observations, readings; schema:text on derived CreativeWork, PROV derivation |
| signifiers | topics; researcher themes | laclaugpt:Signifier, SKOS concept ID, OA evidence. Keep topic/theme origins distinct; only codebook-matched textual candidates in list |
| semiotic description | frame/summary text | narrative only; describe important signs as symbol/icon/index when justified, no new classes. Peirce's sign-object relations are not identical to Saussure's signifier/signified |
| actors | posting account (legacy lg:Actor), entities | existing graph actor and laclaugpt:actor predicate; reuse schema:Person/Organization or prov:Agent where justified, local anonymous actor otherwise. Candidate local Actor class bridges old lg:Actor without declaring equivalence |
| actions | no direct legacy column verified | schema:Action with schema:agent, schema:object (target where semantically fits); evidence-linked represented action, not automatically a real occurrence |
| events | no direct legacy column verified | schema:Event; distinguish depicted/reported/fictional vs verified event |
| persons | author_username, entity mentions; historical Person field per owner | schema:Person only for approved public political/elite identity; account/author not automatically person; actor role separate; anonymous grassroots actors remain local |
| sentiment | positive, neutral, negative | reuse historical reified SentimentAssessment pattern, not polarity on entity; candidate w3id class already used by legacy exporter |
| affect/emotion | formula_of_populism_us/frontier element affect | reuse existing legacy Affect/expressesAffect concept via minimal w3id mapping; displayed cue linked to action/actor; not Stage 2 affective investment or inner emotion |
| entity | entities | existing Schema.org person/organization/place/event where verified; generic entity resolution/spaCy mapping deferred |
| evidence | source, OCR, transcript, frames | OA targets/selectors, PROV-O origin, existing hasEvidence and reviewState |

Two historical namespace families exist. Do not silently rewrite old graphs or assert owl:sameAs.
Use w3id for new custom terms, keep old IDs and explicit crosswalk; new custom classes only
Actor, Affect and SentimentAssessment, with existing actor and hasEvidence properties.
Reuse legacy expressesAffect name for action-linked displayed affect. No new Person, Action,
Event, Symbol, Icon, Index, Emotion or Topic classes.

## Minimal handoff

Preserve frozen detailed description and existing manifest. Additional lists: signifiers,
actors, actions, persons, affects, sentiments. An action can be action/event, actor optional
for events, target optional (local actor or approved existing entity ID), affect optional
via affect.action_id. Person record links to actor only where supported, never duplicates identity.
Public identity must come from an approved metadata/registry ID, not image recognition or model
guess; grassroots persons never named or linked. Descriptions and quotations also require
privacy review; do not export raw private material. Uncertain readings remain provisional.
Sentiment is expressed evaluation (target optional), affect is displayed cue in context,
emotion word is optional interpretation, never a diagnosis. No inferred audience reaction.
Stage 2 affective investment, antagonism, hegemony and empty/floating status are not Stage 1 outputs.

Codebook match must use approved entry ID and version; preserve original form or textual
description of a nonverbal sign with its evidence, not an invented quote. Nonmatching signs
remain in prose. No requirement to extract a signifier from every record.

## Verification and outstanding decisions

Owner review required for exact mapping, names and public identity allowlist. No private EP24
rows inspected, so historical Person/Affect column coverage beyond documented fields is unverified.
Political schema IRIs and actual deployed import inventory still require verification. Keep
#228 open; no activation, no new dependencies, no historical migration.
Coordinate Analysis #859 and #853; keep private codebook editor/distribution work separate.

LaclauGPT
