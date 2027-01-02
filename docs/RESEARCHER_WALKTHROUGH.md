# Researcher Walkthrough — From Raw Source to Insight

> **Trace one record through Collection → Analysis → Visualization**

This guide follows a single source record (e.g., an X post about AI policy) as it moves through the LaclauGPT pipeline, explaining every decision point and showing where to verify the data at each stage.

---

## Step 1: Collection — Acquiring Sources (LaclauGPT-Data-Collection)

### What happens

A social media post is captured via either:
- **Post-API** (`capture_server.py`): Direct API call with user credentials
- **Crawl** (`crawl.py`): Browser automation scraping public content

### Key files

| File | Role | Research Question |
|------|------|-------------------|
| `capture_server.py` | HTTP handler for incoming captures | How do we know which sources to collect? |
| `models.py` | Validation schemas | What fields must every record have? |
| `realtime/analysis_eligibility.py` | Project eligibility checks | Why was this included/excluded? |
| `handoff.py::build_handoff()` | Envelope creation | What info travels to Analysis? |

### Research verification points

✅ **Check**: Every record has a unique `source_url` field  
✅ **Check**: Provenance metadata includes capture method and timestamp  
✅ **Check**: Exclusion reasons are logged (not silently dropped)  

📖 **Deep dive**: Read `docs/COLLECTION_PIPELINE_MAP.md` for the full collection architecture.

---

## Step 2: Stage 0 — Preprocessing & Normalization (LaclauGPT-Data-Analysis)

### What happens

Raw captures enter the analysis pipeline through `stage0/cli.py`:

1. **Ingestion** — Records arrive via stdin or MongoDB cursor
2. **Validation** — Check required fields, normalize types, fix encoding issues
3. **Canonical form** — Convert heterogeneous raw formats to standard schema
4. **Storage** — Write cleaned records to staging directory

### Key files

| File | Role | Research Question |
|------|------|-------------------|
| `stage0/cli.py` | Main entry point | How do I run stage0 on my dataset? |
| `staging/stager.py` | Local cache management | Where do downloaded media go? |
| `staging/models.py` | Data contracts | What does a canonical record look like? |
| `staging/__main__.py` | Module execution | How to invoke standalone? |

### Canonical record schema

Every processed record has these fields:

```json
{
  "source_url": "https://twitter.com/user/status/123",
  "provenance": [
    {"method": "post_api", "timestamp": "2027-01-02T12:00:00Z"}
  ],
  "content": {
    "text": "Post text content...",
    "title": null,
    "language": "en",
    "media_references": [{"url": "...", "local_path": "/cache/img.jpg"}]
  },
  "source": {
    "platform": "x",
    "author": "@username",
    "created_at": "2027-01-01T10:00:00Z",
    "country": "US"
  }
}
```

### Research verification points

✅ **Check**: All original metadata preserved (nothing lost in normalization)  
✅ **Check**: Media references link to local cache paths  
✅ **Check**: Language detection matches actual content  

📖 **Deep dive**: Read `docs/PIPELINE_MAP.md` for the full analysis architecture.

---

## Step 3: Discourse Theory Stages (LaclauGPT-Data-Analysis)

### What happens

Stage 1 and Stage 2 analysis transforms canonical records into discourse evidence:

- **Stage 1**: Social semiotic analysis - identify multimodal elements (images, video, audio)
- **Stage 2**: Discourse theory analysis - extract formations, signifiers, frontiers
- **Periodic summaries**: Generate time-series reports of discourse shifts

### Key files

| File | Role | Research Question |
|------|------|-------------------|
| `stages/runner.py` | Pipeline orchestrator | How do stages execute in order? |
| `discourse_theory/*.py` | Core analysis | How are discursive positions identified? |
| `ai26_graph_publish/` | Knowledge graph | How are entities linked? |
| `periodic_summary/*.py` | Summaries | How do we track changes over time? |

### Methodological notes

