# R3 — codebook revision proposal: three new sampling cues, one optional coding layer

**Status:** proposed, 2026-12-08; agent proposal for Tomi. Deliverable for phase **R3** of
[#224](https://github.com/TomiToivio/LaclauGPT/issues/224).

**This file changes no codebook.** `configs/studies/ai26.collection-codebook.yaml` (v4, Collection)
and every file in `LaclauGPT-Data-Analysis/codebooks/` are untouched. Steps 1–7 remain TOMI-LOCKED.
The proposal distinguishes throughout between **(a) retrieval cues**, which only decide what to
fetch, and **(b) coding fields**, which decide what a record may assert.

---

## 1. What exists today

The AI26 Collection codebook carries six `formation_sampling_cues`, each with `discovery_terms` and a
cautionary `note`: `accelerationism`, `existential-risk discourse`, `left-wing techno-optimism`,
`ai safety`, `ai critical`, `anti-ai and deployment resistance`; plus **21** `cross_cutting_facets`
— `corporate`, `institutional`, `policy_governance`, `open_source`, `open_weights`,
`labour_rights`, `creator_rights`, `national_security`, `geopolitical_competition`,
`AI_sovereignty`, `data_centres`, `energy`, `environment`, `surveillance`, `copyright`,
`democratic_control`, `public_interest_ai`, `anti_hype`, `compute_governance`, `military_use`,
`automated_decision_making`. The header already states the governing rule: *"formations are
provisional sensitising concepts, not fixed actor identities"*.

An important correction to a first reading of this file: the facet list is **already richer than
the cue list**, and it already contains `data_centres`, `energy`, `environment`,
`compute_governance`, `AI_sovereignty` and `geopolitical_competition`. The reframe's objects are
therefore partly present — as *attributes of records*, not as *retrieval cues*. That distinction is
the whole of §2 below.

Under the reframe, three gaps appear:

1. **The populist right is not a cue at all.** The current list is organised by *attitudes to AI*;
   the new object is a political formation that may hold any of those attitudes.
2. **No cue retrieves by political-economic vocabulary.** The facets can *label* a record about data
   centres or compute governance once it is in the corpus; no cue *finds* material by rent,
   ownership, dependency or valuation language. `ai critical` retrieves critique-of-AI, and
   `accelerationism` retrieves a programme for AI — neither retrieves the political economy of the
   AI industry.
3. **Data-colonial critique** is only half-covered by `ai critical`'s term `extraction`, which
   retrieves extraction-in-AI-ethics but not extraction-of-labour-and-land-for-AI; and no facet names
   dependency, land, water, consent or the supply chain.

## 2. Proposed retrieval cues (Collection; owner applies)

Same structure as the existing entries: `discovery_terms` + `note`. Terms are retrieval targets, not
labels; the note is the guard.

```yaml
  far-right populism and national-conservative mobilisation:
    discovery_terms: [nationalism, sovereignty, "our own people", elite betrayal, globalist, great replacement,
                      mass immigration, borders, national interest, anti-woke, family values,
                      kansallismielisyys, maahanmuuttokriittinen, kansallinen etu, isänmaallisuus,
                      eliitin petturi, "kansa vastaan eliitti"]
    note: >
      Retrieval for a political formation, not an ideology label. Do not infer membership from a
      single signifier: "national interest" is used across the party spectrum. Finnish terms are
      candidates only — a native-speaker check by the owner is required before they enter the live
      manifest, and the label must never be assigned from a source's identity.

  technofeudal cybercapitalism (political economy of AI):
    discovery_terms: [rent, rentier, cloud serfdom, enclosure, platform power, monopoly, compute,
                      infrastructure, dependency, "big tech", valuation, data centre investment,
                      energy demand, grid, chips, export controls, procurement, vuokra, riippuvuus,
                      datakeskus, sähköverkko, laskentakapasiteetti]
    note: >
      Retrieves material about the AI economy, not about AI attitudes. A hit here says the text
      discusses ownership, rent, infrastructure or dependency; it does not establish that a
      technofeudal relation exists. The economic claim is a hypothesis (see R2 §1.1), and the
      corpus can only show how it is articulated.

  data colonialism and decolonial critique of AI:
    discovery_terms: [data colonialism, extraction, "data mining", land, water, indigenous,
                      consent, "digital sovereignty", "data sovereignty", dependency, "global south",
                      supply chain, "data labour", annotators, content moderators,
                      datakolonialismi, alkuperäiskansat, digitaalinen suvereniteetti]
    note: >
      The three-part test (appropriation, asymmetry, value capture) decides whether a passage
      articulates a data-colonial relation; the retrieval terms do not. "Data sovereignty" is
      included because the same demand is used by states and by communities — record who claims it,
      never assume whose interest it serves.
```

**Why Finnish terms are marked.** The manifest already retrieves mostly English-language material,
and the new object is *Finnish* observation of a global field. Adding Finnish terms is a sampling
decision that changes language balance; it needs the owner's sign-off and a native check, not an
agent's guess. That is why they are proposals in a draft, not rows in a live manifest.

## 3. Proposed coding fields (Analysis; **not** in the TOMI-LOCKED steps)

These are candidate Stage 3 fields. They are deliberately few, and each carries an abstention path.

| Field | Values | Evidence required | Abstain when |
|---|---|---|---|
| `formation_claim` | one or more of the six existing formations, plus `far-right-populist`, `technofeudal`, `data-colonial` | quoted span + one-line gloss | the passage names a theme without a political project |
| `political_economy_claim` | `none` / `national-opportunity` / `security-dependency` / `extraction-critique` / `frontier-competition` / `sovereignty` | the span making the economic claim | the text mentions the economy only as background |
| `data_colonial_relation` | `absent` / `asserted` / `documented` | for `documented`, a span satisfying all three parts of the test | the passage criticises AI without naming a relation |
| `antagonist` | `state` / `eu` / `big-tech` / `national-elite` / `migrants` / `media` / `other` / `none` | the named or implied frontier | no frontier is drawn |
| `legitimation_frame` | `progress` / `convenience` / `participation` / `national-competitiveness` / `security` / `none` | the sentence that makes the extraction acceptable | the passage describes extraction without justifying it |
| `observation` (optional layer) | `first-order` / `second-order` / `not-applicable` | who is observing whom, in institutional text | the text is not institutional |

`legitimation_frame` was added after reading Mejias & Couldry (2024), whose "civilising mission" chapter names exactly the justificatory layer a discourse corpus holds in volume; without it the political-economy fields record the relation and miss what makes it sayable.

The `formation_claim` addition is the dangerous one and should be debated first: adding three
formations changes what the corpus is *for*. The alternative — keeping the six AI-attitude
formations and expressing the reframe only through `political_economy_claim` and `antagonist` — is
cheaper and less likely to produce a labelling contest. **Recommendation: adopt
`political_economy_claim` and `antagonist` first, and defer the three new formation labels to a
pilot.**

## 4. The optional Luhmannian layer

Two fields, institutional text only, never aggregated with formation coding:

| Field | Values | What it records |
|---|---|---|
| `system_code` | `power` / `law` / `security` / `economy` / `science` / `other` | the code through which the institution processes the item (who decides / is it legal / who threatens / does it compete / is it true) |
| `distinction` | free text from a closed list of pairs (`friend/enemy`, `us/them`, `security/opportunity`, `national/global`, `growth/extraction`, `legality/expediency`) | the distinction the utterance operates with |

Plus one corpus-level observation that is easy to forget and cheap to record: **`connectability`** —
did the item acquire an addressee, a decision, a budget line, or a follow-up? Recording only whether
a communication connected (not judging why) is what makes "non-connection is data" (R2 §1.2)
implementable. It is metadata about the corpus, not an interpretation of the text.

## 5. Validation before any full pass

1. **Pilot sample:** 60 parliamentary documents (committee statements, plenary speeches, ministry
   texts), stratified by party and period. Not a random sample from the corpus: the aim is to
   stress the fields, including the ones expected to abstain.
2. **Two coders** (Tomi plus one), independent, then a discussion round; report agreement per field
   with the measure named. Fields that cannot reach agreement are dropped, not patched.
3. **Falsification check:** for each field, write one sentence about what would count as evidence
   *against* its usefulness. If no such sentence exists, the field is decorative.

## 6. The data gap the reframe creates

The reframe asks the corpus to show **relations of extraction and dependency** — ownership, compute,
data, labour, energy (#224 §13). The current manifests collect discourse about those things, not
the things themselves. Two honest options:

- **Option 1 (recommended for December):** keep the corpus discursive; treat ownership/compute/energy
  as *context documented from public sources* (filings, procurement, permits) in a dated register,
  clearly marked as not part of the discourse corpus.
- **Option 2 (post-deadline):** add documentary source families (company filings, procurement
  registers, infrastructure permits) as a separate stratum with its own provenance and its own
  review. This is a study expansion and needs its own issue.

Mixing the two silently would be the worst outcome: a discourse corpus that appears to evidence
material relations it never collected.

## 7. What this does not do

- It does not add, rename or remove a formation in the live codebook; the three cues are drafts.
- It does not touch a TOMI-LOCKED step, prompt or interface.
- It does not add a Finnish term to the live manifest without the owner's check.
- It does not decide the `formation_claim` question in §3 — that is a decision for Tomi, and the
  recommendation is to defer the new labels.
- It does not validate any field; §5 exists because an unvalidated field is a wish.
