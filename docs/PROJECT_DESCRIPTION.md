# The shared project description

**Status:** canonical text, mirrored into every repository README and agent file ([#244](https://github.com/TomiToivio/LaclauGPT/issues/244)).
**Owner:** Tomi Toivio decides what the project says about itself. Agents maintain the copies; they do not
rewrite the claims.

LaclauGPT is one project with four code repositories. A reader who lands on the Analysis README and a reader
who lands on the hub README should be told the same thing about what the software is, how it knows what it
knows, and who is credited. This page holds that text once. The READMEs carry a copy between markers so a
diff can prove the copies agree.

## 1. The block

Copy everything between the markers, markers included. Do not paraphrase it inside a README; if the text is
wrong, change it here first and re-sync every copy.

<!-- shared-description:start -->
**LaclauGPT** is the research hub of **Discourse Machine** — the Anarcho-Computational/Discourse-Theoretical
Machine (AC/DT) — an open-source pipeline for collecting, analysing and visualising research data.
[Tomi Toivio](https://orcid.org/0000-0002-1335-0478) created it in
[HEPP at the University of Helsinki](https://www.helsinki.fi/en/conferences/emotions-populism-and-polarised-politics-media-and-culture)
for the 2024 European Parliament election study (EP24). It brings social science and social data science
together through multimodality, Laclau and Mouffe's discourse theory, and large language models.

Credit the collective research design separately from software authorship. [Palonen et al.](https://doi.org/10.20901/an.23.06)
describe AC/DT as an interpretive practice. Drawing on Feyerabend, researchers choose and revise methods as the
material and research question demand. In EP24, researchers observed what curated feeds showed during a
common collection period, kept field notes and used computational annotation to revisit the videos. A feed
observation, an LLM annotation and a researcher's interpretation each have a different evidential status.
Preserve those distinctions when documenting how a political claim was inferred from speech, images or sound.
The paper credits researchers from [CO3](https://www.co3socialcontract.eu/), [PLEDGE](https://www.pledgeproject.eu/),
[MORES](https://mores-horizon.eu/about) and [ENDURE](https://www.endure-project.org/project/index.html). See
[Palonen et al., pp. 168–171](https://hrcak.srce.hr/file/508014) and the
[Helka record](https://helka.helsinki.fi/permalink/358UOH_INST/1ict7no/cdi_crossref_primary_10_20901_an_23_06).
<!-- shared-description:end -->

## 2. What each sentence may be read as claiming

The block is a description of a research practice, not a marketing paragraph. Three things follow, and they
bind code and documentation alike.

| Statement in the block | What it does **not** licence |
| --- | --- |
| "Discourse Machine … an open-source pipeline for collecting, analysing and visualising research data" | A claim that the pipeline produces findings by itself. Outputs are provisional, evidence-linked interpretations for human review. |
| "LaclauGPT is the research hub of Discourse Machine" | A claim about Simon Lindgren's forthcoming *Discourse Machines* (Polity, 2026). The name is a tribute and an open question — is this apparatus a discourse machine in his sense? — and nobody here has read the book. Do not answer it from the title. |
| "researchers choose and revise methods as the material and research question demand" | Method pluralism inside the locked core. Optional methods stay separate, switchable and secondary; the core analysis steps are TOMI-LOCKED. |
| "A feed observation, an LLM annotation and a researcher's interpretation each have a different evidential status" | Treating a model label as an observation, or a researcher's reading as a measurement. Every claim keeps its stage of origin in the record. |
| "Credit the collective research design separately from software authorship" | Listing software contributors as the authors of the research design, or the reverse. They are two credits with two objects. |

The evidential ordering is the same one `docs/FOUR_LAYER_RESEARCH_RECORD.md` and
`docs/CONFIDENCE_AND_UNCERTAINTY.md` encode in the data model: observed material, computational annotation,
interpretive claim, researcher adjudication. Nothing in the description above collapses those layers.

## 3. Credits, and where they live

- **Software:** Tomi Toivio, University of Helsinki; ORCID
  [0000-0002-1335-0478](https://orcid.org/0000-0002-1335-0478); `CITATION.cff` in each repository.
- **Research design and the published EP24 study:** Palonen, Alekseev, Toivio, Koljonen, Carrilho and Agarwal
  (2026), *Anali Hrvatskog politološkog društva* 23(1), [10.20901/an.23.06](https://doi.org/10.20901/an.23.06).
- **Consortia and funders:** CO3, PLEDGE, MORES and ENDURE; funding acknowledgements stay in each README's
  funding block and are not shortened in translation.
- **The four manuscripts:** Tomi Toivio alone; see `docs/OPEN_WRITING_AND_PUBLICATION.md`.

Software DOI and dataset DOI are different objects. The software DOI is
[10.5281/zenodo.24714838](https://doi.org/10.5281/zenodo.24714838); no dataset DOI exists yet, and nothing in
the block should be read as promising one.

## 4. Keeping the copies honest

The canonical block lives here and in the hub `README.md`. Copies in sibling repositories carry a
`canonical:` link back to this file. Two checks exist:

```bash
# the hub README must still contain the block above, byte for byte
python scripts/sync_shared_description.py --check README.md

# in a sibling repository clone, point the same script at its README
python ../LaclauGPT/scripts/sync_shared_description.py --check README.md
```

`--write` replaces whatever sits between the markers, which is the only supported way to update a copy.

## 5. Local responsibilities are not part of the block

The block says what the project is. Each repository still has to say what *it* does, what it hands to whom,
and which document is canonical for that boundary. That is `docs/REPOSITORY_ROLES.md`, and each module README
keeps its own handoff section. A shared paragraph is not a substitute for a local contract, and a module that
repeats the hub's role table instead of stating its own handoff has not finished the job.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
