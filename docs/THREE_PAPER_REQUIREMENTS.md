# Three-paper requirements baseline (2026-12-14)

Owner order #372: AI26 and EP24 parallel P0, Discourse Machine P2. Read-only manuscript revisions inspected: AI26 blob 991510f826f1ad38d80185f19aea6d223fa851ec; Discourse Machine blob 6044056261b391775a9df3e81023fa19c800871d. EP24 publisher metadata and UH abstract verified (https://doi.org/10.20901/an.23.06); full text retrieval unsuccessful in this session. Do not treat this matrix as completed acceptance.

| Requirement | Source | Current evidence | Gap / acceptance |
|---|---|---|---|
| Source identity, date, language, speaker, collection provenance | AI26 §4.6 | Existing canonical records and Phase 1/2 handoff | Verify actual persisted fields and segment-parent link on both hosts |
| Original media/text and derived representations | AI26 §4.4, §4.6; Discourse Machine Multimodality | Existing five-step media runner | Verify audio availability, timestamps, OCR, translation lineage, preserve raw and derived separately |
| Represented participants, actions, interaction, composition and cross-modal relations | AI26 §4.4 | Analysis core_output.py blob 4069da78d876945241d0329ebbfade137f5e6ccb: seven fields | Verify real image/video canaries; no removal of existing descriptions |
| DT signifiers, demands, identity, articulation, equivalence/difference, frontier, hegemony | AI26 §4.2, §4.6 | Nine structured category lists in same file | Preserve existing schema; additive evidence-linked records as needed; explicit role/relations and abstention |
| Affective investment, future visions, conditional Palonen formula | AI26 §4.2, §4.6 | Existing prose and Phase 1 narrative_affect; structured DT lists do not explicitly separate these | Add optional/versioned outputs only after current schema audit; distinguish affect from sentiment; no forced populism |
| Evidence span, field, model/prompt, uncertainty, review | AI26 §4.6 | Prompt hash, provisional status, limitations in compact mode | Per-code evidence and provenance not established by string lists; validate source pointers; no invented locators |
| Persistent entity/codebook | AI26 §4.6 | Analysis #833, umbrella #313, private #270 | Verify contextual distinctions, abstentions, alias history and no cross-project leakage |
| Three arenas, source frame and comparison | AI26 §5.1 | Existing project codebooks and collection | Verify arena/source manifests, unknown handling; no mandatory expansion delaying current Finnish stream |
| Human evaluation protocol | AI26 §5.2–5.4 | Manuscript design | Preserve reviewability now; actual independent coding and scientific validation later, no fabricated results |
| EP24 legacy compatibility | Published EP24 DOI and restricted legacy baseline | Prior replay reports, not a new inspection | Inventory original fields/types/nulls, filters, charts, exports, cohort coverage and semantics in authorized environment; versioned mapping; preserve originals; compare same authorized sample before/after |
| Discourse Machine additional strategies | Four theories, Analytical Strategies, Ontology | Existing optional extensions | Preserve already implemented features, defer new RDF/graph and other strategies unless explicitly required |
| Privacy and publication | AI26 §5.4; owner directive | #448 strict disclosure gate | No EP24 cloud inference, no Zenodo actions, private dashboard parity, verify public view disclosure independently |

Acceptance: pin revisions, use synthetic fixtures for public tests and approved restricted data for live parity, report unknowns and errors rather than claiming success. No feature removal without approval. Operational tracking #334, #342, Analysis #905, Visualization #423 and private #245. This is a requirements inventory, not authorization to rewrite locked core.

Edited collaboratively by Tomi Toivio + LaclauGPT + Language + Internet.

LaclauGPT
