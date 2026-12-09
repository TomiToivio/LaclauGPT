# Pilot: AI data labour in Kenya, Finland and the US

Issue [#255](https://github.com/TomiToivio/LaclauGPT/issues/255), child of [#247](https://github.com/TomiToivio/LaclauGPT/issues/247).

## Status

**Bounded pilot, starting. Not part of the first paper.** Owner decision, 9 December 2026: this may support a
later manuscript, not the AI26 project plan, and there is no deadline. Nothing here is evidence for Paper 1.

## Isolation — how this cannot interfere with AI26

This matters more than the pilot itself, so it is stated first and in operational terms.

| guarantee | how |
|---|---|
| **No writes to the live corpus** | The pilot has its own `project_id` (`pilot-datalabour`) and its own data root. A `project_id` is never inferred, so a pilot record cannot be written under `ai26` even by accident |
| **No collection is started** | There is no collector configuration here and no study entry in `LaclauGPT-Data-Collection/configs/studies/`. Enabling one is a separate, reviewed decision |
| **No schedule** | No cron, no systemd timer, no queue registration. Nothing in this directory runs on a clock |
| **No codebook change** | The coding scheme is a **pilot-local proposal** in this directory. It is not the AI26 codebook and does not enter `codebooks/` |
| **No shared state** | The pilot does not write to the AI26 MongoDB database, the Redis coordination namespace, or the Analysis lease tables |
| **No manuscript edit** | Nothing here touches a TOMI-LOCKED manuscript |

The rule from the comparative source registry stands unchanged: global collection rules are target design
until the Finnish parliamentary pilot is validated.

## What exists so far

| file | what it is |
|---|---|
| `PROTOCOL.md` | unit of observation, inclusion and exclusion, arena rules, denominators, evidence and ethics |
| `coding-scheme.yaml` | the visibility and role codes, as a pilot-local proposal with evidence requirements |
| `worked-example.md` | three synthetic claims coded end to end, to show the scheme is actually codable |

## What is deliberately not here yet

The four decisions in #255 — window and size per arena, Kenya's parliamentary source, whether Swahili is
included, and whether the elite roster is the AI26 list or a pilot-specific one. Until they are made, no corpus
is assembled and no claim is coded from real material.

## Why the design comes before the data

The pilot's question is *whose claims make annotation labour visible*, and the project's normative commitment
makes that a question where a careless design finds exactly what it expects. Building the coding scheme first,
and testing it on synthetic claims where the right answer is known, is the cheapest way to find out whether
the coding can return "not present".

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
