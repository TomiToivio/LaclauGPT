---
document: docs/glossary-sources/taylor-2003-multimodal-transcription.md
status: source_material
issue: 228
owner: Tomi Toivio
rule: this is not an ontology entry and adds no term to docs/GLOSSARY.md
---

# Source glossary: Taylor, *Multimodal Transcription* (2003)

Raw vocabulary from a source the owner supplied for the Phase 1 multimodality ontology (#228).

**Read this first.** `docs/GLOSSARY.md` is empty by design: *"Tomi writes the first one."* Nothing here is an
ontology entry, no id is assigned, and nothing may be copied into the glossary without the owner's decision in
the term-by-term workflow (`docs/ONTOLOGY_WORKFLOW.md`, steps 1–2). This file exists so that the terms are
available for that conversation with their definitions and locators attached.

## The source

Christopher J. Taylor, "Multimodal Transcription in the Analysis, Translation and Subtitling of Italian
Films." *The Translator* 9, no. 2 (2003): 191–205. ISSN 1355-6509; DOI
[10.1080/13556509.2003.10799153](https://doi.org/10.1080/13556509.2003.10799153). Taylor was at SSLMIT,
University of Trieste.

The supplied PDF has 16 pages and 5,841 extracted words; the article's printed pagination is pp. 191–205
(SHA-256 `b72cbd7778eeea92d1bb572594bb99bcf276213926f8ab3af5e0f7ce399d7c16`). I read the full article and
inspected the transcription figures; this is not a summary of Taylor's other work or of Thibault's
original chapter.

**Locator note.** Printed page numbers are used. The PDF page is the printed page − 189 (printed p. 191 is
PDF p. 2).

## What the article does

Taylor adapts Paul Thibault's **multimodal transcription** method to the practical problem of subtitling
Italian film and television into English (with German, French and Spanish also mentioned). The method breaks
an audiovisual text into **frames**, **shots** and **phases**, arranges the frames in sequence, and describes
each unit in columns: camera position and perspective, gaze, distance, visual salience, visual collocation,
colour, coding orientation, kinesic action, soundtrack, and — in Taylor's adaptation — subtitles. The point is
not to produce a beautiful transcript but to make visible how much of the meaning is carried by resources
other than dialogue, so that a subtitler can justify condensation, deletion or rephrasing.

Taylor's theoretical basis is functional-systemic (Thibault's metafunctional interpretation, Halliday,
Gregory's phasal analysis) plus Kress and van Leeuwen's visual grammar. He explicitly treats the film as a
**multimodal text** whose meaning potential "far transcends the spoken dialogue" (p. 194).

The article has three worked examples:

- *La vita è bella* (Benigni): the concentration-camp scene in which Guido pretends to interpret the German
  officer's rules as a game. The scene is broken into 156 one-second frames, 29 shots and 3 main phases
  (p. 195). Taylor uses it to show **spotting** — where subtitles enter and leave — and to argue that the
  interpreter's timing, pauses, tone and kinesic performance are part of the meaning (pp. 195–197).
- *Un posto al sole* (Rai soap opera): a family row. Taylor shows how gesture, posture, gaze and shot changes
  carry interpersonal meaning, and how the transcription supports **maximum** versus **minimum** subtitle
  versions (pp. 197–203).
- *The Flintstones* (American cartoon): used in a small experiment at Trieste with two groups of 50
  students, one with and one without competence in English. Both groups preferred the **minimum** version;
  95% of the English-knowing group and 74% of the non-English group chose it. Taylor concludes that the
  distraction of the maximum titles outweighed their extra information, and that viewers often gleaned
  meaning from the contextualisation created by other semiotic modalities (pp. 203–204).

Taylor is candid about the limits: the method is time-consuming, "not commercially viable on a cost-benefit
basis", and most useful as a teaching instrument for sensitising translators to multimodal meaning (p. 191).
He also reports work on a relational database that would tag film material by semiotic modality (p. 204) —
a prototype idea, not a data model.

## Why it matters for #228

Most of the Phase 1 sources supplied so far are about **static** text–image relations. Taylor is the clearest
source for **time-based** multimodality: it gives units (frame, shot, phase), a column schema, and an explicit
argument that a transcript of the words alone is not a transcript of the text. That is directly relevant to
Stage 1 video material and to any AI26/FI27 record that contains moving image.

It is also a warning against importing a static-image ontology into video unchanged. Taylor's units are
film-specific; his descriptors assume a camera, a soundtrack and a fiction/non-fiction screen genre. They do
not cover platform affordances (captions, stickers, filters, duets, stitches, UI overlays), and his
"relational database" is a 2003 research prototype, not a schema to copy.

## Vocabulary

Finnish labels are **proposed working translations**, not approved terms. Definitions are paraphrases of
Taylor's usage; the page is the locator for the paraphrase and the surrounding argument.

### Transcription units and method

| English · Finnish working label | Definition, as the source uses it | Page | Candidate use in Phase 1 | Risk if adopted |
|---|---|---|---|---|
| **Multimodal transcription** · multimodaalinen transkriptio | A method of breaking an audiovisual text into frames, shots and phases and describing, in parallel columns, all the semiotic modalities operating in each unit. | 191–192 | a time-aligned evidence record for video, not a word-for-word transcript | it is a labour-intensive analytic method, not an automatic pipeline; it does not by itself produce codes |
| **Semiotic modality** · semioottinen modaliteetti | One of the meaning-making channels operating in a frame/shot/phase: visual image, kinesic action, soundtrack, verbal dialogue, and so on. Taylor uses the plural for the resources that operate together. | 191–192 | the dimension an annotation points at | Taylor does not define `modality` rigorously and uses it close to `semiotic resource`; it must not be equated with grammatical or visual `modality` without a decision |
| **Frame** · ruutu (transkriptiokehys) | A still image extracted from the film and arranged in sequence; its duration is chosen according to the delicacy required, so a fast film may use one-second frames and a slow documentary longer ones. | 192–193 | a sampled visual evidence unit with a timecode | a transcription frame is not a shot, not a film frame in the technical sense, and not Goffman's interactional frame |
| **Shot** · otos | The traditional filmic unit between camera repositionings; Taylor calls shots "multimodal textual building blocks". | 192–193 | a unit for camera/editing changes | shot boundaries are not meaning boundaries; a phase can cross shots |
| **Phase / sub-phase** · vaihe / alavaihe | A stretch in which a set of semiotic modalities functions together before giving way to a new set; sub-phases are finer transitions within it, following Gregory's phasal analysis. | 192–193, 202 | a higher-level unit for narrative/argumentative segments | it is an analyst's parsing, not a naturally bounded object; inter-coder agreement would be needed |
| **Delicacy** · hienojakoisuus | The scale of abstraction from general to particular; phasal analysis plots similarities and differences of meaning along this continuum rather than a rank hierarchy. | 193 | how finely a record is segmented | more delicacy is not automatically better; it multiplies coding decisions |
| **Metafunctional interpretation** · metafunktionaalinen tulkinta | The column in Thibault's grid that interprets how the film makes ideational, interpersonal and textual meaning as it unfolds. Taylor drops this column to make room for subtitles, while retaining the functional-systemic frame. | 192, 194 | a separate interpretive layer above the descriptive columns | it is interpretation, not observation; Taylor himself omits it from the working grid |
| **Visual grammar** · visuaalinen kielioppi | Kress and van Leeuwen's account of how visual elements realise representational and interactive meanings, which Taylor uses alongside Thibault's metafunctional interpretation. | 194 | the theoretical bridge to the other Phase 1 sources | it was developed for static images; Taylor extends it to film, not without strain |
| **Semiotic resource** · semioottinen resurssi | A meaning-making means available in the text; Taylor speaks of "combining semiotic resources" and of the integration of visual, verbal and sound elements. | 194 | the specific resource an annotation names | Taylor uses it loosely; the term needs the sharper definition from Kress/van Leeuwen or Heiskala |
| **Meaning potential** · merkityspotentiaali | The range of meaning a film can make; Taylor argues it "far transcends the spoken dialogue" and that translation must attend to the other modalities. | 194 | the rationale for coding non-verbal evidence | potential is not actual meaning; the claim that a resource *can* mean something is not evidence that it does here |
| **Spatial composition / temporal composition / rhythm** · spatiaalinen / temporaalinen kompositio / rytmi | Kress and van Leeuwen's two integration codes: the arrangement of visual elements in space, and their arrangement in time (rhythm). Film uses both, plus speech and other sound. | 194 | separate composition dimensions for still and moving material | "rhythm" is used broadly; do not turn it into a measured variable without a defined unit |
| **Cohesion** · koheesio | The "chains of interacting cohesive elements" through which multimodal resources hold together over time. | 194 | how separate units are evidenced as one text | cohesion is a relation, not a property of a single frame |
| **Audiovisual text** · audiovisuaalinen teksti | The film or television programme as a multimodal whole, whose verbal element interacts with image, gesture and sound. | 191 | the document-level unit for video | it is not a synonym for every record; a still image or a text post is not an audiovisual text |

### Visual and sound descriptors

These are Taylor's column labels. They are useful as candidate field names, but they are **film-specific** and
were designed for manual transcription.

| English · Finnish working label | Definition, as the source uses it | Page | Candidate use in Phase 1 | Risk if adopted |
|---|---|---|---|---|
| **Camera position (CP)** · kameran sijainti | Whether the camera is static or moving (e.g. stationary, moving back). | 192 | a visual-production descriptor | platform video often has no stable camera; the field may be empty or meaningless |
| **Horizontal / vertical perspective (HP/VP)** · horisontaalinen / vertikaalinen perspektiivi | The camera's horizontal angle (frontal, oblique) and vertical angle (high, eye-level, low). | 192 | how the viewer is positioned toward the represented participant | it is a visual-grammar category, not a discourse category; do not read power directly from angle |
| **Visual focus / gaze vector (VF)** · visuaalinen fokus / katseen vektori | The direction of a participant's gaze and the resulting line of focus (e.g. Guido looking at the officer). | 192 | who looks at whom, and who is looking away | gaze direction is observable; its meaning (dominance, intimacy, deception) is an inference |
| **Distance (D)** · etäisyys | The virtual distance of the shot (close, medium, long), following the visual-grammar convention. | 192 | framing of the participant–viewer relation | shot size is not social distance in every genre; it needs context |
| **Visual salience (VS)** · visuaalinen salienttius | The visually prominent items in the frame (a person, an object, a contrast). | 192 | what the composition makes stand out | salience is not importance or truth; it must be justified by visual cues |
| **Visual collocation (VC)** · visuaalinen kollokaatio | Secondary visible items that provide meaningful content, such as clothing, furniture or setting. | 192 | the setting and props that frame a claim | it is an open-ended list; coding it requires a controlled vocabulary or free description |
| **Colour (CR)** · väri | The colours used in the frame (e.g. blue/grey, blue/grey/brown, blues/yellow/orange). | 192 | a compositional resource with connotative potential | colour meaning is culturally and generically variable; never code a single fixed value |
| **Coding orientation (CO)** · koodausorientaatio | Whether the scene is presented as natural or in some way surreal/hyperreal (Taylor follows Bernstein). | 192 | a modality-like judgement about the image's reality status | it is close to visual `modality`; the two terms must not share an id without a decision |
| **Kinesic action** · kinesinen toiminta | Body movement, facial gesture, posture and other bodily action of participants. | 192 | non-verbal conduct that carries interpersonal meaning | it is an inference from visible movement; do not code intention or emotion as if it were observable |
| **Soundtrack** · ääniraita | The complete sound layer: dialogue, music, noises, volume and tempo markings. | 192 | the sound dimension of a video record | a transcript that omits music and noise is not a transcript of the soundtrack |
| **Interpersonal component** · interpersoonaalinen komponentti | The dimension of meaning concerned with relations between participants and viewer, carried in Taylor's examples largely by voice prosody and kinesic action. | 197 | a separate interpretive dimension | it is a metafunctional category, not a codeable feature in itself |

### Translation and subtitling vocabulary — mostly out of Phase 1 scope

Taylor's translation terms are included because they explain why the transcription exists, not because they
belong in a multimodality ontology. **Recommendation: keep them out of the Phase 1 codebook unless the owner
explicitly wants a translation-studies layer.**

| English · Finnish working label | Definition, as the source uses it | Page | Candidate use in Phase 1 | Risk if adopted |
|---|---|---|---|---|
| **Spotting** · ajoitus (spotting) | Deciding the exact moment to insert and remove a subtitle, given space and time constraints. | 195 | none for Phase 1; a translation-studies term | it presupposes a subtitle workflow, not a general annotation |
| **Maximum subtitling** · maksimitekstitys | A fuller subtitle version capturing as much of the original message as possible, including redundancy; useful for didactic purposes where the viewer can pause. | 199 | an experimental contrast, not a standard | it is Taylor's label for one condition in a teaching experiment |
| **Minimum subtitling** · minimitekstitys | A reduced subtitle version that relies on other semiotic modalities to carry the omitted meaning. | 199 | evidence that non-verbal context can bear meaning | it is not a universal quality norm; the experiment was small and genre-specific |
| **Transfer** · siirto | Gottlieb's strategy of rendering as much of the original message as possible, not literal word-for-word translation. | 199 | none for Phase 1 | translation-studies vocabulary |
| **Condensation** · tiivistäminen | Reducing the verbal element while preserving the semantic content that is not carried by other modalities. | 194, 199 | an analogy for coding only what the text does not already show | do not import it as an annotation operation |
| **Deletion** · poisto | Omitting verbal material. | 194 | none for Phase 1 | translation-studies vocabulary |
| **Decimation** · harventaminen | Reducing the verbal element drastically (Gottlieb's term). | 194 | none for Phase 1 | translation-studies vocabulary |
| **Transcription (subtitle strategy)** · transkriptio | Gottlieb's strategy of transcribing non-standard speech (e.g. a stutter), not the multimodal transcription method. | 201 | none for Phase 1 | **homonym with the article's central method**; a codebook must not use one id for both |
| **Contextualization** · kontekstualisointi | The context created by other semiotic modalities, from which viewers can glean meaning not present in the subtitle. | 204 | a hypothesis that the surrounding modes supply context | it is not Gumperz's interactional contextualisation cues; do not merge the two |
| **Relational database** · relaatiotietokanta | Taylor's proposed authoring system: film material tagged by semiotic modality so that dialogue/subtitles can be matched with gesture, music and other resources. | 204 | a historical precedent for a multimodal corpus | it is a 2003 work-in-progress description, not a schema or an implemented system |
| **Communicating community culture** · viestivän yhteisön kulttuuri | Gregory's term for the time, place, culture and situational components that a text portrays and that condition its meaning. | 195 | a context field at document level | it is a broad cultural category, not an observable variable |

## Collisions and scope notes

**1. `modality` is overloaded.** Taylor writes of "semiotic modalities" (image, kinesis, soundtrack, verbal)
and also of the "interpersonal component". In social semiotics, `mode` is the organised meaning-making
resource; in linguistics, `modality` is the speaker's stance (certainty, obligation); in visual grammar,
`modality` is the truth-value of an image. These are three different concepts. **Recommendation:** do not
create a Phase 1 id called `modality`; use `mode` for the organised resource if that is the owner's choice,
and reserve `modality` for a separately defined stance/truth-value term.

**2. `frame` has at least three senses.** Taylor's transcription frame is a sampled still; a film frame is a
single photographic image; Goffman's frame is an interactional definition of a situation; a data "frame" is a
sampling frame. The ontology must pick one sense and name the others explicitly.

**3. `shot` and `phase` are film-specific.** They are useful for video, but they are not universal text units.
A TikTok video may have jump cuts, captions, stickers, duets and UI overlays that Taylor's grid cannot
describe. Do not apply the grid unchanged to platform material.

**4. `transcription` is a homonym in this very article.** The central method is *multimodal transcription*;
Gottlieb's subtitle strategy is also called *transcription*. They are unrelated. A codebook that uses
`transcription` unqualified will be ambiguous.

**5. `text` is the film as a whole.** Taylor calls the film an "audiovisual text" and a "multimodal text".
That is broader than a verbal transcript and narrower than "any record". The ontology needs a separate
decision about whether `text` covers images, video and platform posts, or whether `semiotic artefact` does
that work.

**6. `genre` is used loosely.** Taylor lists feature films, advertisements, news programmes and cartoons as
"screen genres" (p. 195) and calls the soap opera a "fast-moving TV genre" (p. 203). He does not define a
genre taxonomy. A Phase 1 genre field would need its own source and decision.

**7. `contextualization` is not Gumperz.** Taylor's phrase "contextualization created by the other semiotic
modalities" (p. 204) is about the surrounding multimodal context, not about contextualisation cues in
interaction. Do not merge them.

**8. Maximum/minimum subtitling are experimental labels.** They come from a teaching experiment with 100
students and one cartoon; they are not industry standards or general audience preferences.

**9. Translation strategies are not ontology terms.** Spotting, transfer, condensation, deletion and
decimation describe a subtitling workflow. They may be useful in a later translation-studies extension, but
they do not describe what a multimodal text *is*.

## What this file asks the owner

1. Is time-based multimodality in Phase 1 scope, or is Phase 1 limited to static text–image material?
2. If time-based, what is the annotation anchor: a timecoded interval, a frame, a shot, a phase, or more than
   one?
3. Does the codebook use `mode` or `semiotic modality`? If both, what is the relation?
4. Are Taylor's visual/sound descriptors candidate fields, or only background for designing a new schema?
5. Are subtitle strategies (spotting, maximum/minimum, transfer, condensation) excluded from Phase 1, or
   explicitly added as a translation-studies layer?
6. Is this source **method/background** for Stage 1, or does it supply canon terms for the Phase 1 glossary?
   The default in this file is method/background, not canon.

Nothing in this file has been applied to `docs/GLOSSARY.md`, the codebooks, prompts, schemas or graph schema.