Stage 2 uses discourse theory to identify:
- **Signifiers**: Keywords/phrases appearing repeatedly
- **Formations**: Clusters of related signifiers
- **Us/Them frontiers**: Political positioning markers  
- **Affects**: Emotional valence patterns

The key insight: discourses aren't about *what* is said but *how* it's said.

### Research verification points

✅ **Check**: Each analysis result traces back to specific source texts  
✅ **Check**: Signifier frequency counts match manual spot-checks  
✅ **Check**: Formation boundaries respect theoretical criteria (not arbitrary clustering)  

---

## Step 4: Export & Merge Review (LaclauGPT-Data-Visualization)

### What happens

Analysis results move to the visualization repo for dashboard rendering and expert review:

1. **Export** — CSV/DATS conversion from DA exports modules
2. **Merge lab** — Human experts review automated entity clustering
3. **Dashboard** — Streamlit app renders decisions as interactive charts

### Key files

| File | Role | Research Question |
|------|------|-------------------|
| `dashboards/app.py` | Main dashboard | How do I navigate the visualizations? |
| `ep24_merge_lab/review/inventory.py` | Decision units | How are merge clusters organized? |
| `ep24_merge_lab/review/runner.py` | Review execution | How do humans correct automated work? |

### Expert review process

The merge lab creates "decision units" — things a human reviews:
- **Clusters**: Groups of labels the system thinks refer to same entity
- **Candidates**: Labels where matcher found alternatives

Reviewers accept/correct/decline merges, producing a validated inventory.

### Research verification points

✅ **Check**: Each dashboard chart traces back to a specific MongoDB query  
✅ **Check**: Review decisions are saved as JSON documents  
✅ **Check**: Country/actor labels include provenance metadata  

📖 **Deep dive**: Read `docs/VISUALIZATION_PIPELINE_MAP.md` for visualization architecture.

---

## Common Issues & Solutions

| Problem | Likely cause | Fix direction |
|---------|--------------|---------------|
| Record missing from analysis | Capture failed validation | Check `source_url` uniqueness and `provenance` fields |
| Periodic summary has gaps | Missing records in window | Verify `published_at` timestamps not corrupted |
| Chart doesn't render | Empty dataset after filters | Check database connectivity and query parameters |
| Merge lab shows wrong clusters | Poor string matching thresholds | Adjust similarity settings in `review/providers.py` |

---

## Quick Start Commands

### Run full pipeline on sample data

```bash
# 1. Collect (from Data-Collection)
python -m laclaugpt_data_collection.crawl --seed-list sources.txt

# 2. Stage 0 preprocess (from Data-Analysis)
PYTHONPATH=/path/to/LaclauGPT-Data-Analysis/src python -m laclaugpt_data_analysis.stage0.cli \
  --input collected_records.jsonl \
  --output stage0_cleaned.jsonl

# 3. Run analysis stages
LACLAUGPT_LLM_MODE=qwen-cloud bash scripts/run_ai26_laskin.sh --once

# 4. Export for visualization
python src/laclaugpt_data_analysis/exports/export_dats_csv_tables.py --run-dir /analysis/output

# 5. View dashboard (local)
cd dashboards && streamlit run app.py --server.port 8501
```

### Verify record at each stage

```bash
# Check collection status
grep "source_url=https://..." logs/handoff_audit.json | tail

# Check stage0 output quality
head -n 1 stage0_cleaned.jsonl | jq .

# Check analysis results in MongoDB
mongosh mongodb://localhost/ai26?authSource=admin
> db.analysis_results.find({source_url: "https://..."}).pretty()

# Check dashboard data freshness
curl http://localhost:8501/api/status | jq .
```

---

## Contributing Notes

When improving any stage of the pipeline:

1. **Preserve provenance** — Never lose audit trail information
2. **Type everything** — Add type hints to all public functions
3. **Document why** — Comment methodological reasoning, not just code logic
4. **No silent drops** — Log every failure; never swallow exceptions
5. **One file per step** — Clear separation of concerns makes tracing easier

---

*Generated from multi-repo inspection as of 2027-01-02. Update when pipeline structure changes.*
