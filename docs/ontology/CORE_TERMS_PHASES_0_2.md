# Core ontology term inventory: Phases 0–2

2026-12-10 | #293 | Working list only; no new definitions, manuscript prose, ontology imports or scientific changes. Phase and Stage are synonymous here. Scope: Schema.org, Wikidata, Discourse Graphs, local LaclauGPT vocabulary. Existing parliamentary APIs remain enrichment sources, not mandatory ontology imports. No Phase 3 work until core is operational and verified.

## Phase 0 — preprocessing
- Source, source ID, native identifier, URL, platform, account, author, publication date, collection date, original text, language, translation, media asset, project, arena, region, source provenance.
- Entity, person, organization, agency, parliament, institution, company, location, event, product, law, account, canonical identity, alias, external identifier, Wikidata QID, entity mention, surface form, span, native label, match method, score, alternative match, resolved/unresolved.
- Language detection, language code, confidence, alternative language, detector, source hint, mixed language, uncertainty, reasons, eligibility.
- Topic, keyword match, topic ID, label, classifier score, ManifestoBERTa topic (planned/verify), signifier candidate, evidence substring, relevance, rule, routing, approved, hold, rejected.
- Input hash, run status (pending/running/completed/error), features, reason codes, matched rules, policy version, tool versions, review history, processed time, taxonomy version, codebook version. These are operational fields, not necessarily ontology classes.
- Current Stage 0 policy topic IDs: ai_governance, ai_and_labour, ai_and_culture, frontier_risk, data_centres. Registry entity types: person, organisation, agency, parliament, institution, company.
- Current policy registry: Petteri Orpo, Elina Valtonen, Valtioneuvosto, Traficom, Eduskunta, European Commission, OpenAI. These are codebook instances, not classes. Preserve original aliases in source YAML.

## Phase 1 — multimodality and social semiotics
- Artefact, asset, metadata, source text, speech, writing, transcript, ASR, OCR, image, video, audio, podcast, text-only, frame, keyframe, carousel, sequence, segment, timestamp, audio anchor, locator, region, evidence ID, derived evidence, speaker, addressee, quotation, translation, original language, intelligibility, missing modes, available/not supplied/inaccessible/failed, supplied/estimated/measured/unknown/untimed timing.
- Visual content, audio content, action content, semiotic content; visual affect, audio affect, action affect; summary, mode inventory, unreceivable modes, limitations, unmapped statement, observation, interpretation, alternative reading, social-semiotic reading, multimodal-discourse reading.
- Sign, signifier, signified, surface form, symbol, icon, index, mode, text-convertible sign, codebook entry, candidate signifier, empty-signifier candidate (legacy field; not a Stage 1 theoretical verdict).
- Actor, person, organization, collective, institution, object, unknown actor, actor candidate, person identity, represented participant, interactive participant, social actor, material actor, anonymous actor, public identity, arena, role, anonymisation.
- Action, predicate, target, action/event, depicted event, reported event, uncertain event, interaction, social action, event without actor, actor/goal/reactor/phenomenon/carrier/attribute/possessor/possessed.
- Affect, displayed affect, emotion interpretation (tentative), sentiment, expressed evaluation, polarity, valence, arousal, cue, facial expression, gesture, posture, voice quality, music, colour; negative/neutral/positive/mixed/unknown; low/medium/high/unknown.
- Multimodality, social semiotics, ensemble, design, production, distribution, transduction, representation, participant, vector, category, part-whole, symbolic attribute, interaction, composition, information value, salience, framing, reality modality, rhythm, accent, information linking, dialogue, genre, style, discourse (social-semiotic sense), multimodal discourse analysis, character voice, discursive voice, attribution, endorsement, social actor, social action, legitimation, collage, filter, border, audio anchor, keyframe, evidence ID, locator, observation, interpretation, alternative, unmappable statement. (All entries from Stage 1 glossary except downstream hegemony/populism, listed in Phase 2.)
- Semiotic resource, narrative structure, conceptual structure, representational/interactive/compositional metafunctions, iconic/indexical/symbolic relation, gaze (demand/offer), social distance (intimate/close social/far social/public), attitude angle (frontal/oblique/high/eye level/low), information value (given/new/ideal/real/centre/margin), framing (strong/weak/absent), salience feature, modality marker, repetition/extension/contradiction, layout, sound, editing, setting, audience constructed (not actual reception).
- Stage 1 structured list types: signifiers, actors, actions, affects, persons, entities. Sentiment is requested by v3 prompt but no separate field in inspected Terminology class: record mismatch, do not change contract here. Topic and demand candidates are present in Phase 1 codebook; do not treat as confirmed Stage 2 findings. Distinguish visual gaze demand from political demand.
- Shared codebook terms: modality.text/image/video/audio/asr/ocr; semiotic.observation/composition/salience; actor/topic/demand/signifier/affect candidate; nodal/floating/empty candidate; equivalence/difference chain, antagonistic frontier, collective subject, researcher-defined formation (downstream concepts); parliamentary/elite/grassroots; unspecified language/region/platform; explicit uncertainty; source/researcher/model-candidate/derived provenance.

