# The EU parliamentary arena (#313)

Status: contract documentation. Nothing here activates a study, a gate or a prompt; it records the
vocabulary the modules already declare and points at the code that implements it.

## Why an arena and not a study

AI26 is the umbrella programme (#316, owner directive 2026-12-10) and EP24 is one of its cases. The
2024 European Parliament election corpus is not a fourth arena: its contributions are parliamentary
— politicians, parties, journalists, institutions acting in public roles — so it is sampled and coded
in the **parliamentary** arena. What EP24 needs and AI26 does not is a *wider frame* inside that
arena, and the contract gives the frame a name rather than a new arena id. The three-arena
vocabulary (`elite`, `parliamentary`, `grassroots`) is unchanged and stays the only set Collection,
Analysis and Visualization may use.

## The frame

| Dimension | AI26 as a whole | EU parliamentary arena |
|---|---|---|
| Topic | Finland: all politics; outside Finland: AI only | European election politics, permanently |
| Languages | fi, sv, en | all EP24 languages: en, fi, sv, fr, de, es, pl, pt, hu, bg, hr |
| Countries | global sampling | FI, SE, FR, DE, ES, PL, PT, HU, BG, HR |
| Arenas widened | — | parliamentary only; elite and grassroots keep AI26's limits |
| Permanence | study window | followed permanently, not per election cycle |

The theme set is fixed and permanent (owner decision 2026-12-11): campaign and campaigning;
economy and finance; far-right parties; voters and voting; politicians; climate, sustainability and
environmentalism; grievance politics; migration; security; democracy; EU institutions; European
Parliament; euroscepticism; EU integration; elections.

It is a **retrieval vocabulary**, not a coding scheme. A theme match is evidence that a text
mentions the terrain, never a claim about the actor — the arena contract's rule that a topic is
never inferred from an identity, platform or hashtag applies unchanged.

## Where it is implemented

| Surface | Artifact | What it declares |
|---|---|---|
| Collection | `LaclauGPT-Data-Collection/configs/studies/ai26.collection-codebook.yaml` (`arenas.parliamentary.eu_parliamentary_arena`, `language_priority`) | countries, languages, permanent theme set, scope-not-coverage note |
| Collection | `…/ai26.example.yaml` (same block) | keeps the reference study config and the codebook from drifting apart |
| Analysis | `LaclauGPT-Data-Analysis/config/stage0/ep24.eu-parliamentary.example.yaml` | Stage 0 policy: language allowlist, per-language theme synonyms, EU institution entities, offline glossary |
| Analysis | `…/src/laclaugpt_data_analysis/stage0/translate.py` | the offline glossary translator; original text never replaced, coverage recorded, no network |
| Umbrella | this document | the vocabulary above |

## Translation rule

Stage 0's translation step is an **offline glossary**, not machine translation: researcher-approved
terms are glossed on a separate comparison copy, unknown terms stay untranslated, and the recorded
`coverage` exposes that a gloss is partial. EP24 material must not leave the host, so a translation
call to a network service is exactly the rule this design avoids. `translation_mode: off` is the
contract default.

## Entity resolution in this arena

The EU arena is the first place the entity layer (#313) meets a corpus with cross-language party
names and institutional acronyms. Two rules from `docs/validation/ENTITY_LAYER.md` do the work here:

- a **party**, a **parliamentary group** and an **EP group** are three kinds and are never merged,
  however identical the acronym;
- an alias is authoritative only inside its declared scope and time window; a form that maps to two
  institutions stays `review_required` and is counted as a refusal, not resolved to a nearest label.

`tools/entity_resolution/cascade.py` implements the fixed order (identifier → reviewed alias →
public fact → candidate for review → refusal) with named abstention reasons, and
`schemas/codebook-entry.v2.schema.json` is what a scoped, language-tagged alias is written in. The
Stage 0 registry in the EP24 policy uses public institution names only; the private ontology
normalization is the runtime source and stays private.

## What this document does not do

- It does not add an arena id, change a definition, or alter the schema in
  `schemas/ai26_arena_v1.json`; `python scripts/verify_ai26_arena_contract.py` is unchanged and
  still requires exactly the three arenas.
- It does not activate anything: the Collection block declares scope (not coverage), and the
  Analysis policy is `enrich_only` (shadow mode).
- It does not reproduce EP24 content, counts or identifiers; only the mechanism is public.

Collaboratively edited by Tomi Toivio + LaclauGPT + Language + Internet.

LaclauGPT
