# Language policy

Owner decision 2027-01-02 ([#412](https://github.com/TomiToivio/LaclauGPT/issues/412)).
Extended by owner decision 2027-01-02 ([#415](https://github.com/TomiToivio/LaclauGPT/issues/415): add Lean 4 as a tertiary specialized language).
The project remains **Python-first**. This policy defines the canonical three-tier
language hierarchy for all LaclauGPT components, documentation and enforcement
checks. Existing Python/R/JavaScript workflows remain supported and unchanged;
tertiary and experimental languages are allowed for justified uses, never a
mandate to reimplement the pipeline.

## Hierarchy

| Tier | Allowed languages | Intended use |
| --- | --- | --- |
| 1 — Primary | **Python** | Default implementation language, pipeline orchestration, scientific methods, AI, data processing and integration |
| 2 — Secondary | **JavaScript, R** | JavaScript for visualization and interfaces; R for statistical analysis and computational social science |
| 3 — Tertiary | **Rust, Julia, Hy (Lisp), SWI-Prolog, Datalog, ProbLog, SPARQL, Lean 4** | Specialized, justified, modular components |
| 3 — Experimental only | **MeTTa / OpenCog Hyperon** | Isolated research prototypes; not a mandatory production dependency |

## Tertiary language roles

- **Rust**: benchmark-driven acceleration, memory-efficient data processing, graph
  algorithms and infrastructure; prefer existing Python bindings and use
  PyO3/maturin for custom extensions where justified.
- **Julia**: numerical scientific computing, complex systems, dynamical systems
  and agent-based social simulation (ABSS); take advantage of Julia support on
  CSC Roihu.
- **Hy**: Lisp-style symbolic expressions, macros and domain-specific languages
  integrated with Python.
- **Lean 4** [#415]: optional formalization of discourse-theoretical constructs,
  typed ontologies, inference rules and machine-checked proofs of computational
  invariants. Formal proofs establish consequences of stated assumptions, not
  empirical validity of social theory. Modules must be isolated, reproducible,
  tested with pinned toolchains, and expose documented interfaces. No mandatory
  production dependency or rewrite; Jac is a separate candidate and not approved
  by this issue.
- **SWI-Prolog**: general-purpose logic programming and explicit symbolic
  inference; consider Janus for Python integration.
- **Datalog**: declarative and recursive discourse graph queries.
- **ProbLog**: probabilistic logic and uncertainty-aware symbolic inference, with
  calibrated or otherwise justified probabilities.
- **SPARQL**: semantic graph queries where RDF representations are used.
- **Lean 4**: formal verification of discourse-theoretical constructs, typed ontologies, inference rules, and machine-checked proofs; optional auxiliary layer with no mandatory production dependency.
- **MeTTa**: experimental neuro-symbolic research only, isolated from the core
  production pipeline.

Python-accessible symbolic and accelerated libraries such as miniKanren (kanren),
egglog, SymPy, Polars and rustworkx may be evaluated without treating them as
additional general-purpose languages.

## Rules

1. **Python is the primary integration layer** and the default for new core code.
2. **JavaScript and R keep their existing secondary roles**: visualization and
   interfaces (JavaScript), statistical analysis and computational social
   science (R).
3. **Tertiary components require a documented scientific or engineering
   justification**, with profiling and reproducible benchmarks for
   performance-driven changes.
4. **Tertiary implementations stay modular**, with stable Python-facing
   interfaces or documented data contracts, tests, pinned environments and
   reproducible installation instructions (including CSC Roihu where relevant).
5. **Experimental dependencies remain optional**; do not rewrite existing
   working implementations solely to introduce a new language.
6. **Evidence and provenance are preserved**; empirical annotations are
   distinguished from derived symbolic inferences. Laclauian equivalence must
   not be conflated with mathematical equality, nor should probabilistic
   confidence be assumed without justification.
7. **Enforcement checks**, where present, accept all tier-1/tier-2 languages by
   default and flag tier-3/tier-4 usage for review rather than blocking it.
8. **Formalization is optional and auxiliary**. Formal proofs establish consequences
   of stated assumptions, not empirical validity or soundness. LaclauGPT must not
   be rewritten or refactored solely to enable formal verification. Tactic-mode
   proofs are permitted when justified; proof-relevant content remains distinct
   from political-theoretical claims. The primary corpus and pipeline remain in
   Python.

## Component repositories

This document is the canonical policy. Component repositories carry the same
hierarchy in their own `AGENTS.md`:

- [LaclauGPT-Data-Collection](https://github.com/TomiToivio/LaclauGPT-Data-Collection/blob/main/AGENTS.md)
- [LaclauGPT-Data-Analysis](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/AGENTS.md)
- [LaclauGPT-Data-Visualization](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/blob/main/AGENTS.md)

Propagation to the component repositories is tracked in
[#412](https://github.com/TomiToivio/LaclauGPT/issues/412) and extended by [#415](https://github.com/TomiToivio/LaclauGPT/issues/415).

*This document is edited collaboratively by the collective intelligence: an
assemblage of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet.*

AI (愛) - Don't Collapse The Wave Function!
