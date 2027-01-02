# AC/DT methodology, repository roles and data stewardship

LaclauGPT is an open-source AC/DT (Anarcho-Computational/Discourse-Theoretical) pipeline for collecting, analysing and visualising research data. [Tomi Toivio](https://orcid.org/0000-0002-1335-0478) originally created the software in [HEPP at the University of Helsinki](https://www.helsinki.fi/en/conferences/emotions-populism-and-polarised-politics-media-and-culture) for the EP24 study. Software authorship is distinct from collective research design and publication authorship.

## Methodological basis

[Palonen et al. (2026), Studying the 2024 European Elections through Short Videos: An AC/DT Approach](https://doi.org/10.20901/an.23.06), pp. 168–171, describes an interpretive practice informed by Feyerabend: choose and revise methods in relation to material and questions. Curated-feed observations, fieldnotes, computational multimodal annotations and researcher interpretations have distinct evidential status. Preserve source, selection context, evidence spans, model/prompt/codebook versions, uncertainty and human review. The publication credits researchers from CO3, PLEDGE, MORES and ENDURE; do not imply that every project funded software development. See [the open article](https://hrcak.srce.hr/352155).

The full text of the shared description, what each sentence does *not* licence, and the credit rules are in [the shared project description](PROJECT_DESCRIPTION.md). This page is the one-page entry point; that file is the canonical wording, and the READMEs mirror it.

## Responsibilities

The normative inventory — role, responsibility, handoff and canonical document per repository, including the supporting and archival ones — is [repository roles](REPOSITORY_ROLES.md). The summary below is a reading aid, not a second inventory.

| Owner | Deliverable and handoff |
|---|---|
| Umbrella | Scientific methods, public-safe versioned codebooks, prompts, ontology/schema examples, provenance standards, dataset release coordination and stewardship; implementation remains in owning modules. |
| Private workspace | Restricted literature, approved private data and settings, backup and distribution records; credentials in approved secret storage. Private Git is not automatic storage authorization. |
| Collection | Selection context, source identity, acquisition provenance, normalization and quality checks; canonical records to Analysis. |
| Analysis | Evidence-linked multimodal descriptions and discourse interpretations; preserve identity, versioned prompts/codebooks/schema, uncertainty and review state for Visualization. |
| Visualization | Research views and review interfaces; report input release and exposed fields; public demo only from approved synthetic or disclosure-reviewed material. |
| Historical EP24 tooling | Preserve reproducibility and historical provenance; not a new active pipeline. |

## Data life cycle

Adapt [ELIXIR RDMkit](https://rdmkit.elixir-europe.org/data_life_cycle). Assign accountable people in the project DMP, not merely software modules. The stage-by-stage boundary — what may be public, what stays in controlled storage, and what each stage must record — is [the research-data lifecycle](DATA_LIFECYCLE.md); the table below is the ownership view of the same stages.

| Stage | Responsible role | Required output |
|---|---|---|
| Plan | Research lead and steward | Purpose, sampling, lawful basis/permissions, roles, storage, access and retention in DMP |
| Collect | Collection operator | Source/time/context, selection and provenance manifest |
| Process | Collection and Analysis | Versioned transformations, exclusions, cleaning and quality checks |
| Analyse | Researcher and Analysis | Evidence-linked interpretations, model/prompt/schema/codebook versions and separate human decisions |
| Preserve | Steward | Approved backup destination, restore test, retention/deletion record |
| Share | Steward and accountable release authority | Approved private extract or separately reviewed public package; distribution record |
| Reuse | Steward and recipient | Version, citation, codebook, access/licence and sampling limitations |

EP24: only project-approved institutional storage and distributions; keep off public hosts. Verify consortium terms, University requirements, Finnish/EU law, CSC terms and funder requirements before selecting destinations. Zenodo dataset deposit requires explicit approval, defined subset, rights, disclosure/anonymisation review, metadata, licence and release decision. Software DOI is not a dataset DOI.

AI26: unofficial research project; restrict source records and research outputs in authorized private storage. Demo uses synthetic or separately reviewed anonymised material only. Review searchable quotes, captions, media, links, small cells, joins and downloads; pseudonymisation is not anonymisation. No official dataset deposit implied. Follow [publication policy](DATA_PUBLICATION_POLICY.md), [runtime rules](RUNTIME_DATA.md), [UH storage guidance](https://www.helsinki.fi/fi/tutkimus/palvelut-tutkijoille/datatuki/tutkimusaineistojen-sailyttamisen-palvelut), [CSC](https://csc.fi/), [Research Council of Finland](https://www.aka.fi/), [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) and [Finnish Data Protection Act](https://www.finlex.fi/fi/lainsaadanto/2018/1050). Record project-specific decisions privately.

## Existing public examples and verification

The full index — every public example, the upstream specification it follows, and the trace through one synthetic record — is [public examples and schemas](SCHEMA_EXAMPLES.md). Quick pointers:

- [Codebooks](../codebooks/README.md), [canonical record contract](CANONICAL_DATA_CONTRACT.md), [MongoDB example schema](../schemas/mongodb_source_record_v1.json) ([MongoDB docs](https://www.mongodb.com/docs/)).
- [RDF profile](../schemas/laclaugpt-rdf-profile.ttl), [SHACL](../schemas/laclaugpt-rdf.shacl.ttl), [synthetic Turtle example](../fixtures/interoperability/rdf_profile_example.ttl) ([RDF docs](https://www.w3.org/RDF/)).
- [Graph schema](DISCOURSE_GRAPH_SCHEMA.md) ([FalkorDB docs](https://docs.falkordb.com/)); [AC/DT result JSON schema](../schemas/acdt_result.v1.schema.json) ([Pydantic docs](https://docs.pydantic.dev/)). JSON schema is an interchange contract, not evidence that a Python model implements it.
- [Synthetic cross-module fixture](../fixtures/cross_module/README.md): run `python scripts/verify_cross_module_fixture.py` in the umbrella checkout and `python tools/verify_contracts.py` in each active module. Confirm stable source identity, annotation provenance and provisional review status reach the generic view. Backend and rendered demo verification are separate gates; never report them passed based only on documentation.

## Open writing and reference maintenance

[Author-led open writing and publication](OPEN_WRITING_AND_PUBLICATION.md) states who writes, how agents propose changes, and how venues and preprints are decided; [the publication plan](PUBLICATION_PLAN.md) lists the four manuscripts. In short: Tomi alone edits the manuscripts; agents propose evidence-linked revisions separately through issues and `research/drafts/`; a venue or preprint is considered only after author, coauthor, rights and venue checks, and no submission is automatic. [The public bibliography](../sources/BIBLIOGRAPHY.md) contains only verified bibliographic metadata and stable links; the private literature index stays authoritative, and no private summary or competing comprehensive index is recreated in public.

Public methods site: https://tomitoivio.github.io/LaclauGPT/ ; demo: https://laclaugpt.site/ . Public demo must display actual dataset scope and release, not infer scope from the project plan.

LaclauGPT


**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.
