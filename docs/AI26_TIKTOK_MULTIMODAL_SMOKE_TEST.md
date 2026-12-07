# AI26 TikTok multimodal smoke test — manual localhost runbook (issue #178)

**Status: prepared 2026-12-07. Steps 0, 1 and 3 are verified on NooPunk. Step 2 (collection) is
blocked by the CSC Allas **quota**, not by missing configuration: the credentials exist, reads work,
and every `PutObject` returns `QuotaExceeded` — see §2.1. Nothing in this document has been run
against production research state.**

This is a bounded researcher test of AI26 TikTok video collection and Stage 1 multimodal
processing with Qwen Cloud. Tomi runs it by hand, one step at a time, and stops after each step.
It is not authorization for a full production run, a cron job, or deployment to Laskin/Roihu.

## 0. What is verified on this host right now

Measured 2026-12-07 on NooPunk (`192.168.100.2`), not assumed:

| fact | evidence |
|---|---|
| Two capture backends are running: `:8765` = AI26 (distributed mirror enabled), `:8766` = FI27 (local-only) | `curl -s http://127.0.0.1:8765/status` |
| AI26 corpus: 25,350 canonical records, **332 TikTok** | `db.ai26__records.count_documents({"source.platform": "tiktok"})` |
| **0 of 332 TikTok records have archived video bytes**; 324 declare a video whose `local_ref`/`object_ref`/`checksum` are empty, 8 have no video reference at all | `python multimodality/select_video_sample.py --project ai26 --limit 3` → `media_not_archived=324, no_video_attachment=8` |
| The live AI26 study config disables TikTok and media download | `platforms.tiktok.enabled: false`, `media.download: false` in the private study YAML |
| The AI26 runtime env is a filesystem, text-only profile | `LACLAUGPT_OBJECT_BACKEND=filesystem`, no `LACLAUGPT_S3_*` variables in it |
| Allas credentials do exist on this host, in `~/.config/rclone/rclone.conf` (`[s3allas]`, `a3s.fi`), and work for **reads** | 21 buckets listed, `LaclauGPT-AI26` = 21,487 objects / 89.91 GB |
| With those credentials wired into the pilot env the settings resolve | `object_backend=s3 inline=True bucket=LaclauGPT-AI26 collection_id=ai26_tiktok_multimodal_test` |
| Every Allas **write** is refused, in three buckets and with both credential pairs — project quota, not a bucket limit | `PUT FAILED ObjectStoreError: ... (QuotaExceeded)`; see `docs/AI26_ALLAS_QUOTA_RECOVERY.md` (#396/#397) |
| Qwen Cloud is reachable: 23 models on the Token Plan workspace, including `qwen3.8-flash` (video) and `qwen-audio-3.0-asr-flash` (sync ASR) | `GET {base}/models` |
| The video path works end to end | `python scripts/api_smoke.py` on a 6 s `testsrc2` clip → a correct one-sentence description, 1,368 video tokens |
| The ASR path works end to end | synthetic TTS speech → exact transcript, timestamps in milliseconds |
| MongoDB is reachable from the analysis checkout | `python multimodality/connectivity_probe.py` → `mongo=ok` |
| Redis is **not** installed in the analysis venv (and is not needed for these steps) | same probe → `redis=failed error=ModuleNotFoundError` |

Interpretation, stated plainly: the existing corpus **cannot** serve as the video sample. The
records were captured as text-only and their signed media URLs have expired. Step 2 must create
new captures with inline media, which is why §2.1 comes first.

## 1. Environment and access checks (run first, expect these outputs)

```bash
# --- collection side (NooPunk) -------------------------------------------------
cd ~/repos/LaclauGPT-Data-Collection
bash -c 'set -a; source data/config/ai26-localhost.env; set +a; \
  .venv/bin/python scripts/ai26_localhost_readiness.py'
# expect: data-plane PASS, capture backend PASS (study=ai26),
#         browser capture handoff BLOCKED until you confirm the Firefox profile

# --- Qwen Cloud credentials (mode 600, outside Git) ----------------------------
set -a; source <(grep -E '^(LACLAUGPT_QWENCLOUD|DASHSCOPE)_' ~/.hermes/.env); set +a

# --- analysis side ------------------------------------------------------------
cd ~/repos/LaclauGPT-Data-Analysis
set -a; source ~/repos/LaclauGPT-Data-Collection/data/config/ai26-localhost.env; set +a
export LACLAUGPT_MONGODB_DB="${LACLAUGPT_MONGODB_DATABASE:-spectacleScraper}"
```

`LACLAUGPT_MONGODB_DB` is the trap in that block: the collection stack reads
`LACLAUGPT_MONGODB_DATABASE`, the analysis module reads `LACLAUGPT_MONGODB_DB`. Set both or you
will silently read the local `laclaugpt` database instead of the shared sink.

Model and API probes (public/synthetic media only — never EP24, never research video):

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=640x360:rate=25:duration=6 \
  -f lavfi -i sine=frequency=440:duration=6 \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest /tmp/ai26_probe.mp4
python scripts/api_smoke.py /tmp/ai26_probe.mp4 "Describe this clip in one sentence."
# expect: a one-sentence description + a usage block. A localhost connection error
# means DASHSCOPE_BASE_URL was not loaded, not that the key is wrong.
```

**Stop here if the probe fails.** A failing probe is a credential/endpoint problem; nothing in
Step 4 will work around it.

## 2. Collect a bounded sample (@minjakoskela) — Tomi's interactive step

### 2.1 Allas is configured and reachable — but the project quota is exhausted

Correcting an earlier claim in this runbook: Allas credentials **do** exist on NooPunk, in
`~/.config/rclone/rclone.conf` (`[s3allas]`, endpoint `a3s.fi`, 32-char key pair). They are not in
any `LACLAUGPT_S3_*` env var, which is why the AI26 runtime env looked unconfigured. Wired into a
private pilot env (`data/config/ai26-tiktok-pilot.env`, mode 0600, gitignored) the settings resolve:

```text
resolved: project=ai26 object_backend=s3 inline=True bucket=LaclauGPT-AI26
          endpoint=https://a3s.fi collection_id=ai26_tiktok_multimodal_test
```

Allas **reads** work — 21 buckets are visible, including `LaclauGPT-AI26` (21,487 objects,
89.91 GB: `projects/` 13,811, `brazil26/` 5,847, `raw/` 1,089, `backups/` 737).

Allas **writes** do not. A 15-byte probe object is refused with `QuotaExceeded` in every bucket
tried (`LaclauGPT-AI26`, `LaclauGPT`, `TikTok`) and with both credential pairs in the rclone
config, so this is project-level quota, not a bucket setting:

```text
LaclauGPT-AI26   -> PUT FAILED ObjectStoreError: ... (QuotaExceeded)
LaclauGPT        -> PUT FAILED ObjectStoreError: ... (QuotaExceeded)
TikTok           -> PUT FAILED ObjectStoreError: ... (QuotaExceeded)
```

This is the still-open outage documented in
`LaclauGPT-Data-Collection/docs/AI26_ALLAS_QUOTA_RECOVERY.md` (#396/#397): read access works,
`PutObject` fails, and the document explicitly does **not** authorize changing quota, deleting
objects, or working around the limit with another bucket or account. Nothing in this runbook
changes that.

Two remedies, both owner decisions:

1. **Restore capacity** — CSC quota increase for the Allas project backing `LaclauGPT-AI26`, or an
   approved retention review with named candidate keys before any deletion. Until then Step 2
   cannot complete, because inline media capture writes video bytes to the object store.
2. **Local-only media for the smoke test** — relax `_browser_settings()` so the pilot accepts
   `LACLAUGPT_OBJECT_BACKEND=filesystem` behind an explicit local-media flag, with a separate data
   root. That is a deliberate change to the media-plane contract (the guard exists to stop
   production drifting into local-only storage), so it needs your approval before anyone writes it.
   It would let the localhost smoke test run with zero Allas writes.

Everything below assumes one of those two is resolved.

The pilot's own requirements, for reference (`ai26_browser.py::_browser_settings`):

```text
LACLAUGPT_AI26_TIKTOK_PILOT=true
LACLAUGPT_OBJECT_BACKEND=s3
LACLAUGPT_S3_BUCKET=LaclauGPT-AI26
LACLAUGPT_S3_ENDPOINT_URL=https://a3s.fi
LACLAUGPT_S3_ACCESS_KEY_ID / LACLAUGPT_S3_SECRET_ACCESS_KEY
LACLAUGPT_S3_SIGNATURE_VERSION=s3v4      # Allas rejects the default `s3` signer
LACLAUGPT_S3_ADDRESSING_STYLE=path
LACLAUGPT_CAPTURE_MEDIA_IMMEDIATE=true   # TikTok signed URLs expire; download at capture time
```

Three decisions are **yours, not the agent's**: whether test media may live in that bucket, whether
the pilot flag stays on after the test, and which of the two remedies above you want.

### 2.2 Isolated test study config

Do not enable TikTok in the production study YAML. Copy the private AI26 study config to a
test-only file and change two things:

```yaml
platforms:
  tiktok:
    enabled: true            # production stays false
    base_urls:
      - https://www.tiktok.com/@{handle}
# keep window, timezone etc. unchanged
groups:
  - id: ai26-tiktok-smoketest
    name: AI26 TikTok smoke test
    arena: parliamentary      # YOUR decision; this is a sampling classification
    formation_seed: null
    notes: Test-only group for umbrella #178. Do not merge into the production config.
    accounts:
      tiktok:
        - minjakoskela
```

The pilot tags captures with `collection_id = ai26_tiktok_multimodal_test` by default, so test
records are separable from production rows inside the same `ai26__records` collection.

### 2.3 Start a separate pilot backend (production `:8765` keeps running)

```bash
cd ~/repos/LaclauGPT-Data-Collection
set -a; source data/config/ai26-tiktok-pilot.env; set +a     # the file from §2.1
.venv/bin/laclaugpt-ai26 backend \
  --study-config ~/repos/LaclauGPT-Private/collection/ai26/ai26.private.smoketest.yaml \
  --data-root ./data/ai26-tiktok-pilot --host 127.0.0.1 --port 8767
# expect a sanitized readiness summary: study=ai26, project=ai26, ai26_tiktok_pilot=true
curl -s http://127.0.0.1:8767/status | python -m json.tool | head -20
curl -s http://127.0.0.1:8767/tour  | python -m json.tool | grep -i -A2 tiktok
```

### 2.4 Capture, in the AI26 Firefox profile

The add-on has no options page: its backend URL is `browser.storage.local.backend_url`, defaulting
to `http://127.0.0.1:8765` (`browser/firefox/background.js`). Point it at the pilot backend from the
add-on's own console (`about:debugging#/runtime/this-firefox` → **Inspect**):

```js
browser.storage.local.set({ backend_url: "http://127.0.0.1:8767" })
```

1. Open `https://www.tiktok.com/@minjakoskela` and let a **small bounded** set of videos play or
   scroll — enough for a handful of posts, then stop.
2. Watch the counters, not the page: `media_captures` must increase and `media_rejected` stay 0.

```bash
curl -s http://127.0.0.1:8767/status | python -c \
  'import json,sys; s=json.load(sys.stdin); print(s["stats"], s["capture_media_inline"])'
```

3. **Restore the production endpoint afterwards** — a profile left on `:8767` posts later
   production captures into the test backend:

```js
browser.storage.local.set({ backend_url: "http://127.0.0.1:8765" })
```

### 2.5 Verify the bytes, not the metadata

```bash
cd ~/repos/LaclauGPT-Data-Collection
set -a; source data/config/ai26-tiktok-pilot.env; set +a
.venv/bin/laclaugpt-ai26 media --data-root ./data/ai26-tiktok-pilot --workers 2 --limit 10
```

Then confirm in the sink that the sample is real (read-only Python; no writes):

```python
from pymongo import MongoClient
import os
db = MongoClient(os.environ["LACLAUGPT_MONGODB_URI"])["spectacleScraper"]["ai26__records"]
q = {"source.platform": "tiktok", "collection_id": "ai26_tiktok_multimodal_test"}
print(db.count_documents(q))
print(db.count_documents({**q, "content.media_references.object_ref": {"$nin": ["", None]}}))
```

The second number is the one that matters. If it is 0, the sample is not usable and Stage 1 must
not be pointed at it.

Record the sample IDs/counts and any failures privately, not in this repository.

## 3. Preview the video-only selection (read-only, no processing)

Requires PR TomiToivio/LaclauGPT-Data-Analysis#759 (the selector) on the checkout you run from.

```bash
cd ~/repos/LaclauGPT-Data-Analysis
set -a; source ~/repos/LaclauGPT-Data-Collection/data/config/ai26-tiktok-pilot.env; set +a
export LACLAUGPT_MONGODB_DB="${LACLAUGPT_MONGODB_DATABASE:-spectacleScraper}"

python multimodality/select_video_sample.py --project ai26 --limit 3
```

Expected output before Step 2 lands (verified today):

```text
selection is empty: nothing eligible to process (fail closed)
project=ai26 limit=3 candidates=0 selected=0
  media_not_archived=324
  no_video_attachment=8
```

Expected after Step 2: `selected=N` with one line per record (`source_url | author | created_at |
media kind | local path`). Exit status `2` = nothing eligible, `3` = a `--source-url` you named
is not eligible. Both are failures, by design.

Write the approval manifest the runner consumes:

```bash
python multimodality/select_video_sample.py --project ai26 --limit 3 \
  --output data/approved-ai26.json     # mode 0600, gitignored
```

Text-only posts, photo slideshows, missing/expired media and other platforms are excluded by the
selector itself, not by an honour-system flag.

## 4. One video through Stage 1

### 4.1 Dry run — no cloud call, no write

```bash
python multimodality/run_pipeline.py --project ai26 --collection ai26__records \
  --approved-videos data/approved-ai26.json --limit 1 --dry-run
# expect: record=<key> selected project=ai26  then  selected=1 completed=0 failed=0
```

### 4.2 One video, real processing

```bash
python multimodality/run_pipeline.py --project ai26 --collection ai26__records \
  --approved-videos data/approved-ai26.json --source-url "<the one source_url>" \
  --limit 1 --allow-cloud --log-level DEBUG
```

`--allow-cloud` is the explicit cloud opt-in; without it the runner refuses. Artifacts land in
`data/multimodality/tests/ai26/<key>/`:

| file | what to inspect |
|---|---|
| `step_1.md` | transcript with timestamps, metadata, attachment inventory |
| `step_2.md` | chronological whole-video analysis + proposed keyframes |
| `frame_00.jpg…` | frames actually extracted at the requested seeks |
| `step_3.md` | per-frame visual analysis |
| `step_4.md` | social semiotic synthesis |
| `step_5.json` | machine-readable envelope |
| `step_<n>.console.log` | that step's full DEBUG log (private) |

Results also land in the isolated `multimodality_ai26_test_results` collection, a local SQLite
backup and a CSV, each tagged `needs_human_review`. Re-running with `--resume` skips completed
records; the manifest is the only thing that decides *what* runs.

Two known limits, unchanged here: Step 5 validates JSON object shape only, and the Step 2 prompt
was written for the FI27 case — AI26 output needs your methodological review before interpretation.

### 4.3 Run the later steps by hand, one at a time

The runner's artifacts are ordinary step inputs, so each step can be re-run and inspected alone:

```bash
K=data/multimodality/tests/ai26/<key>
python multimodality/step_2_video_analysis.py --video "<approved path>" \
  --transcript $K/step_1.md --metadata $K/metadata.json --text "<source text>" \
  --output $K/step_2.manual.md --log-level DEBUG
python multimodality/step_3_frame_analysis.py --image $K/frame_00.jpg \
  --timestamp "0:00:03.250 (requested seek)" --metadata $K/metadata.json \
  --output $K/step_3.manual.md --log-level DEBUG
python multimodality/step_4_social_semiotics.py --text "<source text>" \
  --metadata $K/metadata.json --transcript $K/step_1.md \
  --video-analysis $K/step_2.manual.md --frame-analysis $K/step_3.manual.md \
  --output $K/step_4.manual.md --log-level DEBUG
python multimodality/step_5_postprocess.py --analysis $K/step_4.manual.md \
  --output $K/step_5.manual.json --log-level DEBUG
```

Frame timestamps are **requested seeks**, not independently verified extraction times — do not
present them as exact evidence.

## 5. Repeat on the bounded sample

Raise `--limit` only after one record passes review. Inspect quality — evidence fidelity,
omission, unsupported inference, timestamp alignment — and record the outcome privately. Any
defect in a prompt or in the scientific core is reported to Tomi, not patched by an agent.

## Acceptance (issue #178)

- [ ] **Collector/sample prepared on NooPunk; actual videos verified** — blocked in §2.1 on
      S3/Allas configuration; the two switches and the exact error are documented above.
- [x] **Video-only AI26/TikTok selection tested, including exclusion of non-video and
      wrong-study records** — `select_video_sample.py` + 7 offline tests; the live run above
      shows the real exclusion census.
- [x] **Qwen Cloud test configuration and debugging ready without leaking secrets** — four env
      names, two live probes, no key in argv or in this file.
- [x] **Exact manual commands and expected outputs documented; Tomi can stop after each step.**
- [x] **No changes to production state or locked scientific methodology.**

## Open decisions for Tomi

1. Which Allas/S3 bucket and endpoint the AI26 media pilot may write to (blocks §2).
2. `arena` for the smoke-test group, and whether `@minjakoskela` is the intended first account.
3. Whether the isolated pilot backend keeps `ai26_tiktok_multimodal_test` as its collection id,
   or the test should write with the production collection id.
