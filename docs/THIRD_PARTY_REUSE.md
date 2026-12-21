---
document: docs/THIRD_PARTY_REUSE.md
status: reuse-diligence register — PLAN ONLY, no implementation authorised
scope: DATS, 4CAT, Zeeschuimer, LaclauGPT-TikTok-Scraper (legacy)
owner: Tomi Toivio
accessed: 2026-12-21
related: docs/INTEGRATION_DATS_ASSESSMENT.md, docs/INTEGRATION_4CAT_ASSESSMENT.md, docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md, docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md, docs/REPOSITORY_ROLES.md
---

# Third-party reuse register

> **Plan only.** This is a diligence register, not a licence grant and not an implementation plan. It
> records what may be reused, in which form, under which terms, and who answers for it. Nothing here
> authorises copying a file. A copy requires the checklist in §1.3 to be completed first.

## 1. The governing rule

### 1.1 Decisions

Every external system we look at gets exactly one decision per reusable element. The vocabulary is the
one already used by the three assessments; it is repeated here because this register is what an
implementer will actually open.

| Decision | Means | Licence consequence |
|---|---|---|
| **interop** | We read or write a documented external format. No third-party code enters our tree. | None. A published file format and the field names in it are facts, and re-implementing a reader for a published format is not copying. |
| **adapt the idea** | We implement a data-model or methodological idea independently, in our own code, from our own analysis of the problem. | None, provided no expression is carried over: no copied function bodies, no copied constant tables, no copied comments. The idea is credited in the document that adopted it. |
| **wrapper** | We call the external system as a separate running service through its own interface. | None. The external system keeps its own licence; we inherit only its runtime dependencies, which are then listed in the deployment profile. |
| **copy** | Third-party source text enters our repository. | **The copied file keeps its own licence.** Our CC0-1.0 dedication does not reach it, and the file must be marked, noticed and attributed as §1.2 requires. `copy` requires explicit owner approval before it happens. |
| **reject** | We take nothing: not code, not format, not service. | None. |

### 1.2 Three sentences that decide most arguments

1. **Our repositories are CC0-1.0** (`LICENSE` at the root of the hub and of each module). CC0 is a
   public-domain dedication of *our* copyright interest. It cannot dedicate, waive or relicense anyone
   else's. **Third-party code is never blanket-relicensed as CC0**; a copied MPL-2.0 file stays MPL-2.0
   and a copied Apache-2.0 file stays Apache-2.0, in our tree, with its notice.
2. **When the terms are unclear, the default is `interop` or independent implementation, not copying.**
   Unclear terms are a reason to write a reader/writer for a documented format or to implement a
   published method from the literature — not a reason to copy and hope.
3. **Interop and idea-adaptation create no notice obligation and no licence mixing**, which is why every
   record below lands on one of them. `copy` is recorded only where it has actually been approved, and
   today no such approval exists for any of the four systems.

### 1.3 Checklist before copying any file (any of these systems)

Work through it in order. If any step is uncomfortable, stop and re-decide as `interop`.

1. **Pin the revision.** `git -C <clone> rev-parse HEAD`, then read the file at that commit
   (`git show <sha>:<path>`). Never read the default branch of a moving project for a diligence decision.
2. **Read the file header, not only the project `LICENSE`.** A project-level licence can be overridden
   per file or per directory; 4CAT ships a separate `LICENSE-3PARTY` for bundled components, which is
   exactly the case where the top-level file is not the answer.
3. **Check for a `NOTICE` or `ATTRIBUTION` file** and copy its content into our notice if anything is
   copied.
4. **Record the SHA-256 of the exact bytes you are about to add.** It is the only thing that makes a later
   audit cheap.
5. **Mark the copied file**: original copyright line, upstream URL, pinned SHA, and the licence of that
   file, in the file itself.
6. **Do not touch the copied file's licence text.** Do not re-header it as CC0. Do not add the project's
   collaborative note in a way that implies our authorship of the third-party expression (state the
   provenance instead).
