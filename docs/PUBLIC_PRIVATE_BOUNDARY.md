# Public repositories are open source; private repositories are the research

**Owner rule, 2026-12-15.** It applies to issues, code, documents, configuration, tests and results alike.

> Public repos are for open-source work anyone could participate in. Actual university and research
> projects — EP24, AI26, FI27, HU26 and the rest — live in the private repositories.

This extends the earlier stewardship rule (public ships the *mechanism*, private holds the *material*) from
data to everything: an agent that keeps the data private but files the research coordination as a public
issue has not followed it.

## The test to apply

Three questions, in order. The first one that answers yes decides the location.

1. **Does it name a study, dataset, manuscript, person or result?** → **private**
   (a study code such as `EP24`/`AI26`/`FI27`/`HU26`, a paper or draft, a reviewer, a named individual, a
   measured finding, a target list, a sampling frame, a codebook built from real documents).
2. **Could an outside contributor build, run and test it with synthetic fixtures and public documentation —
   without our data, our credentials, our infrastructure or our research question?** → **public**
3. **Does a published paper depend on this exact code?** → **public and frozen**: it is a reproducibility
   artefact, kept readable and unchanged, and it does not grow new features. Mark it as such.

If the answer is "private, but the framework needs a generic version", the split is: generic part public,
study-specific part private. Do not compromise by publishing half a study pipeline.

## What goes where

| Thing | Public | Private |
|---|---|---|
| Generic collectors, storage contracts, analysis engines, visualisation library, schemas, CLI | ✅ | |
| Tests and synthetic fixtures proving that generic behaviour | ✅ | |
| Documentation of how the machinery works | ✅ | |
| Study pipelines and adapters (`pipelines/ep24/`, study-specific stages) | | ✅ |
| Issues that coordinate a study, a paper deadline, or a run on our hosts | | ✅ |
| Manuscripts, drafts, comments, reviewer correspondence, publication plans | | ✅ |
| Codebooks, sampling frames, target lists, registries derived from real documents | | ✅ |
| Results, exports, measured findings (unless an anonymised aggregate is published) | | ✅ |
| Credentials, endpoints, machine state, operational settings | never in Git | 0600 local files |
| Code a published paper depends on | frozen ✅ | |

## Issues are code

The rule fails most often here, because an issue feels like coordination rather than content. Both examples
are from this project:

- **Public** — "the Eduskunta collector drops the embedded publish date": a defect in generic code,
  reproducible by a stranger from the public repository and a public page.
- **Private** — "review the EP24 FI/PL/PT replay and prepare the Roihu run": names a dataset, a host and a
  research decision. It cannot be reproduced outside, so it is not an open-source issue.

Corollary: an issue is not private merely because it is inconvenient to explain. "Improve NER label merging"
is a public defect if the code is public and the fixture is synthetic.

## Enforcement

- The rule is binding in every repository's `AGENTS.md`. Where this document and a habit disagree, this
  document wins.
- **New study-specific code is not added to a public repository.** If a change is only meaningful for one
  study, it belongs in the private repository, even when it touches a public module.
- A public issue that turns out to name a study is transferred, not relabelled.
- A public file that mixes both (a generic engine with a study adapter inside) is split when it is next
  touched — the generic half public, the adapter private — rather than left as a precedent.

## Current state, measured 2026-12-15

The rule is new; the public trees predate it. Tracked files whose path names a study:

| Public repository | Tracked files | Study-named paths |
|---|---|---|
| `LaclauGPT` | 373 | 33 |
| `LaclauGPT-Data-Analysis` | 1,556 | 346 |
| `LaclauGPT-Data-Collection` | 763 | 185 |
| `LaclauGPT-Data-Visualization` | 566 | 204 |

**That is 768 paths on the wrong side of a rule written today.** They are not deleted and not moved in
bulk: some of them are the reproducibility artefact of a published paper (the EP24 pipeline has a DOI), and
deleting those would damage the record. The migration is tracked in the private repository and proceeds
module by module, with the "published and frozen" exemption decided per artefact rather than assumed.

Until a path is migrated or exempted, it stays where it is and does not acquire new study features.

---

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective intelligence
assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**. Tomi Toivio remains
responsible for the rule and for every decision it defers; agent wording is a proposal subject to his review.

LaclauGPT