## Phase 2 — Laclau and Mouffe
- Signifier, signified (inherited semiotics), element, moment, articulation, discourse, discursive formation, field of discursivity, nodal point, partial fixation, empty signifier, tendential emptiness, floating signifier, rival articulation, naming, representation.
- Political situation, political problem, political project, imagined order, political demand, democratic demand, popular demand, grievance, request, demand satisfaction, logic of difference, logic of equivalence, chain of equivalence, chain of difference (existing codebook term, theoretical status to review), common blockage, particularity.
- Subject position, collective identity, popular identity, collective subject, the people, opponent, political frontier, inclusion, exclusion, antagonism, obstruction of identity, adversary, disagreement, heterogeneity, dislocation, contingency, hegemony, hegemonic candidate, populist logic, affective investment, affective attachment, practice, representation. Agonism is explicitly marked extension in existing glossary; no core expansion.
- Exact locked schema node kinds: signifier, demand, subject_position, collective_identity, opponent, practice, affective_attachment, imagined_order.
- Exact relation kinds: articulates, maintains_difference, equivalence, opposes, obstructs_identity, identifies_with, organizes_meaning, represents_chain, contests_meaning, invests_affect.
- Exact signifier roles: element, moment, nodal, tendentially_empty, floating. Contextual role assertions, not permanent subclasses.
- Exact verdicts: supported_candidate, not_supported, insufficient_evidence. Prompt statuses also include not evidenced, tentative, not assessable. Not a populism score.
- Evidence envelope: source_text, stage1_observation, context; source ID, text, locator, evidence IDs; analysis, node, relation, source/target, configuration, interpretation, limitations, people ID, frontier ID, demand IDs, explanation.
- Review-only v2 memo terms: claim, positive_assertion, rival_reading, limitation, context ID, subject/object, relation kind, memo span, frozen memo, memo hash, unmapped labels. Distinguish from deployed locked core.
- Shared Discourse Graphs candidate mapping: Question, Claim, Evidence, Source, support/contradiction relation (verify upstream schema before mapping). Research claim is distinct from source speaker claim, and support is not equivalence.