7. **Add the file to this register** with the decision changed to `copy`, and say what was copied and why
   independent implementation was rejected.
8. **Add a test that fails if the copied behaviour drifts** from the documented upstream behaviour, so the
   copy cannot silently become a fork.

### 1.4 Maintenance owner

Every record below names one owner with authority to change the decision. For all four records the owner
is **Tomi Toivio (tomi.toivio@helsinki.fi)**, who is also the copyright holder of the CC0 repositories and
therefore the only person who can approve a `copy`. A named owner is not bureaucracy: the rule that
"terms must be re-checked" is worthless without someone who is answerable for the re-check.

**Re-assessment triggers** (any one of these makes the record stale, and a stale record is not a licence):

- an upstream release that touches the files or formats named here;
- a change of decision in this register (especially anything → `copy`);
- a new licence file, `NOTICE` or relicensing announcement upstream;
- our own repository licence changing away from CC0-1.0;
- a paper or DOI being published for a system that currently has none (§2.1).

---

## 2. Records

### 2.1 DATS — Discourse Analysis Tool Suite

| Field | Value |
|---|---|
| **Upstream** | https://github.com/uhh-lt/dats |
| **Revision read** | `25ac4d211356` (upstream date 2026-12-02), recorded in `docs/INTEGRATION_DATS_ASSESSMENT.md` |
| **Licence** | **Apache-2.0.** Verified twice in the assessment: the repository `LICENSE` file, and `backend/pyproject.toml:16` declaring `license="Apache-2.0"` with `license-files = ["../LICENSE"]`. |
| **Attribution / DOI** | **No archival DOI verified.** A Zenodo search for the suite's title on 2026-12-21 returned no record. The attribution record is therefore the upstream repository plus the pinned commit. The University of Hamburg lists an adjacent *D-WISE Tool Suite* publication, which is **not** a DATS paper and must not be cited as one. **Action if a DATS citation is ever needed: check the upstream README/`CITATION` file for a DOI before citing, and add it to this row.** |
| **What is reused** | `interop` for the `eximport` per-entity export/import contract (documents, codes, sentence/span/bbox annotations, tags, memos, COTA, whiteboards, prompts, project metadata, timeline analysis, experiments, folder, user). `adapt` for three ideas: inter-annotator agreement (κ/α computed on our own review records), concept-over-time refinement as a versioned concept list mapped to review states, and the near-duplicate detection idea. `reject` the workbench itself (FastAPI/Postgres/Weaviate/Elasticsearch/Ray/vLLM/Docling/React, Docker-first). |
| **Existing LaclauGPT counterparts** | `LaclauGPT-Data-Analysis/src/laclaugpt_data_analysis/{interoperability,dats_review}.py` (review-state model, annotation objects); `LaclauGPT-Data-Collection/src/laclaugpt_data_collection/integrations/interoperability.py` (`import_dats_document`, documents only); `LaclauGPT-Data-Visualization/src/laclaugpt_visualization/interoperability.py` (`dats_review_view`, `export_dats_review`). Agreement between coders is **absent** on our side — that is a real gap, and it is a gap to fill from the methodological literature, not from their code. |
| **Governing decision** | **interop** (format) and **adapt** (ideas). No Apache-2.0 file is copied, so no `NOTICE` obligation arises. **If a future ticket copies a file:** the file stays Apache-2.0, the upstream `LICENSE` and any `NOTICE` must be reproduced in our notice, modified files must be marked as modified, and §1.3 applies in full. |
| **Never** | Copying DATS prompt content into our Phase 1/2 prompts. Those are TOMI-LOCKED; the assessment states this and it is the most likely accidental violation because "just an example prompt" looks harmless. |
| **Check exact files before copying** | The licence claim is about `LICENSE` and `backend/pyproject.toml` at `25ac4d211356`. Any copy must re-verify at the *then-current* commit, and must read the header of the specific file — `backend/src/modules/eximport/*` is the only area with a plausible reason to copy from, and it is also the area most likely to carry contributions under a different header. |
| **Maintenance owner** | Tomi Toivio |
| **Register status** | No copy. No obligation outstanding. |

