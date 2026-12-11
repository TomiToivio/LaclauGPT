# Entity layer validation: the checklist a paper reports

Four quantities, each with a denominator stated before the held-out sample is touched. Per method, not pooled: a
single precision number for "the entity layer" hides exactly the differences a reader needs (comment A4).

## 1. False merges per method

Two mentions that the resolver combined but that refer to different actors.

| field | value |
|---|---|
| method | `identifier` / `reviewed_alias` / `public_fact` / `candidate_review` |
| denominator | reviewed merge decisions produced by that method on the held-out sample |
| numerator | merges adjudicated as incorrect |
| report as | false-merge rate with a confidence interval, or a count with the denominator, never a bare percentage |

## 2. False splits per method

One actor the resolver kept separate: a label that should have resolved to an existing entry and did not.

| field | value |
|---|---|
| denominator | reviewed distinct-actor decisions on the held-out sample |
| numerator | splits adjudicated as incorrect |
| note | a split caused by an *abstention* is reported under §3, not here — the layers must not be double-counted |

## 3. Unresolved coverage

The share of label occurrences that received no identity, and how error rates vary with that share.

| field | value |
|---|---|
| denominator | all label occurrences in the evaluation sample |
| numerator | occurrences with `status != resolved` |
| breakdown | by refusal reason (`scope_mismatch`, `outside_validity_window`, `qualifier_only`, `transliteration`, `no_candidate`, …) |
| pairing | false-merge and false-split rates **within each coverage band**, because a resolver that abstains on the hard cases scores well on the easy ones |

Coverage without an error rate is a volume metric; an error rate without coverage is a claim about a different sample.
Report both, together.

## 4. Reviewer disagreement

Disagreement on merge decisions is measured **separately** from disagreement on theoretical coding. Conflating them
makes a hard entity problem look like a coding-quality problem.

| field | value |
|---|---|
| denominators | double-coded merge decisions; double-coded coding decisions (reported separately) |
| statistic | agreement with its interval, per method where cells allow |
| sparse cells | pooled only with a stated theoretical justification; otherwise exploratory, labelled as such |

## Pre-registration requirements

Before the held-out sample is opened:

1. freeze the rule set (veto classes) and the registry revision;
2. record both revisions in the evaluation manifest;
3. state that the held-out sample was **not** used to tune either;
4. if development and evaluation corpora differ in domain, language or arena, declare a **transfer** claim and report
   it as one — a transfer result is not an accuracy figure for the development domain.

## Reporting template

```
Entity layer, registry <rev>, rules <rev>, held-out <n> decisions.
  identifier        merges <k>/<n> incorrect (<rate>, CI …)
  reviewed_alias    merges <k>/<n> incorrect
  public_fact       merges <k>/<n> incorrect
  candidate_review  merges <k>/<n> incorrect
  splits            <k>/<n> incorrect
  unresolved        <k>/<n> (<share>), by reason: …
  within coverage bands: false merges …, false splits …
  reviewer agreement on merges <stat> (CI …), on coding <stat> (CI …), reported separately
  ruled out: held-out data used to tune rules or registry; pooled aggregate precision
```

## What this cannot be measured on

Synthetic fixtures prove the mechanism and nothing else. An evaluation of political identity resolution requires
appropriately governed, naturally occurring material, held under the data-steward protocol
(`docs/DATA_STEWARD_PROTOCOL.md`). A public repository may ship this checklist; it may not ship the sample.
# Entity-layer acceptance specification (proposal, #313)

Status: proposed, not a runtime contract change. Applies to AI26 and future authorized studies. Existing canonical record and codebook v1 remain authoritative.

## Architecture and decision rules