## Project codebook instances (not new ontology classes)
- AI26 shared v4 proposal sign IDs: artificial_intelligence, large_language_model, algorithm, automation, data_centre, open_source, justice, freedom, security, responsibility, welfare_state, economic_growth, people, democracy, freedom_of_expression, sustainability, equality.
- AI26 formation IDs in v4 and Analysis v2: accelerationist, existential_risk, left_accelerationist, ai_safety, critical_ai, anti_ai.
- Analysis AI26 v2 signifier labels: artificial intelligence, AGI, frontier AI, superintelligence, abundance, innovation, existential risk, catastrophic risk, alignment, pacing, independent evaluation, AI race, democratic control, public interest AI, open weights, corporate concentration, labour, copyright, data centres.
- Analysis AI26 v2 topics: AI governance, AI political economy, AI labour and automation, AI creative work, AI infrastructure and environment, AI geopolitics, AI safety and catastrophic risk. Example registry names: Nick Srnicek, Alex Williams, Aaron Bastani, Eliezer Yudkowsky, Timnit Gebru, PauseAI. Do not infer labels for people from inclusion in registry.
- Public EP24 FI/PL v2 codebook labels: Kansallinen Kokoomus, Perussuomalaiset, Suomen Sosialidemokraattinen Puolue, Vihreä liitto, Vasemmistoliitto, Suomen Keskusta, Suomen ruotsalainen kansanpuolue, Suomen Kristillisdemokraatit, Liike Nyt, Prawo i Sprawiedliwość, Koalicja Obywatelska, Nowa Lewica, Konfederacja Wolność i Niepodległość, Trzecia Droga, Polskie Stronnictwo Ludowe; European Union, European Parliament election; people, Europe, freedom, security; Finland, Poland. Public codebook only, no EP24 research records.
- Hungary26 context file discovered; full nested vocabulary not yet inventoried. All project-specific aliases, labels and reference entries remain in their versioned codebooks, not duplicated as ontology classes.

## Source inventory and limits
Root main: [AI26 v4](https://github.com/TomiToivio/LaclauGPT/blob/main/codebooks/ai26/ai26.v4.yaml) (8dc5b1c).
Analysis main (paths relative to https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/):
- src/laclaugpt_data_analysis/stage0/contract.py (1b48143), config/stage0/ai26.yaml (09313c0), src/laclaugpt_data_analysis/prompts/stage0/relevance_v1.md (3f6e7b4)
- src/laclaugpt_data_analysis/prompts/stage1/ common_v3, preprocess_transcribe_v3, video_in_time_v3, image_and_frame_v3, semiotics_and_discourse_v3, structured_output_v3 (.md); multimodality/stage1_output.py (474c2a5), multimodality/schemas/mm_analysis_v1.json (cd5b9f9)
- multimodality/codebooks/public/stage1_semiotic_glossary_v1.yaml (37cf155), codebooks/public/phase1_v1.yaml (c444ab5), codebooks/public/multimodal_semiotics_v1.yaml (adcfe5a)
- discourse_theory/step_1_discourse_theory.py (fdedf4c), phase2/schemas/phase2_discourse_theory.schema.json (aba0385), phase2/glossary/discourse_theory_v1.yaml (b5bc14d), phase2/contract_v2.py (1d1e274), phase2/prompt.py (aab4825), analysis/phase_2/discourse_analysis/system_prompt_v2.md (ddad81c)
- codebooks/public/ai26_v2.yaml (3577eae), ep24_fi_pl_v2.yaml (745103f), hungary26_context_v1.yaml (466efeb).
This is a consolidated review list, not exhaustive field-by-field coverage certification. Remaining checks: full locked prompt, older/fallback prompt variants if actually routed, nested codebook values/aliases, source/collection contracts, runtime profile pins, and schema/codebook mismatches. Do not expand optional methods to achieve coverage. No manuscript changes. No OWL/graph implementation required now.

## Vocabulary activation register (owner directive, #293)

| Vocabulary | Status for core | Use and limits |
|---|---|---|
| Schema.org | Active application profile | Generic source/entity/action/event terms; verify actual field mapping. |
| Wikidata | Active enrichment vocabulary | Selected QIDs, property IRIs, aliases, qualifiers and references; cached/approved identity candidates, not mandatory online requests. [RDF](https://www.wikidata.org/wiki/Wikidata:RDF), [access](https://www.wikidata.org/wiki/Wikidata:Data_access). |
| Discourse Graphs | Active scope, mapping verification pending | Research claims/questions/evidence; do not identify with political discourse assertions. |
| LaclauGPT | Active local vocabulary | Existing Phase 0–2 contracts; locked roles and predicates unchanged. |
| ValueFlows | Passive/reserved | https://w3id.org/valueflows/ont/vf# ; [documentation](https://www.valueflo.ws/). Reference only, no import, extraction, mappings, validation or runtime dependency. |

Parliamentary data sources remain optional enrichment. Expanded DT canon and #284 are references/backlog only, not additional core classes. This table describes authorized scope, not deployment certification. Remaining coverage checks above are open.
