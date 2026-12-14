---
document: docs/glossary-sources/kress-van-leeuwen-multimodal-social-semiotics.md
status: review
issue: 371
rule: source registration and concept-to-field mapping for Stage 1; definitions stay in the locked review spec and the master glossary
---

# Kress and van Leeuwen — multimodal social semiotics source mapping

**Source registration for review under #371 (December scope: Multimodal Social Semiotics only).**
This page registers the core Kress and van Leeuwen works used by Stage 1 and maps their
concepts onto the **owner-locked December Stage 1 fields**
(`docs/CORE_STAGES_ONTOLOGY_REVIEW.md`, locked 2026-12-14 under #929/#948). Page and chapter
locators follow printed pagination of the cited editions. Finnish labels are working translations.
No interpretations of demands, equivalence, antagonism or hegemony are made here — those belong to
Stage 2 (Discourse Theory) by the same review spec.

## 1. Registered sources

Identifiers match `docs/ontology/inspection/current-stage1.yaml` `sources:` keys and the
public `sources/BIBLIOGRAPHY.md` conventions (metadata public; reading notes private).

| Key | Reference | Stable identifier |
| --- | --- | --- |
| `kress2010` | Kress, Gunther (2010). *Multimodality: A Social Semiotic Approach to Contemporary Communication*. Routledge. | ISBN 978-0-415-32061-0 |
| `kress_vanleeuwen2001` | Kress, Gunther and Theo van Leeuwen (2001). *Multimodal Discourse: The Modes and Media of Contemporary Communication*. Arnold. | ISBN 978-0-340-60877-7 |
| `vanleeuwen2005` | van Leeuwen, Theo (2005). *Introducing Social Semiotics*. Routledge. | ISBN 978-0-415-24944-7 |
| `kress_vanleeuwen2006` | Kress, Gunther and Theo van Leeuwen (2006). *Reading Images: The Grammar of Visual Design*, 2nd ed. Routledge. | ISBN 978-0-415-31915-7 |

Supporting glossary sources already registered elsewhere (not re-registered here): Wong (2019),
Taylor (2003), Heiskala (2021), Martin and Ringham (2000).

## 2. Concept-to-field mapping

The locked December Stage 1 JSON shape is:
`analysis`, `representation`, `interaction`, `composition`, `language`, `intermodal_relations`,
`narrative_affect`, `actors_signifiers`, `limitations`. Each concept below maps to the existing
descriptive fields. A "—" source slot means the concept is carried by the review spec itself and
needs no further textbook locator for December.

| Concept | Source and locator | Mapped Stage 1 field | Coding guidance |
| --- | --- | --- | --- |
| Representational meaning: participants and actions | Kress & van Leeuwen 2006, chs. 2–3 | `representation` | Name who/what is depicted and the action or relation shown; do not infer motives or states. |
| Conceptual representation (classification, analytical, symbolic) | Kress & van Leeuwen 2006, ch. 3; Wong 2019, §§2.3.2, 3.4.2 | `representation` | Use part–whole or symbolic-attribute readings only where depicted structure supports them. |
| Interaction: gaze, shot distance, angle | Kress & van Leeuwen 2006, ch. 4 | `interaction` | Observable gaze, distance and angle only; never infer viewer effects or audience response. |
| Composition: salience, framing, layout, contrast, visual hierarchy | van Leeuwen 2005, ch. 10, pp. 198–218; Wong 2019, §2.3.1 | `composition` | Record what is made salient/framed where visible; a text-only item leaves these unassessed. |
| Information value (given/new, ideal/real) | van Leeuwen 2005, ch. 10 | `composition` | State the arrangement only when layout is observable; do not force a given/new reading. |
| Speech and writing | Kress & van Leeuwen 2006, chs. 5–6; Kress 2010, chs. 4–5 | `language` | Preserve original wording, quote consequential phrases, attribute claims explicitly. |
| Relations across modes | Kress & van Leeuwen 2001, chs. 1–5; Kress 2010, chs. 4–5 | `intermodal_relations` | Say whether modes reinforce, complement or contradict; co-presence alone is not a relation. |
| Narrative sequence | Kress & van Leeuwen 2006, chs. 2, 6; Taylor 2003 | `narrative_affect` | Anchor sequence to source units and timestamps; distinguish editorial order from event chronology. |
| Displayed affect | van Leeuwen 2005, ch. 9; Kress & van Leeuwen 2006, ch. 2 | `narrative_affect` | Describe observable displayed cues; never attribute inner emotional states. |
| Salient signs and represented actors/groups | Kress & van Leeuwen 2006, chs. 2, 6 | `actors_signifiers` | Name depicted actors/groups and salient words/symbols; no Laclaudian roles yet. |
| Mode, medium, semiotic resource, affordance, design, production, distribution | Kress 2010, chs. 1, 4–5; Kress & van Leeuwen 2001, chs. 1–5; van Leeuwen 2005, ch. 1 | (terminology; feeds all fields) | Coding: name modes and medium separately; never equate file format with mode. |
| Reality/modality (naturalistic coding orientation) | van Leeuwen 2005, ch. 8, pp. 160–178; Kress & van Leeuwen 2006, ch. 5 | `limitations` / evidence note | Record the coding orientation only where the material warrants it; out of the December minimum otherwise. |
| Rhythm, accent, information linking, dialogue | van Leeuwen 2005, chs. 9, 11–12 | evidence / `analysis` | Optional, supported material only; not required to describe a text-only post. |
| Genre, style | van Leeuwen 2005, chs. 6–7 | `analysis` (contextual note) | Describe only when inferable from the supplied material; historical genre claims need their own evidence. |

## 3. Explicit gaps

1. **Text-only items** leave `interaction` (gaze/angle), `composition` (visual hierarchy) and
   `intermodal_relations` unassessed. The locked spec says exactly this: a text-only item leaves
   gaze and framing unassessed. These are recorded as empty lists, not missing errors.
2. **Video/audio baseline:** the December minimum is one-second keyframes plus Whisper transcription;
   it is a baseline, not evidence of full visual coverage. Richer historical descriptions are
   preserved, not replaced.
3. **Inner states and audience effects** are out of Stage 1. A close-up can establish distance; it
   cannot establish sympathy. No concept in the mapping licenses that inference.
4. **Interpretation of demands, equivalence, antagonism and hegemony is deferred** to Stage 2
   (Discourse Theory). Nothing in this mapping assigns a discursive role.
5. **Reality/modality (K&vL ch. 5) and rhythm/dialogue (van Leeuwen chs. 9, 11–12)** are registered
   but not required for the December minimum; they stay available for material that supports them.
6. **No full synthesis or new external ontology import** is needed for December; the four registered
   sources cover the minimum. RDF/graph projection remains out of scope here.

## 4. Scoped review of necessary changes

- **No pipeline change is required** to adopt this mapping: it targets the existing locked Stage 1
  fields and the existing glossary (`stage1_semiotic_glossary_v1.yaml`) already carries the same
  source locators (Kress 2010, K&vL 2001/2006, van Leeuwen 2005, Wong 2019).
- **No change to prompts or codebooks** is proposed; the December-core-v1 prompt (locked) already
  enumerates the same field names.
- The only artifact-level change requested by this issue is **registration**: this mapping page, its
  `GLOSSARY.md` index line, and — if Tomi approves at review — the four source keys in
  `current-stage1.yaml` verify against this page (they already exist there; no edit needed).
- **Open questions for Tomi:** (a) confirm the `reality_modality` term stays optional for December;
   (b) confirm no new glossary entry beyond the four registered works is wanted now;
   (c) whether this page should also cover Kress 2010 chs. 3 and 7–8 (`rhetor`, `interest`,
   `transduction`) as full Stage-1 mappings or keep them optional background.

## 5. Evidence and privacy

- All locators are printed-pagination chapter/page references from the four works; no PDFs, full
  text, or private annotations are placed in this repository.
- This page is public research output (source registration + mapping); reading notes stay private
  per `sources/README.md` ("metadata public, reading private").