# Protocol: AI data labour pilot

Version 1, 9 December 2026. Pilot-local, not an AI26 protocol and not a manuscript method section.

## Question

**Is the labour behind AI visible in the claims made about it, and whose claims make it visible?**

This is a visibility question, not a sentiment question. It cannot be answered by counting mentions alone,
because a claim can name the labour without acknowledging the workers, or acknowledge the workers without
naming the labour.

## Unit of observation

**One claim about data or annotation labour.** Not one document, not one post, not one speech.

A document may contain several claims; a claim may span two sentences. Each claim carries its own evidence ID
and locator, so a document with three claims produces three records and one document record.

The unit is deliberately narrow because the alternative — coding documents — silently weights long documents
more heavily and makes cross-arena comparison meaningless.

## Inclusion

A claim is included if it does any of these:

1. **Names** the human work: annotation, labelling, data collection, moderation, content work, red-teaming,
   transcription, RLHF, "training data" where humans are implied.
2. **Implies** it through a labour relation: contractors, crowdworkers, "our partners", piece rates, clickwork.
3. **Locates** it geographically or institutionally in a way that only makes sense if the work is human
   (a prison programme, an outsourcing contract, a named facility).

## Exclusion, with the reason recorded

- Generic "AI jobs" claims that do not concern **data work** — employment effects of automation are a
  different question and must not be merged into this one.
- Claims about compute, energy or infrastructure with no human labour relation.
- Claims where the labour is only in the researcher's inference, not in the text.

Every exclusion is recorded with its reason, because a pile of exclusions is itself a finding about what the
corpus does not discuss.

## Arenas

| arena | what counts | what does not |
|---|---|---|
| **Elite** | claims by AI firms, their leadership, and the analysts and intellectuals who speak for the sector | a journalist describing the firm; a regulator describing the market |
| **Parliamentary** | claims made in a public role: speeches, committee records, official statements, government documents | a politician's personal social-media aside (record it as grassroots) |
| **Grassroots / worker-led** | accounts by the people doing the work, and organisations speaking with them | reporting *about* workers, unless the workers are quoted at length and the quotation carries the claim |

**The three-way distinction is mandatory:** a movement or worker statement, reporting *about* it, and a
documented audience response are different objects. Merging them is the commonest way a corpus manufactures a
consensus that was never claimed.

## The second-order observation rule

AI26 observes Finnish actors observing global claims. In this pilot:

> A Finnish statement about Kenyan annotation labour is **a Finnish statement about a global claim**. Record
> the statement, record the global claim it observes, and retain the evidence for that link separately.

An unevidenced link is not a link. If the Finnish speaker names no source, the record says so — "linked to no
identifiable global claim" is a result, not a gap to be filled.

## Denominators

**Published before any frequency comparison**, per arena and per country:

- number of claims included, by arena × country;
- number of documents searched to produce them;
- number of exclusions, by reason;
- language coverage per cell, with the gaps named.

A proportion without its base is a rhetorical move, and this pilot is about who gets to make claims, so the
base is part of the finding.

## Evidence and coding rules

- Every claim: evidence ID, locator, arena, country, language, speaker role, and the date.
- A claim about **absence** carries the search that produced the absence. "Absent" without a documented search
  is an assertion.
- Distinguish **observation** (what the text says) from **interpretation** (what the visibility pattern means).
  The interpretation cites observation IDs, never source text directly.
- Where two readings are plausible, record both. A code that cannot be contested cannot be audited.

## Ethics

- Identifiable testimony stays in separately governed storage and is never pooled with the pilot corpus.
- No national sentiment estimate from protest, media or parliamentary records.
- Kenyan redistribution terms must be settled before any ingestion; they are an open item in
  `docs/COMPARATIVE_SOURCE_REGISTRY.md`.
- A worker's published account is not a measurement of working conditions. It is an account, in its own genre.

## What would make the pilot fail

Recorded in advance so failure is detectable rather than reinterpreted:

1. The coding cannot return "labour not present" on a document that does not mention labour.
2. Finnish claims and global claims cannot be distinguished without the analyst's political judgement.
3. One country supplies almost all the claims, and the comparison is reported anyway.
4. The visibility code tracks rhetorical style rather than who is recognised as a worker.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
