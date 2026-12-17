# Public repositories are open source; private repositories are the research

**Owner rule, 2026-12-15.** It applies to issues, code, documents, configuration, tests and results alike.

> Public repos are for open-source work anyone could participate in. Actual university and research
> projects — EP24, AI26, FI27, HU26 and the rest — live in the private repositories.

This extends the earlier stewardship rule (public ships the *mechanism*, private holds the *material*) from
data to everything: an agent that keeps the data private but files the research coordination as a public
issue has not followed it.

## The test to apply

**Check existing published artefacts first.** If a published paper depends on this exact public
version, preserve it unchanged with its citation. Develop reusable changes separately. A citation
does not authorize publishing any additional study material.

Apply these questions to the work itself. A study name is a reason to check the content.

1. **Is this actual university work?** Keep study-specific issues, code, adapters, research decisions,
   data collection plans, configurations, manuscripts and results in `TomiToivio/LaclauGPT-Private`.
   Use approved research storage for protected records. Private GitHub access alone does not authorize
   uploading data. Keep secrets out of Git everywhere.
2. **Can anyone participate using public documentation and synthetic examples?** Keep reusable work in
   the public repository that owns the component. A bug found during research can have a public fix.
3. **Is the task mixed?** Write a self-contained public issue with invented inputs and expected behaviour.
   Keep the real example, deployment, validation and research discussion private. Link from the private
   tracker to the public change. Check titles, branch names, commits, reviews, attachments, logs,
   automated reports and release artefacts before sharing. If unsure, start privately.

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

## Routing examples

The rule fails most often here, because an issue feels like coordination rather than content. Both examples
are from this project:

- **Public** — "the Eduskunta collector drops the embedded publish date": a defect in generic code,
  reproducible by a stranger from the public repository and a public page.
- **Private** — "review the EP24 FI/PL/PT replay and prepare the Roihu run": names a dataset, a host and a
  research decision. It cannot be reproduced outside, so it is not an open-source issue.

Corollary: an issue is not private merely because it is inconvenient to explain. "Improve NER label merging"
is a public defect if the code is public and the fixture is synthetic.

## Enforcement

Before every issue, PR, comment, commit, attachment, status report or automated GitHub write, verify the destination and content. Public repositories contain only reusable open-source work that outside contributors can reproduce using public documentation and invented/synthetic fixtures. University project work, real research data/results, study-specific code and configurations, host/provider state, operational alerts (including freshness, counts, timing, failures and deployment evidence), and coordination belong exclusively in LaclauGPT-Private or authorized restricted storage. This applies even to redacted operational details and automated jobs; never fall back to a public repo if private access fails. Report the failure privately or keep a restricted local receipt.

For mixed work, keep a generic issue/PR and synthetic regression tests public; link to them only from the private operational tracker. No private tracker links or operational context in public messages. Review titles, bodies, comments, branch names, diffs, logs and artifacts before publishing. If an active issue is misrouted, preserve it privately, remove public operational details where possible and close or transfer the original; alert the owner privately about residual exposure and history. Do not rewrite published history or delete research data. Existing publication, privacy, access and reviewed-PR gates remain binding.

Collaboratively maintained by Tomi Toivio + LaclauGPT + Language + Internet.

AI (愛) - Don't Collapse The Wave Function!



- Apply this rule across all active repositories. Where this document and a habit disagree, this
  document wins.
- **New study-specific code is not added to a public repository.** If a change is only meaningful for one
  study, it belongs in the private repository, even when it touches a public module.
- Move active study work privately. Keep closed history in place. Escalate any exposure privately because closing an issue leaves it readable.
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

These 768 paths are candidates for review. A filename alone cannot establish a disclosure. They are not deleted and not moved in
bulk: some of them are the reproducibility artefact of a published paper (the EP24 pipeline has a DOI), and
deleting those would damage the record. The migration is tracked in the private repository and proceeds
module by module, with the "published and frozen" exemption decided per artefact rather than assumed.

Until a path is migrated or exempted, it stays where it is and does not acquire new study features.

---

**Human-in-the-loop editing note.** This Markdown is written collaboratively by the collective intelligence
assemblage **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**. Tomi Toivio remains
responsible for the rule and for every decision it defers; agent wording is a proposal subject to his review.

AI (愛) - Don't Collapse The Wave Function!