1. Preserve mention ID, literal form, source_url, source unit, language, attribution and time. Never replace source wording. Distinguish source, mention, actor identity, role, lexical signifier and situated articulation.
2. Maintain a separate versioned actor registry, not a replacement for the existing bilingual conceptual codebook. Registry IDs are immutable and independent of normalized labels. Authority IDs are namespace-qualified and type checked. A role is a time-bound relation, not an alias by default.
3. Candidate lookup may use Unicode normalization, morphology, transliteration, diacritic folding and fuzzy/semantic similarity. Lossy keys are candidate-only; never mint IDs from them. Preserve original script.
4. Automatic resolution requires either a verified authority ID tied to this mention or a reviewed alias uniquely applicable to its kind, scope, language and time, with no contradictory evidence. Public fact lookup supplies candidate evidence; unsupported model assertions never resolve identity. Unknown scope/time blocks an alias where that dimension is required. Conflicting evidence blocks all lower tiers. Review decisions supersede prior decisions with history, not destructive rewriting.
5. Result states: resolved, review_required, unresolved, privacy_restricted. Record reason, method, registry/rule version, evidence references, candidate IDs (restricted if necessary), and review reference. Only resolved has a chosen entity ID. Distinguish candidate score from probability of correctness and from theoretical confidence.
6. Source identity remains source_url. Identity links use canonical evidence/provenance and object-level review semantics; similarity is not same_as. A resolved actor does not confer an ideology, arena, affect or discursive role. Unknown public role fails closed for disclosure.
7. For signifiers, keep lexical grouping and translation links distinct from reference identity and from interpretive equivalence/difference. A signifier can perform multiple context-dependent functions. No normalization rule establishes floating/empty/nodal status, antagonism or hegemony.

## Synthetic acceptance cases

All names below are invented; examples are not findings.

| Case | Expected |
| --- | --- |
| Two organizations share acronym ZYX, country unknown | review_required; no chosen ID |
| ZYX with a verified scoped alias and correct country/date | resolved, if unique and no conflict |
| Verified authority ID conflicts with reviewed alias | review_required; no fallback |
| Alias valid until 2024, mention in 2026 | no automatic link via that alias |
| Alias needs date, mention date missing | no automatic link |
| Fictional surname Neral belongs to two people | review_required |
| Néral / Neral, accent-fold collision | candidate only |
| Transliteration with reviewed cross-script alias | resolved if scope and identity evidence sufficient |
| Fictional person Varo and Varo Institute | separate identity kinds |
| “the minister” without context | unresolved or review_required, never guessed |
| “AI protects jobs” vs “AI destroys jobs” | same lexical cue possible; retain different propositions |
| Private participant with exact match | privacy restriction enforced for disclosure; no public identifying output |
| Registry label renamed | same stable ID; old forms versioned |
| Human rejects a prior link | preserve old decision and supersession; reconstruct graph |
| Legacy alias string without scope/review | provisional candidate; never promote on migration |

## Evaluation

Define the unit as one annotated mention in a frozen evaluation set. Record total gold mentions, detected mentions, candidate lists, accepted links, gold links and adjudicated NIL. Report:
- mention detection precision/recall/F1 with span policy;
- candidate recall@k among detected linkable mentions; also end-to-end recall with missed mentions counted;
- link precision = correct accepted links / all accepted links (including incorrect links on NIL); coverage = accepted links / all evaluated detected mentions; end-to-end link recall = correct links / all gold linkable mentions;
- NIL precision/recall and unresolved reason counts; undefined ratios are NA, not zero;
- pairwise clustering precision and recall on a declared set of gold mention pairs; false merge = predicted same but gold distinct, false split = predicted distinct but gold same. Report treatment of abstentions explicitly, with a resolved-only and end-to-end view where meaningful.
- report automatic and reviewed outputs separately, plus stratification by language, arena, kind, and method when disclosure-safe. Report uncertainty intervals with source/actor clustering if appropriate. Record disagreement before adjudication, including NIL and ambiguity; never silently drop difficult cases.

