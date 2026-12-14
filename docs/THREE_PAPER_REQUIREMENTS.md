# Three-paper requirements baseline (2026-12-14)

Owner order #372: AI26 and EP24 parallel P0, Discourse Machine P2. Read-only manuscript revisions inspected: AI26 blob 991510f826f1ad38d80185f19aea6d223fa851ec; Discourse Machine blob 6044056261b391775a9df3e81023fa19c800871d. EP24 publisher metadata and UH abstract verified (https://doi.org/10.20901/an.23.06); [full text](https://hrcak.srce.hr/file/508014) checked at pp. 181–182. Do not treat this matrix as completed acceptance.

| Requirement | Source | Current evidence | Gap / acceptance |
|---|---|---|---|
| Source identity, date, language, speaker, collection provenance | AI26 §4.6 | Existing canonical records and Phase 1/2 handoff | Verify actual persisted fields and segment-parent link on both hosts |
| Original media/text and derived representations | AI26 §4.4, §4.6; Discourse Machine Multimodality | Existing five-step media runner | Verify audio availability, timestamps, OCR, translation lineage, preserve raw and derived separately |
| Represented participants, actions, interaction, composition and cross-modal relations | AI26 §4.4 | Analysis core_output.py blob 65cfff98954876465a08832aa500d49952de0fc8: seven fields | Verify real image/video canaries; no removal of existing descriptions |
| DT signifiers, demands, identity, articulation, equivalence/difference, frontier, hegemony | AI26 §4.2, §4.6 | Nine structured category lists in same file | Preserve existing schema; additive evidence-linked records as needed; explicit role/relations and abstention |
| Affective investment, future visions, conditional Palonen formula | AI26 §4.2, §4.6 | Existing prose and Phase 1 narrative_affect; structured DT lists do not explicitly separate these | Add optional/versioned outputs only after current schema audit; distinguish affect from sentiment; no forced populism |
| Evidence span, field, model/prompt, uncertainty, review | AI26 §4.6 | Prompt hash, provisional status, limitations in compact mode | Per-code evidence and provenance not established by string lists; validate source pointers; no invented locators |
| Persistent entity/codebook | AI26 §4.6 | Analysis #833, umbrella #313, private #270 | Verify contextual distinctions, abstentions, alias history and no cross-project leakage |
| Three arenas, source frame and comparison | AI26 §5.1 | Existing project codebooks and collection | Verify arena/source manifests, unknown handling; no mandatory expansion delaying current Finnish stream |
| Human evaluation protocol | AI26 §5.2–5.4 | Manuscript design | Preserve reviewability now; actual independent coding and scientific validation later, no fabricated results |
| EP24 legacy compatibility | Published EP24 DOI and restricted legacy baseline | Published methods and dashboard inventory below | Inventory original fields/types/nulls, filters, charts, exports, cohort coverage and semantics in authorized environment; versioned mapping; preserve originals; compare same authorized sample before/after |
| Discourse Machine additional strategies | Four theories, Analytical Strategies, Ontology | Existing optional extensions | Preserve already implemented features, defer new RDF/graph and other strategies unless explicitly required |
| Privacy and publication | AI26 §5.4; owner directive | #448 strict disclosure gate | No EP24 cloud inference, no Zenodo actions, private dashboard parity, verify public view disclosure independently |

Acceptance: pin revisions, use synthetic fixtures for public tests and approved restricted data for live parity, report unknowns and errors rather than claiming success. No feature removal without approval. Operational tracking #334, #342, Analysis #905, Visualization #423 and private #245. This is a requirements inventory, not authorization to rewrite locked core.

## Two-stage requirements and evidence (#371, #372)

The [Analysis contract](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/62f4b0b134886f4e1b15ea0c97bd318aa2cb6fa9/analysis/core_output.py) defines seven descriptive and nine interpretive categories. The following crosswalk uses published source descriptions and the existing schema. It introduces no extra scientific step.

| Source | Existing fields | Evidence rule |
|---|---|---|
| Kress and van Leeuwen, [Reading Images](https://www.routledge.com/Reading-Images-The-Grammar-of-Visual-Design/Kress-van-Leeuwen/p/book/9780415672566) | `representation`, `interaction`, `composition` | Describe who appears, what happens and how framing, gaze or layout direct attention. Abstain on unavailable video. |
| Kress, [Multimodality](https://doi.org/10.4324/9780203970034) | `language`, `actors_signifiers` | Attribute speech, preserve consequential wording and locate visible signs. Keep translations alongside originals. |
| van Leeuwen, [Introducing Social Semiotics](https://doi.org/10.4324/9780203647028) | `narrative_affect` | Record sequence, rhythm and displayed cues. Separate readings of affect from claims about private feelings. |
| Kress and van Leeuwen, [Multimodal Discourse](https://www.bloomsbury.com/us/multimodal-discourse-9780340608777/) | `intermodal_relations` | Compare aligned modes. A caption may contradict speech. Preserve segment times and identify missing tracks. |

### How Weatherby supports the core

[Language Machines](https://www.upress.umn.edu/9781517919320/language-machines/) (2025, registered as `weatherby_2025`) supports AI26 §4.3 by treating language models as a way to study relations within language. Our methodological inference connects that account to Laclau’s articulation in §4.2. For example, “open AI” may be linked to public ownership in one speech and competition in another. Record the words and speakers first. Then test which demands and subject positions give “open” its different meanings. Model similarity alone cannot establish a floating signifier, antagonism or hegemony. Seek contrary cases before making corpus claims.

Set aside Esposito’s *Artificial Communication* pending a separate assessment. No general verdict on theoretical compatibility follows. Defer Carpentier’s *The Discursive-Material Knot* and downstream extensions to #373.

### EP24 replay checks

| Published basis | Test in restricted environment | Status |
|---|---|---|
| pp. 181–182, Whisper, LLM and ManifestoBERTa | Match per-video original and translated transcripts, LLM output, classifier labels and nulls by legacy ID. Keep model families distinct. | [Dashboard inventory](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/blob/main/docs/EP24_PARITY_263.md) reports absent Topics and ManifestoBERTa views for the documented export. Recheck current data. |
| p. 182, synthetic profiles | Compare profile, country and platform filters, record IDs, chart totals and exported rows. Do not equate profile with party mentioned. | Pending authorized comparison. |
| p. 182, duration and country counts | Reproduce the paper cohort with 9, 10 and 11 second boundary cases. Keep 10 seconds. Compare Croatia 1,376, Bulgaria 1,709 and Hungary 1,894 only for matching cohorts. Log exclusions and duplicates separately. | Published reference counts only. Keep full archival records intact. |

### Execution and remaining checks

[Analysis #914](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/pull/914) isolates optional imports and failures. Synthetic text checks exercised both projects in standard and structured mode. No live model or restricted cohort was used. Before rollout, identify consumers that need explicit DNA or RDF selection. Confirm the settings used by each scheduled worker.

Use [canonical contract §§6–10 and 14](CANONICAL_DATA_CONTRACT.md) for identity and provenance. Retain the same object ID in JSON, graph node, RDF resource and dataframe row. Map source-unit references to evidence edges and an exploded object-to-unit table. Carry review status, prompt hash and provenance ID. Validate that round trips preserve each object–unit pair and reject dangling references. The compact string lists alone lack per-code evidence pointers. Never manufacture them from retrieved context. Production mapping, OWL alignment, media tests, optional strategy manifests and restricted parity remain open. No changes to locked prompts or manuscripts.

Edited collaboratively by Tomi Toivio + LaclauGPT + Language + Internet.

LaclauGPT
