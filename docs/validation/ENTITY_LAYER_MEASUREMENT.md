# Entity layer measurement: the checklist a paper reports

> Companion to [`ENTITY_LAYER.md`](ENTITY_LAYER.md), which specifies the decision rules and synthetic acceptance
> cases. This document is the *reporting* side: what a paper must state, with denominators.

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

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.