### 2.2 4CAT — Capture and Analysis Toolkit

| Field | Value |
|---|---|
| **Upstream** | https://github.com/digitalmethodsinitiative/4cat |
| **Revision read** | `aef743a56784` (upstream date 2026-12-09), `VERSION` = 1.53, recorded in `docs/INTEGRATION_4CAT_ASSESSMENT.md` |
| **Licence** | **MPL-2.0.** `LICENSE` reads `Copyright (c) 2018-2023, Open Intelligence Lab`. The repository also ships a separate `LICENSE-3PARTY` for bundled components — a copied file from a bundled component would be covered by that file, not by the top-level one. |
| **Attribution / DOI** | Published paper: Peeters, S. & Hagen, S., "The 4CAT Capture and Analysis Toolkit: A Modular Tool for Transparent and Traceable Social Media Research", *Computational Communication Research* 4(2), 2022, pp. 571–589, **https://doi.org/10.5117/CCR2022.2.007.HAGE** (DOI resolved 2026-12-21; publisher's own citation export carries this DOI). Software archive: **https://doi.org/10.5281/zenodo.4742622**, which resolves to the Zenodo record titled "4CAT Capture and Analysis Toolkit" (checked 2026-12-21). |
| **What is reused** | `interop` for the 4CAT dataset export ZIP envelope (`<key>_metadata.json` + result file + `<key>.log` + `export.log`, parent/child dataset relation) and for annotation interchange. `adapt` two methodological rules: **missing-is-not-zero** (`MissingMappedField` versus `null` versus `0`) and traceability-by-construction (one module per source/processor, `key_parent` lineage). `reject` all 120 processors and all 28 datasources as code; `reject` the Flask/Postgres/memcached stack. Current LaclauGPT adapter is row-level only: `import_4cat_record()` / `export_4cat_projection()` in `LaclauGPT-Data-Collection/src/laclaugpt_data_collection/integrations/interoperability.py`. |
| **Governing decision** | **interop** + **adapt**. No MPL file enters the tree, so no file-level copyleft obligation is triggered and this assessment must be repeated if that changes. MPL-2.0 is *file-level* copyleft: if a file is ever copied, **that file stays MPL-2.0** in our tree, keeps its notices, and is marked as modified if we change it. A larger work may be distributed under other terms provided the MPL files stay MPL. |
| **Never** | (a) Vendoring 4CAT "to keep the processor available"; (b) copying an `item_mapping.py` fragment instead of restating the missing/null/zero rule in our own normaliser; (c) treating an imported 4CAT dataset as our own collection — it stays a provenance-tagged projection, never core output. |
| **Check exact files before copying** | The licence statement above is about `LICENSE` at `aef743a56784`. Before any copy: read `LICENSE` **and** `LICENSE-3PARTY` at the then-current commit, then the header of the specific file. The most tempting targets (`common/lib/item_mapping.py`, `processors/conversion/export_datasets.py`) are precisely where per-file headers and bundled third-party code are most likely to differ from the top-level file. |
| **Maintenance owner** | Tomi Toivio |
| **Register status** | No copy. No obligation outstanding. |

### 2.3 Zeeschuimer

