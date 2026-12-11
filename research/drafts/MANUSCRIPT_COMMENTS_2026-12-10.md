# Comments on *LaclauGPT: Ideological contestation over AI* (2026-12-10)

**Comments only. No manuscript text was modified.** The manuscript is human-written and carries its own banner
saying agents must not edit it; this file is the separate suggestion channel it names (`research/drafts/`). Each
comment is anchored to a section and is quotable as-is.

Source: the entity-layer audit recorded in TomiToivio/LaclauGPT#313, plus a reference check run on 2026-12-10 (results
in §7 below). No corpus content, count or identifier from any study appears here.

---

## 1. Abstract and §4.2 — the identity layer is a validation object of its own

The abstract's prospective framing ("does not report an empirical mapping … nor establish the validity of the revised
pipeline") is correct and should stay. One addition would strengthen it: identity resolution currently appears only
inside stage 4 of the workflow, as if it were a preprocessing detail. It is the stage where a discourse pipeline
loses interpretability, and §3.4 already argues this ("semantic similarity is insufficient grounds for merging
political meanings"). Naming it in the abstract as a **validation object with its own error types and reported
quantities** matches what §4.2 already promises for other constructs.

## 2. §3.4, stage 4 — specify the decision procedure, not only the principle

Stage 4 currently says: *"Match recurring names and expressions to a persistent codebook. Preserve original wording,
contextual roles, and competing meanings. New entries and proposed merges remain provisional until reviewed."*

The principle is right; the procedure is what makes it auditable. Suggested addition, in the register of the
surrounding text:

> Resolution proceeds in a fixed order: a stable published identifier; a reviewed alias valid within its declared
> scope and time window; an independently verifiable public fact; and, failing those, candidate retrieval for human
> review. Similarity scoring may propose candidates and must not produce a match. When sources disagree, or when the
> necessary scope is unavailable, the procedure returns an explicit refusal rather than the nearest label. Refusals
> are counted and reported alongside matches, because a resolver that abstains almost everywhere and one that merges
> almost everywhere fail in different ways and both failures are measurable.

Two consequences worth stating because they are contested in practice: an alias is authoritative only inside a
declared scope (the same party name exists in many countries; the same acronym denotes different institutions), and
a temporal validity window belongs to the **form**, not to the actor — a party's former English name is not evidence
about its current one.

Implementation: `tools/entity_resolution/cascade.py` (order, named refusal reasons), `tests/test_entity_resolution.py`
(26 tests, synthetic fixtures).

## 3. §3.4 — name the classes of merge a rule can refuse

The paragraph beginning *"Persistent context should improve consistency without becoming a mechanism for reproducing
earlier mistakes"* is the right place for a closed list, because it converts an aspiration into something testable:

> Automated merging is inadmissible, irrespective of a similarity score, where the difference carries the claim:
> reversed argument order under a contrast marker; two institutional acronyms that differ by a letter; a person and
> an institution built from that person; a role noun and a named actor; an actor and the ideology named after it; a
> transliteration and its source script. Where a parenthetical qualifier is present on one side only, the pair is not
> decidable by rule and must be reviewed, because a qualifier may be a translation gloss, a provenance annotation, or
> the only thing distinguishing two actors.

One case the audit adds from experience: **equal acronyms for different institutions** ("European Commission" and
"European Community" are both EC) are more dangerous than acronyms one letter apart, because no spelling difference
exists to trigger a check. `tools/entity_resolution/rules.py` refuses both.

## 4. §4.2 — make "excessive entity merging" a measured quantity

§4.2 lists "excessive entity merging" among error causes, which is right. The recommendation is to promote it from a
listed cause to a **reported result**, with the same treatment as the other constructs:

- report **false merges** and **false splits** per method, with the method named (exact identifier, reviewed alias,
  verifiable public fact, candidate review);
- report **unresolved coverage**: the share of label occurrences that received no identity, and how error rates vary
  with coverage — the abstention argument already made for theoretical codes applies unchanged to identities;
- report reviewer disagreement on **merge decisions** separately from disagreement on coding;
- freeze the rule set and the registry before the held-out sample is touched, and state that the held-out evaluation
  was not used to tune either. If development and evaluation corpora differ in domain, that is a **transfer** claim
  and should be reported as one, not as an accuracy figure.

A single aggregate precision number would be less informative than these four, for the same reason §4.2 gives about
rare theoretical relations. Checklist: `docs/validation/ENTITY_LAYER.md`.

## 5. §4.4 — separate the authority to preserve from the authority to use

§4.4 treats access as one decision. Two decisions are distinct and are often held by different people: the authority
to **preserve** material (retain, back up, restore) and the authority for **secondary use** (reuse in a new analysis,
a new project, a rule set, a benchmark). Methodological development on material already held is a secondary use and
needs its own recorded permission; a preservation authorisation does not imply it, and neither does an ethics
approval for the original study.

One further point bearing on any deposit: where a repository publishes a record's metadata even when its files are
restricted, a **metadata-only release is still a publication** and still needs authorisation. That is the kind of
detail usually discovered afterwards.

## 6. §4.4 — say how derived annotations travel

One sentence: derived labels should be released, if at all, with their codebook version, model and prompt version,
and a marker distinguishing **what the source said** from **what a model proposed**, so that a downstream reader
cannot harden an annotation into a finding.

## 7. Reference check (2026-12-10)

Every DOI in the reference list was queried against Crossref; every book without a DOI was checked against Open
Library. Method: exact DOI resolution plus title/author/year comparison, not a citation-style guess.

| reference | result |
|---|---|
| Gebru & Torres 2024 | resolves; First Monday 29(4), 2024 ✓ |
| Jasanoff 2015 | resolves; *Dreamscapes of Modernity*, 2015 ✓ |
| Koljonen et al. 2025 | resolves; Brill book chapter, 2025 ✓ |
| **Kozlowski 2026** | **DOI does not resolve (HTTP 404)** — see below |
| Lindgren 2023 | resolves; Edward Elgar handbook, 2023 ✓ |
| Nelimarkka 2026 | resolves; *Big Data & Society*, 2026 ✓ |
| Oldenburg & Papyshev 2025 | resolves; AIES proceedings, 2025 ✓ |
| Palonen 2025 | resolves; Helsinki University Press, 2025 ✓ |
| Richter et al. 2023 | resolves; Elgar handbook chapter, 2023 ✓ |
| Wachinger et al. 2025 | resolves; *Qualitative Health Research* 35(9), 2025 ✓ |
| Andreessen 2023, DAIR 2022 | URLs return HTTP 200 ✓ |
| DeLanda 2016, Bastani 2019, Weatherby 2025, Yudkowsky & Soares 2025, Kurzweil 2024, Lindgren 2020, Haraway 1991, Feyerabend 1975 | all found by title/author/year ✓ |

### 7.1 One reference needs a corrected DOI

The manuscript gives Kozlowski as `10.1007/s11186-025-09585-z`. That DOI **does not resolve**. The article exists in
*Theory and Society* under **`10.1007/s11186-026-09685-z`** (there is also an OSF preprint, `10.31235/osf.io/uezdq_v1`).
The difference is in two segments of the string, which is exactly the kind of error a reader cannot detect without
clicking. Suggested correction — reference-list formatting only, no change to the argument.

### 7.2 One number cannot be re-derived from the corpus

§4.2 contains the paper's only empirical figure: *"ETLA supplied 41 of the 42 Finnish-language elite records."* The
figure is consistent with the private draft it came from, but it is **frame-specific**: the AI26 store holds 4,320
Finnish-language records, of which 53 carry an ETLA affiliation, so the 41/42 pair cannot be reproduced without the
elite-frame manifest and its observation window. Two options, both fine: cite the audit artifact that defines the
frame, or rephrase as a qualitative statement about concentration. As written, a reader can check the denominator
only by asking the author.

### 7.3 What the check does not establish

That a reference exists and a number matches its container is not that the manuscript's attribution of a claim to it
is correct. Page-level attributions (e.g. Lindgren 2023, pp. 17–18; DeLanda 2016, pp. 10–11) require the books
themselves; this check did not read those pages and does not certify them.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.
