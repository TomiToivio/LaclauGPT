# R4 — research design note: case, periodisation, measurement, falsifiability

**Status:** proposed, 2026-12-08; agent proposal for Tomi. Deliverable for phase **R4** of
[#224](https://github.com/TomiToivio/LaclauGPT/issues/224).

**No implementation.** No collection scope, codebook, dataset or manuscript changes here.

**Companion documents:** R1 — six source notes, `LaclauGPT-Private` #188. R2 — `THEORY.md`
revision proposal. R3 — codebook revision proposal. This note is the design layer that sits above
all three and that the four manuscripts must be able to cite.

---

## 1. The design in one page

**Object.** Far-right populism inside technofeudal cybercapitalism, observed through AI as its most
visible current theme.

**Case.** Finland as the observing system, with the global field as what is observed. Not a
comparison of countries in December: a *single-country second-order study with a global first-order
context*. Finland is chosen for three defensible reasons: it is a small state highly exposed to
infrastructure decisions it does not control; its parliamentary record is public and machine-
readable; and its party system contains a governing far-right party, which makes the articulation of
anti-elite grievance with government responsibility observable in the same corpus.

**Unit of analysis.** Two units, deliberately different:

1. **The communication** (document or passage) — coded for articulation, frontier, political-
   economic claim, and (institutional text only) system code and distinction.
2. **The event** (dated, in a separate register) — export controls, model releases, EU AI Act
   implementation, national sandboxes, data-centre decisions. Events carry no discourse coding; they
   date the context against which observations are read.

**Why not one unit.** A corpus-only design cannot distinguish "the discourse changed" from "the
world changed". The event register is the minimal device that keeps that distinction visible.

## 2. Periodisation (proposal)

| Period | Boundary | What is expected to change |
|---|---|---|
| P0 pre-ChatGPT | to Nov 2022 | AI as sectoral/industrial theme; absence of a mass political frontier |
| P1 acceleration | Nov 2022 – 2024 | AI enters general politics; safety vs acceleration as the dominant axis; imaginaries of national opportunity |
| P2 realignment and consolidation | 2025 – 2026 | far-right parties in government; AI absorbed into anti-elite and sovereignty frontiers; data-centre, energy and compute conflicts become local political objects |

Rules: boundaries are **analytical, not discovered**; every period claim names the corpus window it
rests on; a boundary that the corpus does not support is reported as unsupported rather than moved.
The corpus's own coverage (AI26 from 2026, FI27 legacy earlier) must be stated wherever a period
claim is made — a period before the corpus begins can only be discussed from secondary sources.

## 3. Measurement

Four measures, each with a denominator, and none of them an ideology score:

1. **Formation prevalence** — share of documents carrying a formation claim, with the denominator
   (documents in the same arena × period × language) printed alongside.
2. **Articulation pattern** — which signifiers co-occur with which frontiers, reported as counts of
   coded documents, never as similarity scores presented as meaning.
3. **Frontier markers** — the distribution of `antagonist` values per arena and period.
4. **Source concentration** — how much of the corpus comes from how few accounts/feeds; a
   concentration measure is a validity check on every other measure, because a corpus dominated by
   a handful of accounts cannot support arena-level claims.

**Standing rule:** engagement metrics measure platform activity, not public opinion; frequency is
not salience; absence of a signifier in an under-collected arena is not absence in the world.

## 4. Falsifiability

Each headline claim must come with its refuting condition. Three examples, written as they would
appear in a methods appendix:

| Claim | It would be contradicted if |
|---|---|
| Far-right actors articulate AI primarily as anti-elite grievance | their AI passages are dominated by industrial-opportunity or security framing, with anti-elite signifiers absent across the period |
| The parliamentary arena observes AI through the code of power/legality rather than security | committee and plenary texts consistently frame AI as a threat to be securitised, with legality secondary |
| Data-colonial articulations are absent from Finnish parliamentary discourse | a bounded pilot finds them at a rate comparable to elite/global material |
| Vocabulary moves from elite to parliamentary arenas | no temporal sequence, attribution or institutional uptake can be found; only lexical overlap |

The fourth is the one to watch: lexical overlap is exactly what §4.1 of the manuscript warns
against, and the design must be able to *fail* that test.

## 5. What the study will be able to say, and what not

**Able to say:** how Finnish political actors observe a global reordering; which distinctions and
codes they use; how AI's political economy is articulated into populist chains; where the corpus is
thin and why.

**Not able to say:** whether the Finnish public believes any of it; whether a given articulation
caused a policy; whether the economy has become technofeudal; anything about populations whose
discourse was not collected.

## 6. Risks to the design, ranked

1. **Arena imbalance.** #681 measured parliamentary volume at 66 % of daily records while
   `eduskunta.fi` contributed *no* records at all — party accounts were standing in for parliament.
   Any parliament-level claim needs that fixed first, and the fix is collection, not framing.
2. **Periodisation without corpus.** P0 rests on secondary sources only.
3. **Two units, one paper.** The event register can quietly become a second study; it must stay a
   dated context table.
4. **Formation proliferation.** Adding three formations to six doubles the coding surface (R3 §3).
5. **Deadline.** 31 December applies to the project plan only; the design note can be dated later
   than the plan, but the plan must not promise what the design has not decided.

## 7. What this does not establish

- It does not validate the period boundaries — that requires the corpus, and specifically a fix to
  the parliamentary collection gap.
- It does not decide the comparison question (#224 §9.4): Finland-only is assumed here; adding
  Estonia, Sweden or Hungary is a separate design with its own data cost.
- It does not measure anything; every number in the eventual paper still has to be produced by the
  pipeline and reported with its denominator.