| Field | Value |
|---|---|
| **Upstream** | https://github.com/digitalmethodsinitiative/zeeschuimer |
| **Revision read** | `1df252be7296` (upstream date 2026-11-18), `manifest.json` version 1.14.4, recorded in `docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md` |
| **Licence** | **MPL-2.0.** The upstream Zenodo record also declares `mpl-2.0`. |
| **Attribution / DOI** | **https://doi.org/10.5281/zenodo.25072014** — Zenodo record titled "Zeeschuimer", licence `mpl-2.0`, verified through the Zenodo API on 2026-12-21. (Note for anyone who finds the other number: `10.5281/zenodo.4742622` is the **4CAT** software record, not Zeeschuimer — it resolves to a record titled "4CAT Capture and Analysis Toolkit". Do not attach it to this system.) |
| **What is reused** | `adapt` three data-model ideas, independently implemented: **`nav_index` observation ordering** (`session:tab:index`) as the thing that makes "the order in which I saw these" reconstructible; **`overwrite_partial` / supersede semantics** so a partial observation is replaced rather than duplicated; and a **visible upload outbox** (bounded, retryable, researcher-inspectable). `interop` for NDJSON import of Zeeschuimer files (`import_zeeschuimer_record()` in `LaclauGPT-Data-Collection/src/laclaugpt_data_collection/integrations/interoperability.py:227`) and for the 4CAT handoff via the format in `docs/INTEGRATION_4CAT_ASSESSMENT.md`. `reject` per-platform in-extension JS parsers, client-side storage of full item payloads, and the `<all_urls>` permission. |
| **Governing decision** | **adapt** + **interop**. Our extension is `LaclauGPT-Data-Collection/browser/firefox/` (MV2, explicit platform hosts, loopback-only backend). The module *contract* to copy as a design is the four-line module declaration (`MODULE_NAME`, `DOMAIN`, `capture()`, `map_item()`) — a design, not code, and our parsing stays server-side in Python. |
| **Never** | (a) Copying `js/zs-background.js` (≈1400 lines) or a `modules/*.js` platform module into our extension — that would import MPL-2.0 into our add-on and create a second parser to keep in sync; (b) adopting `<all_urls>` or `incognito: not_allowed`-by-accident permission sets; (c) describing our streaming capture as if it shared Zeeschuimer's "never uploads automatically" property. Our extension auto-posts to the researcher's own machine inside a named session, and the difference must be stated wherever the two are compared. |
| **Check exact files before copying** | The claim is about `manifest.json` and `js/`, `modules/` at `1df252be7296`. Both repositories here (4CAT and Zeeschuimer) have the same maintainer and the same licence; the DOI mix-up noted above is the concrete reason to verify the *record*, not the project name, before citing. |
| **Maintenance owner** | Tomi Toivio |
| **Register status** | No copy. No obligation outstanding. |

### 2.4 The legacy TikTok scraper (`LaclauGPT-TikTok-Scraper`)

| Field | Value |
|---|---|
| **Upstream** | https://github.com/TomiToivio/LaclauGPT-TikTok-Scraper (GitHub-marked **archived**; role "Archival" in `docs/REPOSITORY_ROLES.md` §3) |
| **Revision read** | Local clone `main` `356c3b1`. The hub's legacy-harvest record pins a README revision for citation purposes: `43a90a6bd22d6c035088b0fcf2d3c42db2961974` (`docs/LEGACY_HARVEST_382.md`). |
| **Licence** | **CC0-1.0 Universal** — the repository `LICENSE` file is the full CC0 1.0 legal code (a dedication, not a permissive grant with conditions). |
| **Attribution / DOI** | **No `CITATION.cff`, no DOI, no paper.** Attribution is the repository itself, plus the project-level citation in the hub `CITATION.cff`, which cites the framework rather than this tool. The 2024 EP24 collection it served is described in the hub `README.md` and `docs/HISTORY.md`. |
| **What is reused** | `copy`-free in practice, and the reason matters: **this is our own prior work, not third-party work.** The current extension's capture layer states the lineage itself — `browser/firefox/capture.js` header: "Design lineage: the 2024 LaclauGPT-TikTok-Scraper (CC0) introduced response-body interception with the site's own response stream left untouched". So the reuse is *self-reuse across repositories of a single owner's CC0 code*, carried forward into `LaclauGPT-Data-Collection`. `docs/HISTORY.md` records the same lineage. Reuse of the *ideas* (response-body interception, byte-for-byte pass-through) is unrestricted; the licence places no condition on anything. |
| **Governing decision** | **adapt / carry forward**, with two hard limits. (1) The archived repository accepts **no code changes** — "Harvest only missing useful behavior from pinned historical revisions with attribution, license and tests; never write code or schedule maintenance in the archives" (`README.md`; `docs/REPOSITORY_ROLES.md` §3 and §107). (2) Its Node.js REST backend is not a component we run: Data Collection owns acquisition now, and the hub README says so explicitly. |
| **Never** | (a) Describing this CC0 dedication as if it licensed *TikTok's* data or API — it licenses only the code the copyright holder wrote; reusing it creates no right to collect anything; (b) reopening the archive for maintenance, or making a branch-based dependency on it; (c) assuming its 2024 behaviour still describes TikTok today — the repository's own status note says platform behaviour may have changed and it is documentation, not a maintained scraper. |
| **Check exact files before copying** | Even self-reuse deserves the same check: the archive contains a `Firefox/` extension and a `Node/` backend that were written for a different platform contract. Before porting anything, diff against the current `browser/firefox/` implementation and prefer the current one; the archive is the *record of how the earlier results were produced*, not a source of fixes. |
| **Maintenance owner** | Tomi Toivio (archive: read-only, no maintenance) |
| **Register status** | Self-reuse of CC0 code; no third-party obligation; archive stays read-only. |

