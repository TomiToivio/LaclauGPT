# Sources workspace

This directory is the publication-safe source-reading workspace for LaclauGPT.

## Where the bibliographic index lives

The compact source index — the file that previously lived at `sources/SOURCES.md` — is now kept in the private repository:

**`TomiToivio/LaclauGPT-Private` → `literature/SOURCES.md`**

Do **not** recreate `sources/SOURCES.md` in this public repository. The public workspace keeps the source summaries, the reading queue and the local-PDF workflow, but not the per-source index of processed PDFs.

The reason is copyright: the old index carried a descriptive “LaclauGPT relevance” paragraph for each book or article, and those descriptions of individually copyrighted works created a public-distribution risk. Moving the index removes it from the current public tree; it does **not** remove the old blobs from public Git history. The history decision belongs to Tomi, not to an agent.

## Workflow

1. Drop local PDF files into `sources/pdfs/`.
2. PDF files are intentionally ignored by Git and must remain local unless a source is explicitly licensed and intended for redistribution.
3. Ask an agent to inspect the PDFs and update the tracked Markdown files in this directory.
4. Do **not** add a public `SOURCES.md`. If you have an authorised private checkout, add or update the bibliographic entry in `LaclauGPT-Private/literature/SOURCES.md`; if you only have the public repository, report the verified metadata in the issue/PR and leave the private update to Tomi or an agent with private access.
5. Keep `SUMMARIES.md` as the human-readable source summary file. It is public and must remain copyright-safe.
6. Keep `READING_SUGGESTIONS.md` as the cumulative related-work / reading queue for relevant literature discovered during searches, repository work, issue preparation, or research discussions, even when no local PDF has been added yet.

Recommended agent behavior for each new PDF:

- identify title, authors, year, venue/publisher, DOI/URL when available, and filename;
- record or update one entry in the private `literature/SOURCES.md` only when authorised to work in the private repository;
- add a concise analytical summary in the public `SUMMARIES.md`;
- distinguish the source's claims from LaclauGPT's interpretation;
- explain relevance to the current paper in `PAPER_DRAFT.md` when material;
- note useful concepts, methods, datasets, findings, limitations, and quotations only when necessary;
- avoid copying long copyrighted passages;
- do not infer bibliographic details that cannot be verified from the PDF;
- never commit the PDFs themselves, extracted full text, private annotations, or research data;
- never copy the private source index, its per-source relevance paragraphs, or private annotations back into this public repository.

Recommended agent behavior whenever new LaclauGPT-related literature is discovered, even without a local PDF:

- check `READING_SUGGESTIONS.md` first to avoid duplicates;
- add or update a concise verified bibliographic entry when the source is plausibly relevant to LaclauGPT theory, methodology, empirical AI/AGI discourse, or validation/triangulation methods;
- state briefly why it may matter for LaclauGPT rather than merely collecting titles;
- prefer DOI/publisher/arXiv links and verified metadata;
- move or cross-reference the item into the private source index / public `SUMMARIES.md` if the source is later imported and actually processed;
- treat inclusion as a reading suggestion, not endorsement or automatic incorporation into the paper.

## Suggested structure

```text
sources/
├── README.md
├── READING_SUGGESTIONS.md
├── SUMMARIES.md
└── pdfs/              # local only, Git-ignored
```

`literature/SOURCES.md` in the private repository is the compact bibliographic index. The public Markdown files remain a cumulative reading map and summary layer for the project, not a dump of generated notes. Prefer concise, source-grounded entries and update existing entries instead of duplicating them.
