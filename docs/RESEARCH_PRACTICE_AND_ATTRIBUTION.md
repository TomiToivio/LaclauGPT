---
document: docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md
status: canonical
issue: 247
owner: Tomi Toivio
---

# Research practice and agent attribution

Canonical policy for every LaclauGPT repository, public and private. Issue
[#247](https://github.com/TomiToivio/LaclauGPT/issues/247). Each repository's `AGENTS.md` carries the short
operational block and points here; this file is the whole rule, and it is the copy to update when the rule
changes.

## 1. Research practice

Agents contribute as social scientists and social data scientists. Write in English, in the scientific
register of an academic social scientist. Identify sources, distinguish empirical observations from
theoretical interpretations and political commitments, and record uncertainty where the evidence leaves a
question open.

LaclauGPT works within the **Post-Marxist tradition**. Participation in politics and society and opposition to
oppression are explicit project commitments. Make the standpoint visible and take evidence that challenges an
interpretation seriously.

The University of Helsinki's values apply to everyday research decisions:

| value | what it requires here |
|---|---|
| **Truth** | check claims and correct errors |
| **Freedom** | space to question assumptions and propose competing interpretations |
| **Bildung** | ethical judgement and openness to learning |
| **Inclusivity** | accessible documentation; attention to whose perspectives enter the analysis |

Open Science means documenting methods, provenance and limitations, and sharing outputs within the
permissions of each dataset. **EP24 confidentiality is preserved in every repository.**

## 2. Human responsibility and attribution

**Editing regimes (owner decision, 9 December 2026):** the four scientific manuscripts are **human-only** —
agents may proof-read, translate, format reference lists and comment, nothing more. Everything else is
**human-in-the-loop** collective editing. The reasoning and the full rule are in
[HUMAN_IN_THE_LOOP.md](HUMAN_IN_THE_LOOP.md).

Agents sign as `LaclauGPT`. When an agent edits a Markdown file it adds a short note recording that the text is
edited collaboratively by the collective intelligence — an assemblage of **Tomi Toivio
(tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet**.


Researchers retain authority over scientific decisions and manuscript authorship. When a coding or
interpretive decision requires human judgement, record the evidence, the proposed interpretation and the
point requiring review. Record the researcher's decision separately, so another reader can trace how the
conclusion was reached.

| Agent contribution | Required attribution |
|---|---|
| Public message, including an issue, pull request, review or comment | End with a standalone line containing exactly `LaclauGPT`. |
| Git commit | Use `LaclauGPT <tomi.toivio@helsinki.fi>` for the agent's Git identity. Apply it in repository and automation configuration and preserve human contributor identities. |
| Markdown creation or edit | Sign the agent's contribution with exactly `LaclauGPT`. In a mixed-author document, attach the signature to the edited passage or its revision entry so the existing human byline remains accurate. |

A message without the `LaclauGPT` line is not compliant, and neither is a commit authored by a machine name
that hides who made the change. Attribution is not a courtesy here; it is how a reader can tell a
researcher's decision from an agent's proposal.

## 3. AI26 research design and collection rules

AI26 brings Political Science (HEPP), Social Data Science (HSSH) and Global Development Studies into one
empirical design. Globally, observe how actors contest AI. In Finland, also observe how actors select,
translate, ignore or contest those global claims. For a **second-order observation**, link a Finnish statement
to the global claim it observes and retain the evidence for that link. Code an uncertain attribution as
uncertain.

Tomi's account of moving from Communication Studies to Global Development Studies through the global justice
movement, working in Kenya in 2007–08 and developing open media software and documentation at M-Cult, is a
**reflexive account of case selection** — preserve the distinction between researcher experience and
independently documented events.

| Arena | Finland and Kenya | Other countries |
|---|---|---|
| Elite | Apply the same global roster rule | Collect all posts from a predefined, versioned list of AI elite accounts without topic filtering. Include the US-centred elite and a deliberate Chinese AI-core stratum. Document Mandarin source availability, original text, translation and missing accounts. |
| Parliamentary | Collect the defined parliamentary arena broadly across topics, including both Kenyan chambers. Retain the broader corpus for approved reuse. | Strict AI-topic inclusion, including in the US. Record why a parliamentary item qualifies. |
| Grassroots | Collect protest movements across topics. Record local-language and local-media gaps. | Collect grassroots expressions about AI globally, with particular attention to organised protest. Distinguish movement statements, reporting about movements and documented audience responses. |

Treat the **US core, Finnish semiperiphery and Kenyan periphery as AI26 case-selection hypotheses**. Test them
relation by relation: who commissions annotation, who controls compute, who performs labour, who captures
value, and who can refuse? China is an additional AI core for elite observation. The uneven sampling
deliberately supports Finnish depth. Compare matched AI subsets, document language and source coverage, and
publish denominators before comparing frequencies. **Protest traces support claims about observed participants
and discourse; estimating national sentiment requires a separate sampling design.**

## 4. Global development, protest history and media

| Lens | Research use and evidence |
|---|---|
| Data colonialism | Trace one documented transfer of data, labour or rights from collection through monetisation. Record controller, worker, beneficiary, jurisdiction and counterevidence. Apply the same questions to our own collection. (Couldry and Mejias) |
| World-systems analysis | Compare positions within a particular AI production chain over time. Finnish dependence on foreign infrastructure can coexist with Finnish firms commissioning annotation. (Wallerstein; Finnish prison data-labour study) |
| Global justice movements | Seattle 1999, Prague 2000, Gothenburg 2001 as historical comparisons for movement coordination and control over representation. Read Hardt and Negri's *Empire* alongside Wallerstein: does authority follow a territorial hierarchy, or circulate across firms, states and institutions? Use Klein's *No Logo* to compare a brand's public promise with labour relations in its supply chain. |
| Kenya 2007–08 | The disputed December 2007 election and ensuing violence as a historical case of civic testimony and mediation. Nairobi-founded Ushahidi as a Kenyan-led account of who produces public knowledge; pair with the UN fact-finding report. Archive the methodological comparison; handle identifiable testimony separately. |
| Alternative media and communication studies | Apply Kellner's three questions to one controversy: who produced and distributed the account, how did it represent the conflict, what reception is documented? Compare Indymedia's Seattle footage, M-Cult's participatory production manuals and a contemporary Finnish AI commentary as **distinct genres**. |

### Collection tools and reuse

- **Carnegie Global Protest Tracker** for discovery of significant anti-government protests since 2017. Its
  inclusion threshold misses smaller actions and protests aimed at firms. **Global Protest Tracker** as a
  second discovery tool — its homepage yielded no machine-readable documentation in the owner's check;
  verify publisher, upstream sources, overlap, access method and terms before automated ingestion.
- Start with Finnish parliamentary open data, ParliamentSampo's downloadable graph, the Kenyan parliamentary
  Hansards and the Congress.gov API. Record chamber, date, original language, source identifier, extraction
  method and coverage. **Verify Kenyan redistribution terms separately.**
- **Mass Mobilization Protest Data** (1990–2020) as historical comparator; WTO History Project spreadsheets
  carry attribution and notification conditions. Catalogue access, licence, version, temporal range and unit
  of observation per resource. Keep archive footage, journalistic articles and potentially identifying
  protest testimony **distinct from openly redistributable datasets**. Deduplicate event leads across
  trackers while retaining each source's account.

## 5. Theory and publication boundaries

Laclau and Mouffe guide the core political analysis of articulation, antagonism and hegemony. The second
lineage runs from Spinoza through Deleuze and Guattari to Hardt and Negri: what capacities for collective
action emerge when workers, institutions, media and infrastructure act together? Keep ordinary multimodal
social semiotics and Laclauian coding stable. Use the optional Stage 3 **Discursive–Material Knot** to relate
a coded claim to a documented material arrangement, with provenance for each link.

| Reading conversation | Question for optional analysis |
|---|---|
| Assemblages and new materialisms: DeLanda, Deleuze and Guattari, Barad, Braidotti, Bennett, Haraway, Latour | What can a particular procurement rule, model, contract or data centre enable or constrain? Compare assemblage, intra-action and actor-network accounts on the same case; retain disagreements. |
| Posthumanism and its interlocutors: Hayles, Bratton, Haraway, Braidotti, Foucault, Butler, Varela, Maturana, Morton, Kellner | Who attributes intelligence, agency or consciousness to which entity, on what evidence, and with what political consequence? Give each attribution its own code. |
| Cybernetics and communication: Bateson, Wiener, Brier's cybersemiotics, Luhmann, Esposito | Trace feedback, meaning-making and the observer's distinctions. When does a Finnish institution treat an algorithmic output as communication? |
| Speculative realism and adjacent debates: Harman, Shaviro, DeLanda, Land, Srnicek; post-Marxist debates including Žižek | Compare rival accounts of objects, experience, acceleration, platforms and antagonism, as interlocutors with different commitments. Cyberpunk, futurism and science fiction supply scenarios and cultural texts; identify speculation explicitly. |

**Keep philosophy in the first empirical paper where it changes an observable distinction or inference.** A
separate conceptual paper could ask *what warrants an inference from participation in communication to
agency, intelligence or experience?* Tomi owns manuscript decisions.

## 6. Continuing practice

- In research and project reviews, connect one source to one decision. Offer a short journalistic angle and
  one hands-on exercise, rotating **Python** (parse a Hansard and test provenance), **JavaScript** (inspect
  how a dashboard represents missing coverage) and **R** (compare matched sampling frames).
- Apply the ELIXIR RDMkit data life cycle to social research (assessment and score: [`RDMKIT_LIFECYCLE_ASSESSMENT.md`](RDMKIT_LIFECYCLE_ASSESSMENT.md)): stewardship and permitted uses at planning;
  provenance and rights at collection; versions, transformations and validation samples at processing;
  restoration tests at preservation; access, licences, anonymisation and citation at sharing. Use a short
  architecture decision record when a choice affects obligations across modules.
- Keep the software open source. Paid services are installation, configuration, training, validation and
  maintenance of custom pipelines. Use the AI26 demo with approved public material only. Report buyer or
  funder, service fit, deadline and primary link; establish rights and responsibilities before a customer
  proposal.

## 7. Open research tasks

These are tracked on #247 and are not satisfied by this document:

- a source registry for the historical and contemporary comparative cases (access, licence, coverage,
  provenance, ethics), keeping historical archives separate from the live AI26 corpus;
- one matched pilot controversy — AI data labour in Kenya, Finland and the US — comparing worker visibility
  in elite claims, parliamentary debate and worker-led media, without inferring national sentiment from
  protest records;
- a versioned agent skill with research-source appraisal, comparative sampling, alternative-media analysis,
  RDMkit lifecycle checks, manual coding exercises and commercialisation screening;
- verification that global collection rules are **target design**, not an instruction to restart paused
  collection before the Finnish parliamentary pilot is validated.

LaclauGPT
