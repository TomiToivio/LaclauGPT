---
name: research-practice
description: Use when appraising sources, designing a comparative sample, analysing alternative media, running the RDMkit data life cycle, setting a manual coding exercise, or screening a commercialisation lead for LaclauGPT.
---

# Research practice skill (version 1, 2026-12-09)

Companion to [docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md](../../docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md) and the
[comparative source registry](../../docs/COMPARATIVE_SOURCE_REGISTRY.md). Issue [#247](https://github.com/TomiToivio/LaclauGPT/issues/247).

Six components the research plan asks for, each with a procedure and a failure mode it exists to prevent.
**Attribution:** any public message this skill produces ends with a standalone `LaclauGPT` line; commits are
authored `LaclauGPT <tomi.toivio@helsinki.fi>`; Markdown edits are signed.

## 1. Source appraisal

For one source, answer in this order and stop at the first "no":

1. **What is the unit?** One document, one speech, one post, one event, one person?
2. **Who produced it, and in what role?** Distinguish a movement statement, reporting *about* a movement, and a
   documented audience response. They are three different objects.
3. **What does the licence actually permit?** Verify against Crossref, DataCite or the publisher's own
   statement. Cite-only, TDM-only, CC0 and CC-BY are four different regimes. **Never guess a licence.**
4. **What coverage does it claim, and what does it omit?** A tracker threshold is a silence, not an absence.
5. **What provenance must be retained?** Canonical URL, source identifier, timestamp, original language,
   extraction method, version or snapshot date.
6. **What ethics applies?** Identifiable testimony is not a dataset. Check redistribution terms separately.

*Failure it prevents:* treating a discovery lead as evidence, and pooling objects under incompatible licences.

## 2. Comparative sampling

- State the comparison as a **hypothesis about positions** (US core, Finnish semiperiphery, Kenyan periphery),
  then test it **relation by relation**: who commissions annotation, who controls compute, who performs
  labour, who captures value, who can refuse.
- **Publish denominators before frequencies.** A proportion without its base is a rhetorical move.
- Compare **matched AI subsets**, not whole corpora. Document language and source coverage per cell.
- An uneven sample that favours Finnish depth is a design choice: say so, and say what it cannot support.

*Failure it prevents:* reading a sampling gap as a finding about the world.

## 3. Alternative-media analysis

Apply Kellner's three questions to the same controversy, to each genre separately:

1. Who produced and distributed the account?
2. How did it represent the conflict?
3. What reception is documented — and what is merely assumed?

Keep archive footage, journalism, participant manuals and redistributable datasets as **distinct genres**.
They may be compared; they may not be merged into one table without losing the distinction.

## 4. RDMkit data life cycle

| stage | obligation |
|---|---|
| Planning | assign stewardship, permitted uses, retention |
| Collection | capture provenance and rights |
| Processing and analysis | retain versions, transformations, validation samples |
| Preservation | **test restoration**, do not assume a backup is restorable |
| Sharing and reuse | document access, licences, anonymisation, citation |

Use a short architecture decision record when a choice creates an obligation across modules.

## 5. Manual coding exercise

Rotate the language with the task, one small exercise at a time:

| language | exercise |
|---|---|
| Python | parse one Hansard document; assert provenance fields survive the parse |
| JavaScript | inspect how a dashboard represents missing coverage rather than zero |
| R | compare two matched sampling frames and report the denominators |

Procedure: hand-code a small example first, inspect the output, then ask an agent to review it. The point is
to know what the code should produce before the code produces it.

## 6. Commercialisation screening

Report buyer or funder, service fit, deadline and primary link — and nothing else until those four exist.
Services are installation, configuration, training, validation and maintenance of custom pipelines; the
software stays open source. Establish rights and responsibilities before writing a customer proposal. Demos
use approved public material only, never EP24 or restricted data.

*Failure it prevents:* a proposal written before it is known who is buying and on what terms.

## Review rhythm

In research and project reviews: **one source → one decision**, plus one short journalistic angle and one
hands-on exercise. In weekly reviews propose one genuinely fresh research question and one feasible action.
Avoid scope creep, and keep the December project plan and the validated core ahead of optional extensions.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
