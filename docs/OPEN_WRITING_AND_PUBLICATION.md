# Author-led open writing and publication

**Status:** canonical for how LaclauGPT manuscripts are written, reviewed and published ([#244](https://github.com/TomiToivio/LaclauGPT/issues/244)).
**Owner:** Tomi Toivio.

LaclauGPT publishes its software openly and writes its science under a single author's hand. Those two
commitments are not in tension, but they need to be stated together, because an open repository invites the
assumption that everything in it is a committee draft. It is not. The manuscripts are Tomi's; the evidence,
the tooling, the checks and the criticism are the community's.

## 1. Who writes what

| Artefact | Written by | Agents may |
| --- | --- | --- |
| The four manuscripts (see `docs/PUBLICATION_PLAN.md`) | Tomi Toivio alone, on every branch | Read them; report suspected typographical or grammatical errors; propose substantive changes as separate files under `research/drafts/` or as issues |
| `THEORY.md`, contract and method documents | Tomi decides; documentation agents draft | Draft and revise, with the change visible in a PR and the claim attributable |
| Codebooks, prompts, schemas | Tomi for the locked core; module owners for the rest | Implement, document, test; never silently redefine an analytical concept |
| Public research documentation, examples, this policy | Documentation agents | Write and maintain |

The TOMI-LOCKED rule in `AGENTS.md` is the operative form of the first row: a manuscript is read-only to
agents, and a broad instruction such as "update the docs" does not unlock it.

## 2. Proposals, not edits

A proposal is worth more when the researcher can accept it in one reading. The shape that works here:

- a separate file under `research/drafts/` (template and conventions in `research/drafts/README.md`), or an
  issue when the change is small;
- the manuscript and section it addresses;
- the proposed text, or a precise description of the change;
- the evidence, with a locator a reader can check;
- what would make the proposal wrong.

State the proposal's status honestly: an untested reading is a proposal, a reproduced count is a finding, and
a model output is neither until a researcher has adjudicated it. No agent may draft a results section by
filling in plausible numbers. `docs/PUBLICATION_PLAN.md` states the same prohibition about preliminary
results, and it holds regardless of deadline pressure.

## 3. Venues

The publication plan names the four manuscripts and their deadlines; the venue for each is Tomi's decision,
taken when the manuscript is close enough to submit.

- **Peer-reviewed journals first** for the empirical and methodological papers. The EP24 study appeared in
  *Anali Hrvatskog politološkog društva* 23(1) (2026), [10.20901/an.23.06](https://doi.org/10.20901/an.23.06),
  open access.
- **arXiv or another appropriate preprint server** when a preprint helps: it establishes priority, invites
  comment before review and satisfies funder expectations. For a social-science paper the realistic
  categories are `cs.CY` (computers and society) and the physics/society category, with SocArXiv as the
  discipline-native alternative. The choice of server, category, licence and timing belongs to Tomi, and it
  is made against the target journal's preprint policy — some journals treat a posted preprint as prior
  publication, and that is a decision no agent can take on the author's behalf.
- **Zenodo** for software and for public-safe data objects: tagged releases with a DOI, never row-level
  research data. The software DOI is [10.5281/zenodo.24714838](https://doi.org/10.5281/zenodo.24714838); each
  module has its own archive. A dataset DOI is a separate, separately authorised decision.

An agent may prepare a submission package — metadata, reference list, figure exports, a licence check, a
camera-ready diff — and must stop there. Uploading, posting or submitting is an action by the author.

## 4. What open writing means here

Open scholarship in this project is not "publish everything". It is the combination that
`docs/DATA_LIFECYCLE.md` already describes:

- methods, prompts, schemas, codebooks and provenance are public, because a reader must be able to audit how
  a claim was produced;
- restricted material stays restricted, because a participant did not consent to becoming a public dataset;
- the *reasoning* is published even where the *data* cannot be, and a reader is told which of the two they
  are looking at.

The practical consequence for writing: a manuscript sentence that depends on restricted material must say
what kind of evidence it rests on and how a reader could test the reasoning without the data. "Aggregate
described, row-level withheld" is a legitimate sentence. A citation to a private file is not.

## 5. Review, credit and the record

- Software authorship and research authorship are separate credits; see `docs/PROJECT_DESCRIPTION.md` §3.
- Agent contributions are attributed as `LaclauGPT` under `docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md`;
  human co-authors keep their own names and their own authority over the text.
- Review evidence — reader reports, decision letters, correspondence — is private operational material. It is
  recorded in `LaclauGPT-Private`, not in a public repository, and never pasted into an issue.
- A published paper is cited by its DOI, not by a repository path that may move.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
