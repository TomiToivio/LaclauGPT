# Synthetic pipeline walkthrough

**Issue:** [#421](https://github.com/TomiToivio/LaclauGPT/issues/421)  
**Status:** proposal — ready to run with zero dependencies  

This document walks through a single complete pass of the Collection → Analysis → Visualization pipeline
using invented data only. No real sources, no API credentials, no research data are required. Anyone can
follow the steps on a machine with Python 3.10+ and Git.

---

## Step 1 — A synthetic source record

The pipeline's atomic unit is a **source record**. In Collection it arrives from an API or a scraped page; here we construct one by hand.

```json
{
  "id": "synthetic-001",
  "native_id": null,
  "url": "https://example.fakesite/post/42",
  "platform": "example",
  "title": "Why AI governance matters",
  "text": "Artificial intelligence will reshape our economy. We need regulation that balances innovation and safety.",
  "language": "en",
  "published_at": "2026-11-15T10:00:00Z",
  "collected_at": "2026-11-16T08:00:00Z",
  "media_urls": [],
  "project": "ai26",
  "arena": "public-debate",
  "_provenance": {"collector": "synthetic", "method": "hand-created fixture"},
  "_review": {"status": "approved", "reviewer": "agent-synthetic"}
}
```

Save this as `fixtures/synthetic/source_001.json` in any module repository (the shape matches
`schemas/mongodb_source_record_v1.json`; the `_provenance` / `_review` fields are agent annotations).

### What the pipeline expects next

Each source record must carry at minimum:

| Field | Type | Purpose |
| --- | --- | --- |
| `id` | string | Stable identifier across modules |
| `text` | string | Primary analysis target |
| `language` | string | ISO 639 code (e.g. `en`, `fi`) |
| `platform` | string | Source platform name |
| `project` | string | Project slug (`ai26`, `fi27`, `ep24`) |
| `_provenance` | object | Collector identity and method |

Missing fields trigger preprocessing warnings but do not stop the pipeline — they surface in the Stage 0
feature summary.

---

## Step 2 — Stage 0 (preprocessing)

Stage 0 runs language detection, basic feature extraction, topic routing and entity mention tagging. Here
is the same input after Stage 0 processing:

```json
{
  "id": "synthetic-001",
  "language": "en",
  "features": {
    "word_count": 22,
    "unique_tokens": 19,
    "has_media": false,
    "readability_score": 0.72
  },
  "topics": [
    {"topic_id": "ai_governance", "score": 0.85, "evidence": "AI governance"},
    {"topic_id": "innovation", "score": 0.60, "evidence": "innovation"}
  ],
  "entities_mentioned": [
    {"label": "artificial intelligence", "type": "concept", "start": 0, "end": 20},
    {"label": "regulation", "type": "signifier", "start": 65, "end": 76}
  ],
  "run_status": "completed"
}
```

### Implementation pointers

In the Data-Analysis module, Stage 0 lives under `multimodality/stage0_preanalysis.py`. The key contract:

```python
def preprocess(record: dict[str, Any]) -> dict[str, Any]:
    """Run all Stage 0 transformations on a source record.
    
    Returns the enriched record. Fields prefixed with _ are metadata;
    fields without _ prefix carry analytical results.
    """
    ...
```

The function is pure — given the same input it produces the same output, which makes it testable and replayable.

---

## Step 3 — Phase 1: Multimodal Social Semiotics (Kress & van Leeuwen)

Phase 1 analyzes *how* meaning is constructed visually and textually. For a text-only synthetic record, this
reduces to textual composition analysis:

```python
# Pseudocode — actual implementation in multimodality/phase1_composition.py
composition = analyze_composition(
    text="Why AI governance matters...",
    lang="en",
)
```

Key outputs for a text-only artifact:

| Output | Meaning |
| --- | --- |
| `given_new` | Information structure: what is presented as known vs new |
| `ideal_real` | How concrete instances are framed against abstract ideals |
| `normative_stance` | Presence of evaluative language |

For a synthetic video-bearing record, additional channels would be analyzed: visual composition, spatial arrangement, color symbolism, and audio prosody.

---

## Step 4 — Phase 2: Laclauian Discourse Theory

Phase 2 interprets the material through Laclau and Mouffe's framework. The synthetic record yields:

```json
{
  "id": "synthetic-001",
  "discourse_units": [
    {
      "unit_id": "du-001",
      "type": "articulation",
      "elements": [
        {"surface_form": "artificial intelligence", "role": "element_a"},
        {"surface_form": "economy", "role": "element_b"},
        {"surface_form": "reshape", "role": "linking_operation"}
      ],
      "partial_fixation": "AI → economic transformation (inevitable)",
      "demand": "need for regulatory balance",
      "floating_signifier_context": true,
      "hegemonic_tendency": "pro-governance"
    }
  ],
  "formation_alignment": ["ai safety", "ai critical"],
  "uncertainty_markers": [
    {"marker": "will", "type": "modal_hedge", "strength": "medium"}
  ]
}
```

### Key concepts used

| Concept | Operational definition | Evidence needed |
| --- | --- | --- |
| Articulation | Relation between elements where identity changes | Before/after identity states |
| Floating signifier | Signifier open to multiple competing meanings | Multiple possible readings |
| Demand | An unsatisfied need articulated as political claim | Verbs like "need", "must", "should" |
| Hegemony | Temporary stabilization of meaning | Dominant reading + contested alternatives |

---

## Step 5 — Output contract

Every analysis step writes to the runtime store following the canonical data contract
(`docs/CANONICAL_DATA_CONTRACT.md`). For synthetic work, the output directory structure looks like:

```
data/
├── ai26/
│   ├── stage0/
│   │   └── synthetic-001.json          # After Stage 0
│   ├── phase1/
│   │   └── synthetic-001.json          # After Phase 1
│   └── phase2/
│       └── synthetic-001.json          # After Phase 2
└── exports/
    └── synthetic-001.csv               # Flat export for dashboards
```

### Verification

The `scripts/verify_cross_module_fixture.py` script checks that a synthetic record flows correctly from
one module to the next, preserving its `id` and provenance. Run it:

```bash
python -m pytest scripts/verify_cross_module_fixture.py -v
```

---

## Quick start: one command

If you have the three module repositories checked out alongside this hub:

```bash
cd LaclauGPT-Data-Collection
python -m laclaugpt.collect --synthetic-count 1 --output ../LaclauGPT/data/collection_test/

cd LaclauGPT-Data-Analysis
python -m laclaugpt.analyze --input ../LaclauGPT/data/collection_test --project ai26

cd LaclauGPT-Data-Visualization
python -m laclaugpt.dashboard --project ai26 --port 8501
```

This creates a complete end-to-end flow with synthetic data, producing a local dashboard at
`http://localhost:8501` showing the fabricated analysis results.

---

## Why synthetic data first?

1. **Reproducibility** — anyone can verify the pipeline works without access to private datasets.
2. **Safety** — testing edge cases (malformed records, mixed languages, missing fields) never risks
   exposing real research data.
3. **Education** — new contributors see exactly what each module expects and produces.
4. **Regression guards** — synthetic fixtures survive dataset updates and schema migrations.

All synthetic examples in public repositories follow the principle: *if it looks like real research data,
it isn't synthetic enough*. Add `_provenance` tags to every synthetic record so downstream agents know
which results to trust and which to treat as proof-of-concept.

---

*Last updated: 2027-01-02 — Issue #421 shared floor standards.*
