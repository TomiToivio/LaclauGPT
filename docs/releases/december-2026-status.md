# December 2026 release status

> This report measures status; it does not edit the issue, the paper or any release.

- Deadline: **2026-12-31**
- Today: **2026-12-02**
- Days remaining: **29**
- Issue: [#149](https://github.com/TomiToivio/LaclauGPT/issues/149) — **OPEN**
- Checklist completion: **0/20** (0%)

## Release evidence

| Area | Evidence | Status |
| --- | --- | --- |
| Core release tags | 0.1.0 tag in 4/4 repositories | pre-release present; not a final year-end freeze
| AI26 project plan | `LaclauGPT_Ideological_Contestation_Over_AI.md` present, last changed 2026-11-30 | draft only; no submission evidence in this report |
| EP24 reprocessing | 10 cleaned country files; status note present | partial; full-country reprocessing not verified here |
| Zenodo dataset deposit | no dataset-deposit evidence is probed by this report | unverified / not started |
| KISS trackers | none open | open |

The 0.1.0 releases are explicitly marked **pre-release**; they are not evidence that the final core scope is frozen. The AI26 project plan is Tomi's; this report only records its existence and last commit date. The other three manuscripts are TBD.

## Checklist

### 1. Generic LaclauGPT core

- [ ] Deliver an extremely simple, clear, generic discourse-analysis pipeline suitable for political discourse across projects, including AI26 and EP24 (and future projects such as FI27).
- [ ] Keep common collection, analysis and visualization functionality generic. Put project-specific questions, context and configuration outside the core; allow a post to belong to multiple projects without duplicating common processing.
- [ ] Maintain the distributed architecture where necessary: desktop collection, GPU/HPC analysis, web-server visualization. Keep the existing Laskin and CSC Roihu deployment requirements working.
- [ ] Make every processing step easy for a human researcher to locate, understand, run, test and reproduce. Prefer one clearly named main Python file per step, with small, clearly named auxiliary modules where needed.
- [ ] Use straightforward Python, explicit data flows, readable names, concise comments, simple configuration and minimal dependencies. Avoid unnecessary abstractions, wrappers, frameworks, indirection and overengineering.
- [ ] Document inputs, outputs, models, prompts, versions, configuration and reproducible execution. Make failures visible and resumable.
- [ ] Verify end-to-end operation for AI26 and EP24, including collection/import, analysis and human-readable outputs/dashboard as appropriate.
- [ ] Tag and document a stable year-end core release after verification. Freeze its scope/API/schema and permit necessary bug, security, reproducibility and data-quality fixes. Do not freeze known broken behavior.

### 2. Optional functionality belongs outside the core

- [ ] Inventory existing functionality and distinguish **essential scientific functionality** from optional, experimental or speculative functionality.
- [ ] Isolate optional functionality through simple modules/plugins, explicit configuration or separate repositories as appropriate. The default pipeline must work without them.
- [ ] Prefer a small explicit extension interface only where genuinely needed; do not turn plugin architecture itself into a new experimental project.
- [ ] Preserve existing usable functionality and data compatibility; migrate rather than indiscriminately delete.
- [ ] PCM and NoöPunk are optional experimental members of the LaclauGPT family, not dependencies of the academic pipeline. Defer speculative theory, agent-based simulation and other experimental extensions until the basics are finished.

### 3. Paper

- [ ] Finish the first AI26 paper as a simple, clear, academically defensible account of the research question, method, data, findings, evaluation and limitations.
- [ ] Align the implemented core and documented methodology with the actual paper; do not invent methods or expand theoretical scope just to accommodate experimental features.
- [ ] Prepare the submission before year-end. **LaclauGPT_Ideological_Contestation_Over_AI.md is Tomi's to edit**; agents may provide evidence, checks, suggestions and supporting documentation but must not overwrite it. The other three manuscripts are TBD.

### 4. Datasets

- [ ] Complete EP24 reprocessing using the stable pipeline, covering the agreed full country datasets rather than just the 500-video test subsets. Track completion, errors and exclusions, and verify exports.
- [ ] Prepare and deposit the legacy EP24 datasets in Zenodo, including appropriate metadata, documentation, provenance, licensing/access conditions and citations. Respect platform terms, privacy, research ethics and existing access restrictions.
- [ ] Prepare documented, validated reprocessed EP24 datasets and AI26 research outputs for appropriate archiving/reuse. Distinguish legacy and reprocessed versions and record release/model/prompt/configuration provenance.
- [ ] Check completeness, duplicates, schema consistency and human readability; retain machine-readable provenance without cluttering researcher-facing exports. Record any remaining limitations honestly.

## Blockers and next actions

- Final release gate: verify the generic AI26/EP24 path, tag and document a stable core, then freeze scope/API/schema.
- AI26 plan gate: Tomi's project plan must be submission-ready; agents may not edit `LaclauGPT_Ideological_Contestation_Over_AI.md`. The other three manuscripts are TBD.
- Dataset gate: complete full-country EP24 reprocessing and verify exports before any Zenodo deposit.
- Keep the issue open until the deadline work is actually ready; do not close it from a status run.

## Machine-readable snapshot

```json
{
  "checkboxes": {
    "checked": 0,
    "total": 20
  },
  "days_remaining": 29,
  "deadline": "2026-12-31",
  "ep24": {
    "cleaned_country_files": 10,
    "countries": [
      "bulgaria",
      "croatia",
      "finland",
      "france",
      "germany",
      "hungary",
      "poland",
      "portugal",
      "spain",
      "sweden"
    ],
    "directory": "/mnt/workspace/LaclauGPT-Private/analysis/ep24_reprocess/data/by_country",
    "status_file": "/mnt/workspace/LaclauGPT-Private/analysis/ep24_reprocess/codebooks/IMPLEMENTATION_STATUS.md",
    "status_file_present": true
  },
  "issue": "OPEN",
  "kiss_open": [],
  "paper": {
    "bytes": 44446,
    "last_commit_date": "2026-11-30",
    "path": "/mnt/workspace/LaclauGPT/LaclauGPT_Ideological_Contestation_Over_AI.md",
    "present": true
  },
  "releases": [
    {
      "prerelease": true,
      "published_at": "2026-12-01T10:51:56Z",
      "repo": "LaclauGPT",
      "tag": "0.1.0",
      "url": "https://github.com/TomiToivio/LaclauGPT/releases/tag/0.1.0"
    },
    {
      "prerelease": true,
      "published_at": "2026-12-01T10:54:44Z",
      "repo": "Data Collection",
      "tag": "0.1.0",
      "url": "https://github.com/TomiToivio/LaclauGPT-Data-Collection/releases/tag/0.1.0"
    },
    {
      "prerelease": true,
      "published_at": "2026-12-01T10:58:10Z",
      "repo": "Data Analysis",
      "tag": "0.1.0",
      "url": "https://github.com/TomiToivio/LaclauGPT-Data-Analysis/releases/tag/0.1.0"
    },
    {
      "prerelease": true,
      "published_at": "2026-12-01T11:02:46Z",
      "repo": "Data Visualization",
      "tag": "0.1.0",
      "url": "https://github.com/TomiToivio/LaclauGPT-Data-Visualization/releases/tag/0.1.0"
    }
  ],
  "today": "2026-12-02"
}
```
