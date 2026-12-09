# Worked example — three synthetic claims coded end to end

Everything below is **invented**. No real person, firm or statement is quoted. The purpose is to show that the
scheme is codable, and — more importantly — that it can return *labour not present* and *link not evidenced*,
which are the two results a normative project finds hardest to record.

## Claim S1 — visibility: `named_worker`, role: `worker_subject`

> "I label about two thousand images a day. The rate is set by the broker, not by me, and when a batch is rejected I am not paid for it." (fictional contractor, 2026)

| field | value |
|---|---|
| arena | grassroots_worker_led |
| country | KE |
| language | en |
| speaker_role | worker |
| genre_note | statement |
| visibility | `named_worker` — a first-person account |
| role | `worker_subject` — acts, and also negotiates ("not by me") |
| frontier | **true** — worker / broker is quotable from the same claim |
| observes_global_claim | present=false |

**Interpretation (cites S1):** the claim places the worker as a subject and names the relation that sets the
rate. It establishes an account, not a working condition.

## Claim S2 — visibility: `named_relation`, role: `supplier`

> "Our network of vetted partners in East Africa delivers high-quality annotation at scale." (fictional firm statement, 2026)

| field | value |
|---|---|
| arena | elite |
| country | US |
| speaker_role | firm_leadership |
| visibility | `named_relation` — a category of people ("partners"), no individual |
| role | `supplier` — the workers appear as a firm |
| frontier | **false** — the claim names no opposing side |
| observes_global_claim | present=false |

**Interpretation (cites S2):** the same labour appears as a supply relation rather than as work. Compared with
S1, the difference is not what is described but who is placed as the actor — which is the pilot's variable.

## Claim S3 — visibility: `absent`, and a link that is not evidenced

> "Finland must invest in AI to stay competitive." (fictional parliamentary speech, 2026)

| field | value |
|---|---|
| arena | parliamentary |
| country | FI |
| speaker_role | politician |
| visibility | `absent` — no reference to data work |
| role | `not_applicable` |
| frontier | **true** — Finland / competitors |
| observes_global_claim | present=**true**, link_evidenced=**false** |

**Interpretation (cites S3):** this is the case the protocol exists for. The claim clearly observes a global
competitiveness discourse, but it names no source, so the link is recorded as **not evidenced** rather than
supplied by the analyst from background knowledge. Supplying it would be the most defensible-looking error in
the whole pilot.

## What the example demonstrates

1. **`absent` is a real code**, not a failure of coding.
2. **A second-order link can be present and unevidenced** — the distinction the protocol requires and that a
   careless design collapses.
3. **The same labour can be coded twice with opposite roles** (S1 vs S2) without either being wrong.
4. **Frontier is independent of visibility**: S3 has a frontier and no labour; S2 has labour and no frontier.

## Denominators for this example

| arena | claims | documents | exclusions |
|---|---|---|---|
| elite | 1 | 1 | 0 |
| parliamentary | 1 | 1 | 0 |
| grassroots_worker_led | 1 | 1 | 0 |

Published here on purpose: three claims across three arenas is a demonstration, not a finding, and stating the
base is what stops it being read as one.

LaclauGPT

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet. Human participants retain agency, editorial authority and responsibility.
AI-assisted contributions are attributed to LaclauGPT.
