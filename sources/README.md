# This workspace has moved

The publication-safe literature workspace that used to be here — `SOURCES.md`, `SUMMARIES.md`,
`READING_SUGGESTIONS.md` and the thematic collections — is now in the private repository,
`TomiToivio/LaclauGPT-Private`, under `literature/`.

**This repository publishes no literature summaries.** Two places maintaining one bibliography is how an
index rots, so there is one home for source stewardship and it is the private one.

What this directory *does* publish is metadata: [`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md) lists the works the
theory, method and publication documents cite, with a DOI, ISBN or ISSN where one exists — author, year,
title, publisher, pointer, nothing else. A citation is public information; a note about what a source means is
an interpretation, and interpretations are published as research output or not at all.

Moved on 7 December 2026 (#153). The files crossed byte-identically; each one's `sha256` and the source
commit are recorded in `LaclauGPT-Private/literature/archive/README.md`, so a later reader can prove the
copy is the one that came across.

## For agents

Maintain the compact source index in `TomiToivio/LaclauGPT-Private` at `literature/archive/SOURCES.md`,
where the public workspace landed. Never recreate the index in a public repository.

If you are asked to summarise a source, index a PDF, or maintain reading suggestions, do that work in
`LaclauGPT-Private/literature/` and follow its `README.md`. The enduring rules, unchanged by the move:

- bibliographic metadata only from verifiable information in the document or a reliable external source;
- a source's claims stay distinct from LaclauGPT's interpretation;
- no PDFs, extracted full text, private annotations or long copyrighted passages in any Git repository;
- update an existing note rather than adding a duplicate — deduplicate by file hash first, then DOI.

## The one thing still local here

`sources/pdfs/` remains a Git-ignored scratch directory for local PDFs. It is not an archive and nothing in
it is tracked. The real store is documented in the private repository.

## Public citation metadata (#244)

The public citation entry point is [`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md): verified metadata and stable
identifiers for the works the theory, method and publication documents cite. It is not a copy of the private
literature index and contains no literature summaries.

Two records that are not bibliography but are cited the same way:

- LaclauGPT software archive: https://doi.org/10.5281/zenodo.24714838 ; [citation metadata](../CITATION.cff).
- ELIXIR RDMkit, Data life cycle: https://rdmkit.elixir-europe.org/data_life_cycle

Add only verified public references directly relevant to public methodology; keep complete literature notes and indexing private.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
