# AI26 #297 — Analysing methods shortlist and the signifier-dossier pilot: design proposal

**Status:** proposed, 2026-12-11; doc-only design for [#297](https://github.com/TomiToivio/LaclauGPT/issues/297),
recording owner directive [comment-7623361670](https://github.com/TomiToivio/LaclauGPT/issues/297#issuecomment-7623361670).
No code, no settings, no codebook, no canon, no data change, no deployment. Existing core (Stages 0–2),
research decisions, codebooks and migration scope (#329) stay unchanged.

**Coordination:** this note is the Analysing-side companion to #329's migration scope. The seven lenses
belong **under Analysing** (the optional independently runnable Stage 3 environment), not seven new
pipeline phases. Where a capability already exists in the codebase, this proposal says *which module*
carries the lens and what is missing; it does not invent parallel machinery.

---

## 1. Owner directive (verbatim scope)

> Put these under **Analysing**, not seven new pipeline phases. Computational Social Science, Social
> Data Science and Digital Humanities describe complementary research practices; the other four supply
> candidate techniques. Keep the existing Laclau–Mouffe core, research decisions, codebooks and
> migration scope (#329) unchanged.

> **First experiment: a provenance-linked signifier dossier.** Start with 30–50 public, attributable
> AI26 passages on one Finnish parliamentary controversy. If adding another arena, sample it separately
> and do not pool denominators. Before seeing model output, humans annotate a small common subset for
> attribution, signifier, contrast, stance and evidence span, record disagreement, and set aside a
> comparison subset. Run three views over the same frozen sample: lexical/concordance baseline, LLM-only
> proposals, and LLM + symbolic validation + graph. Compare precision of attributable candidates,
> traceability to exact spans, abstentions, reviewer time and genuinely new interpretations that survive
> review. Add the temporal feedback track only when enough linked observations exist. Save results in an
> optional versioned output; no locked pipeline changes, Hermes dependency, or restricted EP24 data.

## 2. Seven lenses: where each already lives (mapping, not new phases)

| Lens | Method worth trying (directive) | Existing Analysing home | Gap |
|---|---|---|---|
| **Computational Social Science** | Discourse Network Analysis: dated actor–claim–stance network, narrow controversy comparison | `discourse_network/` + `dna_statement_coding.py` + `analytical_graph_export.py` (Stage 3, `stage3/`) | Dated actor–claim–stance export per controversy; speaker/claim/stance/date/source kept separate (guardrail is architecture: no endorsement inference) |
| **Social Data Science** | Weighted log-odds as transparent baseline (Monroe–Colaresi–Quinn) | `analysis/` backends (`sklearn_backend`, `gensim_backend`, `statsmodels_backend`, `transformers_backend`) | A `weighted_log_odds` strategy module + stratified comparison (language/arena/time); no module exists yet |
| **Digital Humanities** | Close–distant reading loop: aggregate pattern → concordance, aligned original-language passages, close-reading queue + researcher notes; disconfirming cases refine the coding scheme | `stage1` multimodal evidence-linked representations; `analysis/phase1_baselines.py`; `stage3/cli.py` pipelines | Concordance/queue artifact + "original-language vs translation vs annotation vs interpretation" separation in one versioned output |
| **LLM Structuralism** | **Signifier dossier**: words/signs co-occurring, alternatives filling the same role, evidenced oppositions, e.g. "AI as tool/infrastructure/actor" and what each makes governable | `analysis/social_space.py`, `transformers_backend` (contextual similarity/change detection for *candidates only*) | The dossier itself — the pilot below; label model-generated substitution as hypothetical; researcher review confirms floating/empty-signifier |
| **Symbolic AI** | GOFAI rules + graph constraints: actor attribution, source revision, evidence required for claim edges; abstention on conflict; corpus assertions separate from researcher claim–evidence links | `rdf.py`; `stage3/discourse_graphs/`; `strategies/graphrag.py` (Graph RAG plugin, #825/#827); `strategies/contract.py` evidence validation | SHACL-style constraint layer + explicit abstention; validation = well-formed, never empirical truth |
| **Cybernetics** | Feedback tracing: uptake-and-response sequence across arenas, with response/measurement annotated before fitting (Ashby) | `analysis/luhmann.py` (second-order observation affordances) | A feedback-tracing module + loop-evidence conventions; three events ≠ feedback — each link needs evidence + competing-account test |
| **Systems Theory** | Second-order observation and arena comparison: who draws a distinction, who later observes/quotes/contests it; parliamentary/media/activist recoding ("safe/unsafe", "public/private") | `analysis/luhmann.py` exists; arena comparison uses `ai26_arena_boundary.py` | Arena-recoding comparison study config; systems theory = boundaries/recoding, cybernetics = loop feedback; neither replaces Laclau |

The mapping shows the directive is already *mostly* infrastructure: `strategies/contract.py` gives every
lens the same provenance envelope (model, prompt-hash, codebook-hash, input digest, `validate_evidence`
verbatim-span check, `PROVISIONAL` review state), and `stage3/snapshot.py` gives immutable frozen inputs.
New work is therefore **strategy modules + versioned outputs**, not pipeline phases.

## 3. Pilot protocol: provenance-linked signifier dossier (first experiment)

### 3.1 Sample

- **30–50 public, attributable AI26 passages** on **one Finnish parliamentary controversy**, selected
  from allowed AI26 public sources only. Attribution required: speaker, claim, stance, date, source
  recorded per passage (contract: `EvidenceLink` fields; speaker/claim/stance/date/source stay separate).
- **One arena only** initially. If a second arena is added later, sample it separately and **do not pool
  denominators**.
- **No EP24 or restricted data** anywhere in the pilot. Versioned output only.

### 3.2 Human pre-annotation (before any model output)

- Humans annotate a **small common subset** for: attribution, signifier, contrast, stance, evidence span.
- **Record disagreement** between annotators explicitly (agreement is not automatically convergent
  validity — standing private-issue guidance #145).
- **Set aside a comparison subset** not shown to the models until after the three views are run.

### 3.3 Three views over the same frozen sample

Use one immutable `Stage3Snapshot` (digest-verified) for all three:

1. **Lexical/concordance baseline** — counts, denominators, coverage per stratum; frequency and
   distinctiveness are *not* hegemony (guardrail).
2. **LLM-only proposals** — the strategy runner asks the LLM for signifier candidates with
   evidence spans; output is `PROVISIONAL`.
3. **LLM + symbolic validation + graph** — the symbolic layer validates representation/constraints
   (rdf/SHACL-style or discourse-graph constraints per #825), provenance links attached; abstention
   allowed on conflicting evidence; graph exports reusable, no new server required.

### 3.4 Comparison (the directive's criteria)

Compare across the three views: precision of attributable candidates; traceability to exact spans;
abstentions; reviewer time; genuinely new interpretations that survive review. Report per-view, per
stratum; do not pool across arenas.

### 3.5 Temporal feedback track

Add the feedback-tracing track **only when enough linked observations exist** to test an
uptake-and-response sequence with per-link evidence and a competing-account check (shared news event).

## 4. Delivery plan (review-gated; nothing here runs without approval)

**Phase A (this proposal):** mapping + protocol above, reviewed by Tomi.
**Phase B (after Tomi's approval):** a `strategies/signifier_dossier.py` module + the weighted-log-odds
baseline module, against the existing `strategies/contract.py` and `stage3/snapshot.py`; new tests using
invented rows (assert behaviour, not production counts — pattern from #707/#752).
**Phase C:** frozen public sample assembly + annotation subset; human pre-annotation happens with the
researcher (Tomi/team), then the three views run over the frozen snapshot; results in an optional
versioned output namespace. No locked-pipeline changes; no Hermes dependency; no EP24.

## 5. What this proposal does not authorize

- No new Stage/Phase in the core pipeline; Stages 0–2 semantics unchanged.
- No deployment, no auto-merge, no data movement, no model calls.
- No manuscript edits; ontology remains in #293; December core freeze (#149) unaffected.
- The pilot is *defined*, not executed: execution starts only after Tomi approves this design and
  confirms the sample + annotation subset.