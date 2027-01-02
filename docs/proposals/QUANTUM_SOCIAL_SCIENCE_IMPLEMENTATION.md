# Quantum Social Science / Speculative Realism — Implementation Plan (theory and method)

**Status:** proposed implementation plan, 0.1.0; 2026-12-10; agent proposal for Tomi. Issue [#284
(owner research agenda, section A.3)](https://github.com/TomiToivio/LaclauGPT/issues/284);
companion to [`NEURO_SYMBOLIC_CYBERNETIC_QUANTUM.md`](NEURO_SYMBOLIC_CYBERNETIC_QUANTUM.md)
(scope proposals, merged) and
[`../../research/drafts/2026-12-10-speculative-realism-quantum-social-science-proposal.md`](../../research/drafts/2026-12-10-speculative-realism-quantum-social-science-proposal.md)
(strategy reading, merged). **Nothing here is approved, implemented or required.** No core prompt,
schema, codebook, routing or deployment changes follow from this document. Each element needs its own
scoped issue and an owner decision before code exists.

**What this plan is.** The agenda A.3 strategy has its theory register and its scope proposals; this
document is the *implementation* plan — the order of work, the contracts, the tests and the failure
criteria — split into a theory track and a method track, exactly as #284 §C demands ("Each proposed
strategy: research question, theory/source register, operationalisation, competing hypotheses,
input/output contract, reproducible baseline, failure criteria, limitations, cost and privacy
review").

---

## 0. Two sentences that govern the whole shelf

The public bibliography already records the two sentences that must accompany any citation from this
shelf (`sources/BIBLIOGRAPHY.md` §6f): **quantum-like models earn their place only by out-predicting
a classical baseline on the same data**, and **a metaphysical thesis (the project's Ψ) is never
supported by citing a modelling toolkit**. Every task below inherits these two sentences.

---

## Part I — Theory track

### T1. Theory register (completed, to be maintained)

The register is in `sources/BIBLIOGRAPHY.md` §6f plus §1. Source → role mapping for the plan:

| Source | Role in the strategy |
|---|---|
| Wendt, A. (2015). *Quantum Mind and Social Science*. CUP. DOI 10.1017/cbo9781316005163 | **The research proposal** the agenda names first; register 3 (actuality) advocate, read as a proposal not a result |
| Khrennikov, A. (2023). *Open Quantum Systems…*. Springer. DOI 10.1007/978-3-031-29024-4 | **Formal register 2 methodology**; quantum-like ≠ quantum-physical; social laser; Part V boundaries |
| Haven, E., & Khrennikov, A. (eds.) (2017). *Palgrave Handbook of Quantum Models in Social Science*. Palgrave. DOI 10.1057/978-1-137-49276-0 | **Where methods of QSS live**: interference, order effects, mental instruments, Hilbert-space choice |
| Bagarello, F. (2019). *Quantum Concepts in the Social, Ecological and Biological Sciences*. CUP. DOI 10.1017/9781108684781 | **Dynamics end**: Hamiltonian models of alliance/coalition change (ch. 3), network reconfiguration |
| Wojciechowski, B. (2024). *Quantum Probability Theory, Psychology and Law*. Routledge. DOI 10.4324/9781003402480 | **Applied showcase**: measurement-constructs-the-state in legal decision making |
| Atmanspacher, H., & Rickles, D. (2022). *Dual-Aspect Monism and the Deep Structure of Meaning*. Routledge. | **Ψ theory frame**: dual-aspect monism, the metaphysical register the owner may hold |
| Murphy, M. (2021). *Quantum Social Theory for Critical IR*. Palgrave. ISBN 978-3-030-60110-2 | **The three-register taxonomy** (analogy / formal / actuality) the proposal borrows |
| Pylkkänen, P. (2007). *Mind, Matter and the Implicate Order*. Springer. DOI 10.1007/978-3-540-48058-7 | **Finnish mind/matter tradition** (Bohmian), named in A.3 and B.7 |
| Žižek, S. (2025). *Quantum History*. Bloomsbury. (§1) | **The Hegelian counterposition**, held as comparison not conflation |

Reading notes are private (`LaclauGPT-Private/literature/`, rows 36, 102–105). The register is
metadata only in the public repo.

### T2. What the theory may and may not claim (the boundary)

Adopt, verbatim, Murphy's three registers through the merged proposal:

1. **Analogy** — belongs to the article (floating/empty-signifier resonance, "quasi-colors").
2. **Formal probability model** — testable, therefore interesting, therefore a candidate method.
3. **Actuality** — the metaphysical thesis (Ψ) the owner may hold privately; never *demonstrated* by
   discourse analysis, never asserted in a paper as if it were.

**Theory deliverable of this track:** one section in the article (or a working note that feeds it)
that states the three registers, cites the shelf, and confines register 3 to the framing. The
manuscript is **not** to be edited by an agent; this is a proposal of what the human-authored section
should contain.

### T3. Competing hypotheses (to be written into any experiment issue)

The formal register becomes falsifiable only against a classical baseline. The three candidate
hypotheses, from the merged proposal:

- **H-order**: same document, different preceding context in the prompt → different signifier
  label, with a measurable interference signature. Classical baseline: order-insensitive model.
- **H-contextuality**: signifier co-occurrence joint distributions are non-factorisable beyond what
  a classical model reproduces. Classical baseline: factorised/graphical model.
- **H-coherence**: amplification dynamics (echo chamber as coherence) differ from network-exposure
  explanations. Classical baseline: network-exposure model.

Each experiment must pre-register its comparison model, its metric, and what counts as "outperformed".

---

## Part II — Method track

### M0. Package contract (reuse, do not reimplement)

A QSS Stage 3 strategy, when it is authorised, is an `analytical_strategies/<name>/` package in
`LaclauGPT-Data-Analysis` following `analytical_strategies/controversy_mapping/` and
`assemblage_theory/` as templates:

- `README.md` (with the enforced sections), `settings.example.json` (**`enabled: false`**),
  `codebook.json`, one entry point extending `StrategyOutput` (evidence + limitations), optional
  `postprocess`.
- Evidence is mechanical: every quotation must be a verbatim span of the named section of that
  record; paraphrase or cross-record quotation is rejected and stored as a failed row.
- Deterministic numbers go in `postprocess`; never accept a model-supplied count.
- Storage: `<project>__strategy_results` in Mongo (unique `(project_id, strategy,
  idempotency_key)`), SQLite for the local profile with identical semantics; `restore` re-inserts by
  key and never overwrites.
- Runs without `project_id` are refused. EP24 stays restricted; synthetic/public fixtures first.

### M1. Phase order (nothing runs before its predecessor is green)

1. **M1-a — theory note** (T2/T3 above): one working document, reviewed, then *stop*. This is the
   only step that produces prose, and it must land before any code so the experiment is framed by
   the boundary, not written around it.
2. **M1-b — synthetic canary** (cheapest, no model): a synthetic corpus where order/context effects
   are planted by construction; a script that measures whether a naive (classical) pipeline detects
   them. Proves the measurement exists; no LLM needed. Deliverable: a reproducible Jupyter/script +
   baseline numbers.
3. **M1-c — order-effects experiment** (H-order): the LLM-backed strategy on synthetic fixtures,
   with the classical baseline from M1-b as comparison. This is the first candidate that uses a
   model, so it is also the first that must pass the package contract (M0) and the disabled-by-
   default gate.
4. **M1-d — contextuality experiment** (H-contextuality): graph factorisation check on signifier
   co-occurrence. Reuses Stage 2/graph outputs; model-free or LLM-free where the graph contract
   already exists.
5. **M1-e — coherence experiment** (H-coherence): network-exposure baseline vs amplification
   signature. Largest scope; explicitly the last, and only after #149 core release priority is
   respected.
6. **M1-f — write-up of the comparison**: whichever baseline wins is the finding, including the
   publishable null ("was considered as a formal alternative and did not outperform the classical
   baseline").

### M2. Verification minimum per step (from the analytical-strategies skill)

- focused Stage 3 tests pass: `tests/test_analytical_strategies.py` and
  `tests/test_analytical_strategy_packages.py`;
- `ruff check` and `ruff format --check` pass on new files;
- `python tools/verify_contracts.py` passes;
- input JSONL hash is unchanged after a run;
- a synthetic graph demonstrates heterogeneous components (for M1-d/e);
- disabled backends return an explicit disabled status or a clear refusal, never a silent success;
- EP24 is refused at config and at runtime for every new surface;
- a `--dry-run` over real records writes nothing.

### M3. Costs and privacy

- Model cost: M1-c only; bounded batches, `scan_limit`/`batch_size` from settings; no cloud
  fallback (`allow_cloud_fallback: false`).
- Privacy: synthetic/public fixtures only; EP24 strictly restricted; no private media to any
  service (§C; #193/#194 boundary).

---

## Part III — References added in this change

Two agenda-named sources were missing from the public shelf; both are added to `sources/
BIBLIOGRAPHY.md` §6f (metadata only, verified against Crossref 2026-12-10):

- **Wendt, Alexander (2015). *Quantum Mind and Social Science: Unifying Physical and Social
  Ontology*. Cambridge University Press.** — DOI [10.1017/cbo9781316005163](https://doi.org/10.1017/cbo9781316005163)
  (the second Crossref hit, a journal book review of the same title, was excluded).
- **Pylkkänen, Paavo (2007). *Mind, Matter and the Implicate Order*. Berlin: Springer.**
  — DOI [10.1007/978-3-540-48058-7](https://doi.org/10.1007/978-3-540-48058-7).

No other reference rows changed. The four offline registrations the issue ordered (Honkela,
Lehdonvirta, Ahmavaara, Mustonen) are already in §6e via the merged #305.

---

## What this document does not establish

- It is not approval to build anything. M1-a can be started on owner approval; everything after
  needs its own scoped issue.
- It does not licence quantum formalism inside Stage 1/2 prompts, codebooks or schemas.
- It does not claim any source in the shelf is validated, and it does not turn the owner's Ψ into a
  method.
- It does not edit manuscripts; the article section described in T2 is a proposal for the
  human-authored text.

---

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective
intelligence assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**.
The working formula is **AI = Human + LLM + Language + Internet**. Tomi Toivio remains responsible
for scientific decisions and the final text; agent contributions are proposals subject to human
review.

LaclauGPT