---
document: docs/COMPARATIVE_SOURCE_REGISTRY.md
status: living
issue: 247
owner: Tomi Toivio
---

# Comparative source registry

Discovery register for the historical and contemporary comparative cases named in [#247](https://github.com/TomiToivio/LaclauGPT/issues/247). It records, per source: what the unit of observation is, how it is accessed, what the licence actually permits, what coverage it has, what provenance must be retained, and what ethics applies.

**Three rules this register exists to enforce.**

1. **Historical archives stay separate from the live AI26 corpus.** A 2001 Indymedia logbook and a 2026 Bluesky post are different kinds of object; mixing them in one table makes a historical comparison look like a time series.
2. **A discovery tool is not a dataset.** Protest trackers offer leads. They do not estimate national sentiment, and they do not substitute for a sampling design.
3. **The global collection rules are target design.** Nothing here authorises restarting paused collection before the Finnish parliamentary pilot is validated.

## Verification, 9 December 2026

Method: `curl -L` with a browser user agent from NooPunk; DOIs checked against the Crossref and DataCite APIs rather than publisher pages, because publisher pages answer 403 to a command-line client.

| result | count |
|---|---|
| 200 | 31 links |
| 202 (Dataverse DOI resolution) | 1 |
| 403 to curl, DOI verified via Crossref | 4 |
| 403 to curl (Helsinki research portal) | 5 |
| 503 (kulttuurivihkot.fi) | 1 |
| **no DNS resolution** | 1 — `cybersemiotics.com` |

## Registry

`—` means not verified here; it is a task at import, not a claim that the field is empty.

### Parliamentary and official records

| Source | Unit | Access | Licence | Coverage | Ethics / separation |
|---|---|---|---|---|---|
| Finnish parliamentary open data | Plenary and committee documents, speeches | Open API, avoindata.eduskunta.fi | — verify at import | Current legislature | Live corpus. Retain document ID and speaker URI |
| ParliamentSampo graph | Linked-data persons, speeches, votes | Zenodo download | — verify (dataset terms separate from the paper, which is CC-BY 4.0) | Finnish parliament, historical | Reference graph, not evidence: joins must be recorded as joins |
| Kenyan parliamentary Hansards | Debate records, two chambers | parliament.go.ke | **verify redistribution separately** — this is the one to settle before any ingestion | — | Live corpus; record chamber, date, original language |
| Congress.gov API | Bills, members, votes | API key | US public domain, verify per record type | 1973– | Live corpus; strict AI-topic inclusion, record why an item qualifies |

### Protest discovery

| Source | Unit | Access | Licence | Coverage | Ethics / separation |
|---|---|---|---|---|---|
| Carnegie Global Protest Tracker | Significant anti-government protest events | Web, curated | — verify | 2017– | **Discovery only.** Inclusion threshold misses smaller actions and firm-directed protests |
| Global Protest Tracker (globalprotesttracker.com) | Protest events | Web | — verify publisher, upstream sources, overlap, access, terms | — | Discovery only; the homepage yielded no machine-readable documentation in the owner's check |
| Mass Mobilization Protest Data | Protest events with participant demands | Harvard Dataverse, DOI 10.7910/DVN/HTTWYL | **CC0 1.0** (verified, DataCite) | 1990–2020 | Historical comparator, kept separate from live corpus |

### Historical archives

| Source | Unit | Access | Licence | Coverage | Ethics / separation |
|---|---|---|---|---|---|
| WTO History Project | Event records, downloadable spreadsheets | depts.washington.edu | Attribution and notification conditions | Seattle 1999 | **Historical archive.** Attribution condition is a real obligation, not a courtesy |
| Indymedia Seattle archive | Footage, logbooks, participant accounts | labor.washington.edu mirror | — verify per item | Nov–Dec 1999 | Historical archive; audiovisual genre distinct from a dataset |
| Ushahidi documentation | Platform history and method | docs.ushahidi.com | — verify | 2008– | Methodological comparison, not evidence about the violence |
| OHCHR Kenya fact-finding report | Official account of the 2007–08 violence | UN publication | UN terms | 2007–08 | **Identifiable testimony handled separately** from any redistribution |
| M-Cult open-media workshops and manual | Production manuals, workshop records | m-cult.org | — verify | 2000s | Primary material for alternative-media history |
| Finnish FLOSS Manuals | Finnish-language documentation | GitHub (TomiToivio) | Open documentation licence, verify | — | Reference corpus for participatory production |

### AI incident and harm databases

| Source | Unit | Access | Licence | Coverage | Ethics / separation |
|---|---|---|---|---|---|
| AI Incident Database (AIID), Responsible AI Collaborative — [incidentdatabase.ai](https://incidentdatabase.ai/) | A curated **incident**: one harm event, clustering one or more linked news reports, with date, title, involved entities, taxonomies (e.g. CSETv1) and named submitters and editors | Web, with per-incident citation pages (`/cite/<id>/` returns 200). Bulk: weekly MongoDB snapshot as `backup-YYYYMMDDhhmmss.tar.bz2` listed on `/research/snapshots` in a public Cloudflare R2 bucket — **291 files, earliest 2021-03-29, latest 2026-12-07 at 166,185,273 bytes** (HEAD 200; not downloaded here). A GraphQL endpoint exists at `/api/graphql` but **refuses an ordinary client**: `{"error":"Forbidden - Invalid origin","message":"API access is restricted to authorized domains"}` | **Code: Apache-2.0** (`LICENSE.txt`, Responsible AI Collaborative, Inc.). **The licence of the incident records themselves is not stated** on the About or Snapshots pages checked — verify before redistributing anything beyond metadata and links. The linked news articles belong to their publishers | Continuously updated; weekly snapshots since March 2021 | **A curated catalogue of harm, not a sample of discourse.** Incidents are editor-selected and journalist-reported, so a count is not a prevalence and an absent incident is not an absence of harm. Store incident metadata, entities and links, never scraped article text. A Finnish subset is a hand-built filter: record the query, the inclusion decision per incident and the snapshot date |

The access line above was verified on 9 December 2026 by reading the site's own pages and by a `HEAD` on the
newest snapshot; the API refusal is quoted as returned. Nothing was downloaded: the snapshot is ~158 MB of
MongoDB BSON and decoding it is an import task, not a reading task.

### The data-labour pilot (candidate contextual sources)

| Source | What it establishes | Citation and licence |
|---|---|---|
| Newlands, *Lifting the curtain: Strategic visibility of human labour in AI-as-a-Service* | How labour is made visible or invisible in AI service branding — the analytical frame for the pilot | *Big Data & Society* 8(1), 2021. DOI 10.1177/20539517211016026. **CC-BY 4.0** (Crossref) |
| Finnish Prison and Probation Service research partnership | A documented Finnish case of prisoners performing annotation labour | Official press release; verify terms |
| Kauhanen & Rouvinen, *Assessing early labour market effects of generative AI: evidence from population data* | Finnish population-data evidence on labour-market effects — not about annotation labour, and must not be cited as if it were | *Applied Economics Letters*, 2025. DOI 10.1080/13504851.2025.2513973. **CC-BY 4.0** (Crossref) |
| Couldry & Mejias, *Data Colonialism* | The transfer of data, labour and rights this project must also apply to its own collection | *Television & New Media* 20(4), 2018. DOI 10.1177/1527476418796632. **Text-and-data-mining licence only** — cite, do not redistribute |

## Ethics rules that follow from the sources, not from taste

- **Identifiable testimony is not data.** The Kenya 2007–08 material includes accounts by identifiable people; archive the methodological comparison and keep the testimony in a separately governed store.
- **A protest record documents participants, not a population.** No national sentiment estimate may be derived from trackers, and any comparison must publish denominators before frequencies.
- **Archive footage, journalism and redistributable datasets are three different licence regimes.** They may be compared; they may not be pooled into one table without losing the distinction.
- **Our own collection is in scope for the data-colonialism questions.** The same questions asked of a platform apply to AI26: who controls the data, who performs the labour, who benefits, who may refuse.

## Known defects in the issue's link list

| Link | Status | Consequence |
|---|---|---|
| `http://cybersemiotics.com/` | **No DNS resolution** | The reference is dead as written; cite Brier's published work instead |
| `kulttuurivihkot.fi` AI article | 503 at check | Could not verify; may be a bot block or an outage |
| `researchportal.helsinki.fi` records (5) | 403 to curl | Bot wall; the records exist and resolve in a browser, but their metadata was not verified from here |

## What this registry does not do

It does not ingest anything, and it does not claim the licences of the sources that could not be reached. Where a licence is recorded it was verified against Crossref, DataCite or the publisher's own statement; where it is `—`, the import task owns it. **A guessed licence in a register used to decide what may be published is worse than a blank.**

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
