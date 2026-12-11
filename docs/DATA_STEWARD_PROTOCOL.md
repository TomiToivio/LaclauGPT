# Data steward protocol

Who may do what to research data, what evidence each permission leaves behind, and which parts a machine checks.
This document exists because "we follow good data practice" cannot be audited, while "gate 3 requires artifact X and
the artifact names a person and a date" can.

It applies to every project in this repository. Where a study has its own approvals — an ethics statement, a data
management plan, a funder's terms — those add requirements and never relax one stated here.

## Roles

| role | decides | does not decide |
|---|---|---|
| **Controller** (the PI) | what may be preserved, what may be used, who else may use it | how a model is configured |
| **Data steward** | the gates, the artifacts, the data classes, whether a deposit is compliant | scientific interpretation |
| **Analyst** | what the analysis does | access, retention, redistribution |
| **Reviewer** | whether an annotation is defensible | whether the data may be held at all |
| **Agent** (automation) | execution inside a stated permission | any of the above, ever |

An agent may not grant itself a permission by asserting one. Every permission it acts on must be recorded by a
human, with a date, in a place the agent does not control.

## Data classes

Classes are about risk to people, not about technical format. **Political opinion is the default**, not the
exception: most material in this programme is about politics, and much of it concerns people who did not choose to be
studied.

| class | definition | default handling |
|---|---|---|
| **C0 public** | published for general circulation, no reasonable expectation of restriction | may be held and analysed; quotations still risk re-identification |
| **C1 internal** | not secret, but not for publication: working exports, intermediate tables | repository-private; never in a public tree |
| **C2 restricted-personal** | political opinion, sensitive attributes, small-n groups, fieldnotes about identifiable people | repository-private; access list; no external model calls without recorded permission |
| **C3 special category** | anything whose disclosure could harm a participant, or material under a signed restriction | named custodian, minimal copies, no derived export without review |
| **C4 synthetic** | generated fixtures with no person behind them | may be public; must be labelled synthetic |

A document's class is recorded with the record, not inferred at read time. Reclassification is a recorded act with a
reason.

## The seven gates

Each gate has exactly one artifact. A gate without its artifact is not passed, regardless of how the work looks.

| # | gate | artifact | machine-checked |
|---|---|---|---|
| 1 | **Acquisition** — is this material lawfully obtainable for this purpose? | source register row: URL/API, terms, robots/ToS note, date | partly (register exists and is parseable) |
| 2 | **Classification** — which class is it, and why? | class field plus reason | yes (enum + reason required) |
| 3 | **Access** — who may read it, on which hosts? | access list naming people and hosts | yes (list must resolve) |
| 4 | **Processing** — which transformations, models and prompts touched it? | run manifest: model digest, prompt ref, parameters, software version | yes (manifest present and complete) |
| 5 | **Derivation** — what leaves the original, and can it be traced back? | derivation record: span offsets, derived-vs-stated marker | yes (offsets within source length) |
| 6 | **Retention and deletion** — how long, and what removes it? | retention rule plus a deletion rehearsal record | partly (rule present; rehearsal is a human attestation) |
| 7 | **Release** — what may be published, in what form? | release manifest: fields, aggregation level, re-identification review | yes (no C2/C3 field in a public manifest) |

Two rules that are easy to get wrong and therefore stated separately:

- **Metadata-only is still publication.** A record whose files are restricted but whose metadata is published is a
  release under gate 7, and needs the same authorisation.
- **A preservation permission is not a use permission.** Retaining material, backing it up and restoring it are not
  consent to reuse it in a new study, a new rule set or a benchmark. Secondary use is its own gate with its own
  recorded approval.

## The refused adjectives

Words that assert a state without evidence are banned from reports unless they name their warrant.

- **"approved"** must name *who* approved and *when*, or say "not approved".
- **"verified"** must say *what ran* and *what it returned*, or say "unverified".
- **"anonymised"** must say *which method* was applied and *what was checked after*, or be replaced by "pseudonymised
  with residual risk" — because most anonymisation is pseudonymisation.
- **"public data"** must say *which publication act* makes it public, or be replaced by "accessible".

## What this protocol does not do

It does not make a study ethical. It makes the ethical decisions visible, dated and attributable, which is the part a
protocol can do. It also does not replace a data management plan, an ethics review or a legal assessment; it is the
operational layer beneath them.

## Machine-checked parts in this repository

These checks run in `.github/workflows/ci.yml`, so "machine-checked" means a pull request is blocked, not that a
command somewhere could be run. A gate nobody executes is a document, not a gate.

| check | command | fails when |
|---|---|---|
| codebook entry shape and signed share | `python tools/codebook_audit.py --codebooks-dir codebooks --baseline-dir codebooks/audit` | an entry lacks a definition, cannot record a scope, an authority id, a validity bound or a reviewer, or loses signed share against its recorded baseline |
| entity resolution behaviour | `python -m pytest tools/entity_resolution/test_entity_resolution.py` | a veto stops firing, or the cascade starts resolving by similarity |
| derived-offset validity | Stage 0 tests | a claimed span falls outside the retained source length |

The audit reads the codebooks in the shape they actually have. The shared AI26 codebooks are format version 1 —
bilingual blocks, signifiers rather than alias objects, no per-entry scope or reviewer — so they are read through
the adapter in `tools/entity_resolution/codebook.py` rather than rewritten first. The recorded baselines state, per
revision, what that shape can and cannot carry: a baseline of `definition 1.00` with `scope 0.00` is the honest
description of a codebook whose entries have definitions and no scopes, and the gate fails if either number moves
in the wrong direction.

To change a baseline deliberately, run `--update-baselines` in the same pull request that changes the codebook, so
the revision and its recorded share are reviewed together.

LaclauGPT

Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.
