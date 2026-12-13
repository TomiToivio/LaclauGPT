# Field-mapping verification — ontology registry vs implemented Analysis record

Date: 2026-12-12 · Issues: LaclauGPT#293 (cross-repo synthesis), feeds #342/#270 field alignment

**Scope.** Read-only cross-repository check of the ontology registry's `field:` strings (`docs/ontology/terms.yaml`)
against the actual Analysis record implementation and prompt files. Inventories real prompts/schemas/mappings
across the public repos, as #293 asks. **No code, schema, or prompt change**; December core freeze (#149) respected.

**Method.** `grep` over the public checkouts at their working-tree HEADs this run:
LaclauGPT `46c6637` (branch `docs/321-ngo-parliamentary-layers`; `origin/main` `7fec1e6`),
Data-Analysis `52b7f73`, Data-Visualization `0c0134e`
(Data-Collection HEAD not readable from the `/home/tomi/work` checkout this run — recorded, not retried).

## Verified mapping table

| Registry term | registry `field:` value | implemented Analysis field | Evidence (Data-Analysis @ 52b7f73) | Verdict |
|---|---|---|---|---|
| `lg.nodal_point` | `role_candidate=nodal` | `analysis.nodal_points` (list of DiscourseObject) | `canonical.py:271` `nodal_points: list[DiscourseObject]`; `knowledge_graph.py:229` `"nodal-point": record.analysis.nodal_points`; `evidence_gate.py` `CODED_OBJECT_FIELDS` includes `nodal_points` | **DRIFT** — no `role_candidate` key exists anywhere in the Analysis module; the implemented name is the plural list field |
| `lg.floating_signifier` | `role_candidate=floating` | `analysis.floating_signifiers` (list) | `knowledge_graph.py:230` `"floating-signifier": record.analysis.floating_signifiers`; `evidence_gate.py` `CODED_OBJECT_FIELDS` includes `floating_signifiers` | **DRIFT** — same as above |
| `lg.empty_signifier` | `empty_signifier_candidate` (singular) | `analysis.empty_signifier_candidates` (plural list) | `canonical.py:273` `empty_signifier_candidates: list[DiscourseObject]`; `knowledge_graph.py:231`; `evidence_gate.py` `CODED_OBJECT_FIELDS` includes `empty_signifier_candidates` (line 39) | **DRIFT** — singular registry string vs plural implemented field |
| `lg.antagonism` | (empty) | `analysis.antagonisms` (list of relations) | `evidence_gate.py:44` `CODED_RELATION_FIELDS = ("antagonisms", "equivalence_chains", "difference_chains")` | **OPPORTUNITY** — implemented relation field exists; registry says `none` |
| `lg.demand` | (empty) | none structured | `canonical.py` has no `demands` field (grep: no match); prompt `prompts/laclau/discourse_analysis_v3.md:1` instructs "evidence-supported demands" only in natural language | **GAP CONFIRMED** — demand remains the largest gap; free-text instruction only |

## Prompt-side finding

None of the Analysis prompt files (`src/laclaugpt_data_analysis/prompts/**`) emit the registry keys
`role_candidate`/`empty_signifier_candidate` or the record field names literally.
`prompts/laclau/discourse_analysis_v3.md` (lines 1–3) asks for "evidence-supported demands, articulations,
equivalence/difference relations, collective subjects, constitutive antagonistic frontiers, affective
investments, and provisional nodal, floating/empty-signifier and formation candidates" in natural language;
the structured outputs land in the Analysis canonical record's `analysis.*` list fields listed above.

## Recommendations (review items only — nothing changed)

1. In a future approved docs pass, align the `terms.yaml` `field:` strings to the implemented field names
   (`nodal_points`, `floating_signifiers`, `empty_signifier_candidates`) or switch the registry convention to
   object-role values. As committed, registry and record disagree.
2. If `role_candidate` semantics are wanted (a role annotation **on** a DiscourseObject), that is a new
   object-level field requiring its own proposal and approval — it is not implemented today.
3. `lg.antagonism` can gain a registry `field:` value (`antagonisms`) with no schema change once the term is
   approved.
4. `lg.demand` is the smallest profitable mapping proposal (demanded text span, addressee, state request/claim,
   satisfaction, articulation links) — keep as a proposal until the term is approved; see also #293's
   one-term-at-a-time rule.

## Constraints

Read-only; no schema/prompt/code change; no new mandatory pipeline stage; no EP24 data;
no deployment.