---

## 3. Licence matrix for this project

| Upstream licence | May a file enter our tree? | What happens to the file | What must accompany it |
|---|---|---|---|
| Apache-2.0 (DATS) | Only with owner approval and §1.3 completed | The file **stays Apache-2.0**; it is not relicensed CC0 | Upstream `LICENSE`, any `NOTICE`, attribution, a marker that the file was modified |
| MPL-2.0 (4CAT, Zeeschuimer) | Only with owner approval and §1.3 completed | The file **stays MPL-2.0** (file-level copyleft) | The MPL notice for that file; source of that file available under MPL; modified-file marker |
| CC0-1.0 (the legacy TikTok scraper; our own repositories) | Yes | No condition; it is a dedication | Nothing legally required; provenance is recorded anyway, because research software that cannot say where its code came from is not reproducible |
| Undocumented or unclear | **No** | — | Re-decide as `interop` or independent implementation |

The last row is the one that matters operationally. "Unclear" is not a licence to copy; it is a signal to
change the plan.

## 4. Where the same diligence is already recorded elsewhere

This register does not replace the module-level audits, and does not duplicate them:

| Record | Covers |
|---|---|
| `docs/INTEGRATION_DATS_ASSESSMENT.md` | DATS feature-to-code matrix, decisions in value order, synthetic test plan |
| `docs/INTEGRATION_4CAT_ASSESSMENT.md` | 4CAT datasource/processor inventory, the export envelope, missing-vs-null rule |
| `docs/INTEGRATION_ZEESCHUIMER_ASSESSMENT.md` | Zeeschuimer file map, data-model difference, proposed ingestion contract, threat model |
| `docs/architecture/THIN_SLICE_DESIGNS.md` | Design B builds directly on the Zeeschuimer assessment; the register above is its licence boundary |
| `docs/CROSS_TOOL_COMPATIBILITY_CONTRACT.md` §8 | Per-method mapping for external tools, including the rows that are *references, not ontologies* (Discourse Graphs Apache-2.0; eRST) |
| `LaclauGPT-Data-Collection/docs/VASAMA_REUSE_AUDIT.md` (module repository) | Module-level reuse audit of the same kind |

## 5. What this document does not claim

- It does not claim any of these systems was installed, executed or tested. No DATS, 4CAT or Zeeschuimer
  instance was run for this register; no live capture was performed. Statements about their source are
  about the pinned commits named in each row.
- It does not claim the licence findings are current. They are dated: Apache-2.0 and MPL-2.0 statements
  come from the assessments' own double-checks at their pinned commits, and every DOI above was checked
  on 2026-12-21. A stale record is not a licence — see the re-assessment triggers in §1.4.
- It does not decide a `copy`. No copy is approved by this document, and none exists for these four
  systems today.

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.

**Plan only.** This register records diligence and decisions; it authorises no implementation and grants
no licence.

AI (愛) - Don't Collapse The Wave Function!
