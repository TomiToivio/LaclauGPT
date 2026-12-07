# Multi-project research architecture (issue #140)

Status: approved architectural direction; incremental implementation, no live cutover or FI27 activation. AI26 is active. FI27 is planned; EP24 is historical. The paper remains Tomi-owned.

## Read-only audit (2026-12-01)

- Meta canonical contract anchors identity on source_url, not a dataset key; reuse that contract, not a parallel record format.
- Collection README describes project-scoped <project>__records and a bounded AI26 RSS worker; do not rename that namespace or change the cron wrapper. Collection AGENTS currently says AI26-only and text-first.
- Analysis README and stages/registry.json show actual ordering: handoff, preprocess, frame, optional video, summary, laclau, postprocess, evidence, graph; DNA/SNA optional. The optional relevance gate is currently AI-specific and off by default. The conceptual 0–9 map is not executable ordering. Preserve existing stage identifiers, locked human-owned scaffold and optionality.
- Visualization README/AGENTS currently say AI26-only; existing canonical views and public demo access must not broaden automatically.
- LaclauGPT_Ideological_Contestation_Over_AI.md is read-only and makes AI the empirical research object, with Laclau/Mouffe primary and evidence plus human review essential. AI-specific research questions are not generic pipeline requirements.
- All three module policies need to distinguish current active study from supported architecture. No legacy project-specific software fork is needed. Historical identifiers and restricted data boundaries remain unchanged.

## Logical model (additive proposed extension)
One pipeline, multiple versioned research views. No new storage backend or repository required. Lower-case stable study IDs; preserve ai26 and ep24; fi27 initially disabled. AI longitudinal family can expose yearly cohorts (not rename ai26); researcher decides later naming.

Namespaced study definition: study_id, version, status (active/planned/historical), family_id, scope, relevance_policy_version, question_set_version, codebook_version, context_policy_version. Runtime location/profile is separate. Unknown IDs fail validation; planned projects cannot be scheduled. A core analysis can exist without any study membership.

Membership: (source_url, study_id, policy_version, source_revision) -> verdict (yes/no/uncertain/not_yet_assessed), provisional/final, source evidence IDs, rationale, classifier/model/prompt provenance, context snapshot ID, review events. Missing legacy verdict is not negative. Multiple memberships are allowed; membership is not ideology or authorization. Review supersedes a verdict non-destructively. Provisional media-only records defer final verdict until evidence is available.

Question definition: (study_id, question_id, question_version), wording, stage ID from actual registry, applicability, answer schema, evidence requirement, dependencies and allowed abstention. Question result: (source_url, source_revision, study_id, question_id, question_version, core_run_id, context_snapshot_id) -> typed answer, evidence IDs, uncertainty, status, model/prompt provenance and review events. Results are immutable per run; targeted reruns create new versioned results. Core runs are reusable only when source revision, core schema, codebook, prompt, context and model match; do not assume historical outputs are compatible without mapping.

Source context: bounded entries with stable subject ID, role, source locator, observed_at/as_of, valid_from/to if known, provenance, verification status, text and optional contradiction references. Source evidence and context citations are separate. No inferred private political beliefs, no label propagation, no future information leakage. Retrieved content is untrusted data. Context snapshots and core/extension rendered-prompt hashes are independently recorded.

Prompt composition: trusted core instructions -> stage task and fixed core schema -> source evidence and bounded context (delimited as data). Project questions run as a separate optional extension after the relevant core stage, using the same evidence; never alter core prompt/output by default. This is stronger isolation than appending questions directly to the core prompt. Only compare core runs with matching fingerprints. Keep prompts and models already deployed unchanged until a shadow evaluation succeeds.

## Study scope decisions (proposed, not activation)
- AI26: existing operational scope; substantive AI discourse, not keyword-only. Preserve six sensitising formation labels; no automatic mapping. Broad optional grouping: accelerationist may include accelerationism and left-wing accelerationism; doomer may include doomerism; critical may include ai critical and anti-ai but retain the distinction. AI safety remains separately interpretable, not automatically doomer. Evidence and abstention required.
- FI27: planned Finnish parliamentary election discourse including campaigns, substantive party/candidate policy debates and mobilization; Finnish and Swedish plus relevant other languages. Exact start/end, sampling and retention pending Tomi. General Green Left/Centre Right/Far Right codebook definitions must be verified against publication-safe EP24 sources before use. Do not infer labels from party or membership.
- EP24: historical restricted methodological case; reuse via versioned adapters, no merging restricted storage or public exposure. No retroactive fabricated answers.
- Source discovery may overlap; provenance is distinct from membership. Arena is a descriptive facet not a pipeline or quota. Keep source-native identity, don't count translations or multiple discovery events twice.

## Delivery sequence and guardrails
1. Establish this design and reconcile outdated AI26-only documentation. No runtime change.
2. Collection: additive discovery provenance and disabled study config; keep existing physical namespace and sink; synthetic cross-study dedup tests.
3. Analysis: implement validated registry, context and answer contracts as opt-in pure logic; shadow evaluation with synthetic examples; existing live configs and locked elements unchanged.
4. Visualization: consume optional membership and answer records; absent membership remains unknown; study/intersection/union views use distinct source_url, scoped statements and documented denominators. Public AI26 demo remains AI26-only, authorization applies before filtering, never expose EP24/FI27 by inference.
5. Researcher reviews FI27 scope/codebooks, privacy, source access/retention, migration budget and validation. Only then activate FI27 or change live Laskin.

## Acceptance and validation
Synthetic fixtures: AI-only international regulation; FI-only housing debate; Finnish candidate AI employment debate (both); unrelated (neither); sparse caption (deferred); quoted speaker; changed affiliation; bilingual Finnish/English and Swedish; repeated discoveries; question version changes; context injection; missing legacy metadata; unauthorized project view. Check independent screening accuracy, reviewer agreement, evidence/attribution, dedup and per-language errors; compare core fingerprints and outputs with extensions on/off; report actual token/time/compute measurements in shadow, not estimates disguised as results. Require no changes in active AI26 settings, historical results or access scopes. Rollback: disable new extensions/views, leave legacy readers and data untouched; no destructive migration. Any actual schema migration needs explicit versioned adapter and rollback tests.

Open decisions: FI27 dates/scope, verified orientation codebook, source/retention approval, context budget, longitudinal naming, physical shared namespace and migration budget. No production activation is implied by architectural approval.