Freeze registry, rules, normalization, model/prompt versions and evaluation protocol before held-out evaluation. Avoid duplicate or near-duplicate leakage; distinguish known-actor resolution from unseen-actor generalization and cross-study transfer. Use independent annotations and adjudication. Synthetic acceptance cases test invariants, not empirical accuracy.

## Codebook quality and implementation routing

Existing codebook v1 and scripts/verify_codebooks.py remain in force. Do not mix actor entries with concept/sign/formation/topic/actor_role entries or force authority IDs/validity windows onto abstract concepts. A separate registry schema proposal should define stable ID, kind, multilingual labels, scoped aliases, validity bounds, authority references, evidence and review events. Legacy conversion must be lossless, idempotent and conservative; retain unknowns and provisional state. Audit absolute counts and eligible denominators by kind, missingness and changed entries; do not use a single signed-entry percentage as a release gate. Fail on schema violations, conflicting canonical IDs, unauthorized promotion, lost provenance or unreviewed regressions; legitimate additions may lower the reviewed share.

Umbrella owns proposed semantics and public synthetic examples. Analysis owns resolver implementation and tests; Collection owns source provenance; Visualization owns review and disclosure behavior. No core prompt, stage, persisted contract or live deployment changes are authorized by this proposal. Extend existing AC/DT stewardship rather than creating a competing protocol. Preserve separate preservation, secondary-use and release decisions privately.

Before implementation approval: inspect exact private implementation revision and tests in authorized environment; perform publication review; verify module compatibility; run synthetic acceptance and cross-module fixture/adapter tests. No claim that these tests ran here.

## Second-pass review: operational acceptance gates

- Separate referential decisions from disclosure permission. A restricted internal link may be correct yet not releasable; public output must suppress identifiers, candidates and evidence enabling reidentification. Privacy suppression is not gold NIL.
- Distinguish out-of-registry referents (NIL), ambiguous gold annotations, missing context and resolver abstention. Never score all unresolved outputs as correct NIL predictions.
- Record literal alias matches separately from lossy lookup keys. Only reviewed literal aliases or independently verified mention-level evidence can authorize automatic linking. Registry uniqueness alone is insufficient.
- Referent jurisdiction is not necessarily source country or language. Distinguish publication time from the referenced event time.
- Record authority namespace, retrieval date/version, referent type and verification status. Never equate an account with its operator without evidence.
- Keep registry snapshots and decision history immutable; corrections invalidate dependent materializations rather than silently changing historical graphs.
- Count accepted links on spurious detections as false positives; align predicted and gold spans one-to-one. Report detection-conditional and end-to-end coverage/recall. Report NIL on adjudicated cases, with ambiguous and restricted cases separately enumerated. For clustering, report pair counts and abstentions without inventing singleton clusters.
- Sample random accepted links, rejected candidates and unresolved cases, not only low-score cases. Freeze sampling rules and report sample sizes.

Additional invented acceptance cases:

| Case | Expected |
| --- | --- |
| Unique folded key but no reviewed literal alias | candidate only |
| Article refers to same-named institution abroad | source country alone cannot resolve |
| Present-day article describes historical office holder | use referenced event time if evidenced |
| Account name resembles a named person | no operator identity without verification |
| Correct internal link to restricted participant | no identifying public output; not NIL |
| Gold NIL versus ambiguous gold mention | separate evaluation categories |
| Spurious detected mention receives accepted link | end-to-end false positive |
| A-B and B-C candidate similarities but contradictory A-C evidence | no transitive automatic cluster merge |

Implementation evidence gate: require exact revision, changed paths, reproducible test command, test output, fixture provenance and reviewer decision. A prose table is not an executable test suite. Do not copy private codebooks or derive public examples from restricted records. Empirical acceptance thresholds remain provisional until the researcher defines error costs and evaluation design.

Collaboratively edited by the collective-intelligence assemblage Tomi Toivio + LaclauGPT + Language + Internet. Human researchers retain editorial authority.

LaclauGPT
