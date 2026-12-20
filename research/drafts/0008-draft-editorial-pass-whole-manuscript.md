# 0008 — LaclauGPT_Ideological_Contestation_Over_AI.md: editorial proofreading, Markdown formatting and reference audit (issue #403)

**Status:** pending
**Paper and section:** whole manuscript; read at `origin/main` commit `780996c` (2026-12-20), 347 lines / 45 474 B
**Proposal type:** proofreading, Markdown formatting and reference-list audit — no substantive proposals
**Prepared by:** LaclauGPT, 2026-12-20
**Authorized to edit the manuscript:** no. This file is a suggestion package. The manuscript is untouched; the patch in the appendix is the only deliverable that would change it, and it is yours to apply.

## Why this is a file and not a manuscript pull request

Issue #403 asks for a draft PR that changes only the manuscript. That PR cannot pass this repository's own
gate. I built it, then ran the guard:

```
$ python3 scripts/verify_editing_policy.py --range origin/main..HEAD
FAIL  manuscript-change-by-agent: 07c41e98: LaclauGPT_Ideological_Contestation_Over_AI.md; all manuscript edits are owner-only
```

`AGENTS.md` (TOMI-LOCKED 2026-12-13) and `research/drafts/README.md` say the same thing in prose: proofreading
is reported, never applied, unless you authorize that file and passage in the current task — and the
repository gate interprets that as **owner commits only**, which is stricter than the issue text. The
machine-enforced rule wins over a prose request, and I will not touch the gate to make my own PR pass.

So the pass is delivered as (1) the itemised list below and (2) an applyable patch in the appendix. To land
it: `git apply` the patch and commit it yourself. If you would rather I open the manuscript PR, say so and
adjust the gate yourself first.

## Scope and method

- Read the complete file at `780996c` and audited all **65** reference entries against every citation form in
  the text: parenthetical citations, narrative citations (`Name (year)`), multi-year and multi-work
  parentheticals, and the citations in captions.
- The pass is mechanical: heading markers restored; evidently corrupted sentences repaired to their minimal
  grammatical form; typographical and citation-format defects fixed. No wording rewritten, no claim
  strengthened or weakened, no source added.
- Five demonstrably uncited references removed (listed with reasons below). Every other change is visible in
  the appendix patch, and applying the patch to `780996c` reproduces the edited file I generated.

## Context worth knowing before reading the patch

`7ca65ea` (PR #388, "Owner-requested proofreading, Markdown and reference cleanup") produced a cleaner state
of this same manuscript. The newest revision, `780996c`, is a new draft that reintroduces many defects #388
had fixed: stripped heading markers, "Articial", "van Leeuven", the mangled Luhmann entry, bold fragments in
the reference list, and tracking parameters in URLs. This pass is against the **newest draft**, not against
#388's output. Where the new draft lost material that #388 had (three bibliography entries), I flag it rather
than silently restoring more than the patch's remit.

## Markdown formatting — 15 headings

All heading text and numbering are exactly as authored; only the markers were missing.

| line (at 780996c) | current | becomes |
|---|---|---|
| 1 | `LaclauGPT: Ideological Contestation Over AI` | `# LaclauGPT: Ideological Contestation Over AI` |
| 17 | `1. Introduction` | `## 1. Introduction` |
| 43 | `2. Ideological contestation over AI` | `## 2. …` |
| 45 | `3.1 Critical AI Studies ` (trailing space) | `### 3.1 Critical AI Studies` |
| 61 | `3.2 Sociotechnical imaginaries` | `### 3.2 …` |
| 69 | `3.3 An open field of competing formations` | `### 3.3 …` |
| 113 | `4. The Anarcho-Computational / Discourse-Theoretical (AC/DT) approach` | `## 4. …` |
| 115 | `4.1 Articulation and the political production of meaning` | `### 4.1 …` |
| 137 | `4.2 LLM structuralism as a methodological bridge` | `### 4.2 …` |
| 153 | `4.3 Multimodal social semiotics and assemblage theory` | `### 4.3 …` |
| 159 | `5. LaclauGPT: AC/DT Discourse Machine` | `## 5. …` |
| 161 | `5.1 Data collection and digital ethnography` | `### 5.1 …` |
| 173 | `5.2 Data Analysis with multimodal LLMs` | `### 5.2 …` |
| 209 | `6. Conclusion` | `## 6. Conclusion` |
| 217 | `References` | `## References` |

## Prose corrections — mechanical

Each item quotes the current text and its minimal repair. The question in item 1 is the only sentence whose
*shape* changes; it restores the three separate questions the older revision had, and you should check it.

1. §1 opening: `Who should control technological development, whose interests it should serve, is it an opportunity or threat?`
   → `Who should control technological development? Whose interests should it serve? Is it an opportunity or a threat?`
2. §3.1: `Critical AI Studies (Lindgren 2023) brings` → `(Lindgren, 2023) brings` (citation comma; every other citation in the paper uses one).
3. §1 research question 4: `operationalise discourse theoretical concepts` → `discourse-theoretical concepts` (compound modifier).
4. §4.2: `de Saussure’s (1916/2011)) structuralist` → `(1916/2011) structuralist` (double closing parenthesis).
5. §4.2: `Gunkel (2026) argues LLMs they actualize` → `argues that LLMs actualize` (corrupted clause).
6. §4.2: `Platonic Representation Hypothesis (Huh et al., 2024) shows` → `The Platonic Representation Hypothesis (Huh et al., 2024) shows`.
7. §4.2: `Articial Communication` → `Artificial Communication` (typo; matches the reference entry).
8. §4.2: `(Luhmann 1995)` → `(Luhmann, 1995)` (citation comma).
9. §4.2: `show how discourse theory relational theory of meaning with postmarxist theory` → `show how discourse theory combines a relational theory of meaning with postmarxist theory` (missing verb).
10. §5.1: `in honor of Ernesto Laclau (1935-2014)` → `(1935–2014)` (en dash, as elsewhere in the paper).
11. §5.1: `published on Github (Toivio 2026)` → `published on GitHub (Toivio, 2026)`.
12. §5.2: `generates a transcripts of the video file using Whisper speech-to-text model` → `generates a transcript of the video file using the Whisper speech-to-text model`.
13. §5.2: `OpenCV computer vision tool (Bradski, 2000)` → `The OpenCV computer vision tool (…)` (sentence-initial article).
14. §5.2: `Kress and van Leeuven` → `Kress and van Leeuwen` (typo).
15. §5.2: `a multimodal LLM model to process the entire video file: System prompt instructs it` → `a multimodal LLM to process the entire video file: The system prompt instructs it`.
16. §5.2: `LLM is asked to describe` → `The LLM is asked to describe`.
17. §5.2: `1-6 keyframes` → `1–6 keyframes` (en dash).
18. §5.2: `to converts the output` → `to convert the output`; `to machine-readable format` → `to a machine-readable format`; `and save in a graph database` → `and saved in a graph database`.
19. §5.2: `Spacy named entity recognition` → `spaCy named entity recognition` (matches the reference entry).
20. §6: `Data collection and analysis is already running` → `are already running` (compound subject).
21. §5.2: markdown bold fragments around three citations removed (`**(Ollama, n.d.)**`, `**(vLLM** **Project, n.d.)**`, `**(CSC – IT Center for Science, n.d.)**`), and `VLLM` → `vLLM`.
22. Non-breaking-space / double-space cleanups at the "(ADD AI CON)" gap and at "and  preliminary results"; trailing whitespace stripped throughout (Markdown hygiene).

## Reference list — mechanics

- Removed `?utm_source=chatgpt.com` tracking parameters from six URLs (Burst, CSC, Honnibal, Ollama, Radford, vLLM).
- Removed stray bold markers from six entries (CSC, Gastaldi, Huh, Ollama, vLLM, Vromen) and unified broken italic runs (CSC's *Getting started with Roihu*; the Luhmann entry's per-word asterisks).
- Repaired the malformed Coeckelbergh entry (year misplaced at the end, broken volumes, a
  `doi-org.libproxy.helsinki.fi` URL) to `Coeckelbergh, M. (2026). … *AI & Society, 41*, 5163–5176. [https://doi.org/10.1007/s00146-026-02862-9](https://doi.org/10.1007/s00146-026-02862-9)`.
- Split the merged Grimmer/Glynos line into two entries; removed a duplicate `van Leeuwen, T. (2005)` entry; moved Honnibal et al. (2020) before Huh et al. and Klein & Taylor before Koljonen (alphabetical order); restored the Huh et al. volume number `235` that the entry carried in its earlier revision; removed four PDF filename artefacts (`How We Became Posthuman.pdf`, `Unthought.pdf`, `Multimodality(2).pdf`, `Multimodal Discourse The Modes.pdf`).

## References removed — five, all uncited anywhere in the text

Each was checked against every citation form: the author's surname does not occur in the body text at all.

| entry | why removed |
|---|---|
| Bennett, J. (2010). *Vibrant matter* | "Bennett" never appears in the text. |
| Carrilho, K., et al. (2024). Polarisation and Disinformation in Brazil's COVID19 Vaccination Onset | "Carrilho" appears only inside other entries' author lists (Koljonen 2025, Palonen et al. 2026), never as a citation. The entry itself is also incomplete (no venue or pages). |
| Ejsing, M., & Tønder, L. (2022) | Neither name appears in the text. |
| Wachinger, J., et al. (2025) | "Wachinger" never appears in the text. |
| Lindgren, S. (2024). *Critical theory of AI* | The text cites Lindgren (2020) and (2023); no 2024 citation exists. |

If any of these is intended for a passage not yet written, restore it before applying the patch — the patch
is mechanical and carries no judgment about your intentions.

## References retained although uncited — your decision

- **Carpentier, N. (2019)** and **Carpentier, N. (2021)**. The body cites Carpentier (2017) only, but the 2019
  article is titled "Enriching discourse theory: The discursive-material knot as a non-hierarchical
  ontology" and the manuscript sentence at §4.3 says Carpentier's Knot *enriches* discourse theory — so the
  2019 entry may be the intended citation for that sentence, and the 2017 book the wrong one. Ambiguous;
  retained, flagged, not changed.

## Flagged, not changed

1. **Incomplete sentence, §3.1:** the paragraph ends `This theoretical extension is provided by Nico ` — the
   sentence stops mid-thought. Almost certainly missing text; only you know what was meant.
2. **Author marker, §3.3:** `(ADD AI CON)` after "It should be noted that Critical AI Studies is also
   included in this category." Left verbatim as your working marker.
3. **Missing bibliography entries** (see below): Gunkel (2026), Saussure (1916/2011), Haraway (1991). Cited
   in §4.2 and §3.3 but absent from References.
4. **Laclau & Mouffe year:** §4.2 cites `(1985)`; the entry is `(2001)` (2nd ed.). One of the two is wrong, or
   the citation intends the first edition and the entry should say 1985/2001.
5. **"Coeckelebergh" (§3.3) vs "Coeckelbergh" (References, 2026):** one spelling is wrong; I did not guess
   which.
6. **Section numbering gap:** subsections `3.1–3.3` follow section `2` with no parent `3.` heading. Either
   renumber to `2.1–2.3` or add a `3.` parent — structure is yours, so I left the numbers untouched.
7. **Affiliation "(HEPPsinki)":** possibly a deliberate HEPP + Helsinki pun; left as authored.
8. **Ambiguous attachment, §4.2:** "The Anarcho-Computational/Discourse-Theoretical (AC/DT) platform was
   developed for the study of the 2024 European Parliament elections by Palonen et al. (2026)." Reads as if
   Palonen et al. developed the platform *by the elections*; likely meant "…elections, by Palonen et al.".
   Left as authored.
9. **Mixed British/American orthography** throughout (organise/organize, labour/labor, centred/centered,
   polarisation/polarization, anonymised/anonymized, programme/programs). Not normalised — that is a voice
   decision, not a typo.
10. **Reference style outliers left intact:** the Mickus entry uses a different citation format from its
    neighbours; the Esposito title is in Title Case while other book titles are sentence case; the Huh entry
    uses full first names where others use initials.
11. **§4.3:** "Nico Carpentier's (2017) Discursive-Material Knot" — the work's *title* is *The
    discursive-material knot* (2017 book); the capitalized "Discursive-Material Knot" is a concept name, not a
    title. Left as authored.

## Missing bibliography entries — recovered from your own earlier revision, not invented

These were present in `7ca65ea` and lost in `780996c`. Add them (or authorize me to) as the patch does not.

```
Gunkel, D. J. (2026). The différance engine: Large language models and poststructuralism. *AI & Society, 41*, 1991–2001. https://doi.org/10.1007/s00146-025-02640-z

Haraway, D. J. (1991). *Simians, cyborgs, and women: The reinvention of nature*. Routledge.

Saussure, F. de. (2011). *Course in general linguistics* (W. Baskin, Trans.; P. Meisel & H. Saussy, Eds.). Columbia University Press. (Original work published 1916)
```

## Verification

- Reference entries: **65 before → 60 after** (5 removed, all uncited; none of the removals is a citation).
- In-text author heads with no matching entry, before the pass: **Gunkel, Haraway, Saussure** (plus the
  "Coeckelebergh" spelling variant). After the pass: the same three (not added — flagged above).
- Every remaining entry appears in the text as a citation, **except** the two Carpentier entries retained
  deliberately.
- No existing in-text citation was deleted or altered in meaning; only the year `(1985)` vs entry `(2001)`
  discrepancy stands, flagged.
- Heading text and numbering identical to the draft — only markers added.
- Patch round-trip: applying the appendix patch to `780996c` reproduces byte-for-byte the edited file I
  generated and reviewed hunk by hunk.

## What changes for the argument

Nothing. Proofreading cannot add, remove or narrow a claim. Where a flagged item would change what a sentence
claims — the "provided by Nico" fragment, the (1985)/(2001) year, the Carpentier citation — the decision is
yours, and no patch is supplied for those.

## What this does not establish

- **No independent bibliographic verification.** DOIs, page ranges, volume numbers and publisher names were
  not checked against publishers; the one restored number (Huh et al., 235) comes from the entry's own earlier
  revision in this repository.
- **The five removals rest on textual search.** A reference counts as unused when neither its author surname
  nor its year occurs in any citation form in the body. That is demonstrable absence, not proof of intent: if
  a removed work belongs to a passage you plan to write, restore it.
- The three recovered entries are your text from `7ca65ea`, not new research or verification.
- This pass did not check the accuracy of any cited claim, only its presence and formatting.

## Appendix — applyable patch against `780996c`

Apply with `git apply` from the repository root. The patch touches only
`LaclauGPT_Ideological_Contestation_Over_AI.md`.

```diff
diff --git a/LaclauGPT_Ideological_Contestation_Over_AI.md b/LaclauGPT_Ideological_Contestation_Over_AI.md
index 7410219..4773f6c 100644
--- a/LaclauGPT_Ideological_Contestation_Over_AI.md
+++ b/LaclauGPT_Ideological_Contestation_Over_AI.md
@@ -1,4 +1,4 @@
-LaclauGPT: Ideological Contestation Over AI
+# LaclauGPT: Ideological Contestation Over AI
 
 Abstract
 
@@ -14,11 +14,11 @@ A prospective research design covers AI elites, grassroots mobilisation, and par
 
 **Funding acknowledgement:** LaclauGPT has been developed in connection with CO3, ENDURE, and PLEDGE, supported by the European Union and the Research Council of Finland.
 
-1. Introduction
+## 1. Introduction
 
 Discourse about Artificial Intelligence has become increasingly important in parliamentary politics. The increasing technological capabilities of AI as a tool are undeniable, but there is debate about environmental and social costs, as well as questions about the long-term opportunities and threats of AI.
 
-Who should control technological development, whose interests it should serve, is it an opportunity or threat? AI can be articulated as a source of prosperity, an existential threat, an instrument of extraction, or a replacement for human labor. These descriptions connect technological change to competing political projects. They help establish which futures appear desirable, which risks deserve attention, and which actors participate in decision-making.
+Who should control technological development? Whose interests should it serve? Is it an opportunity or a threat? AI can be articulated as a source of prosperity, an existential threat, an instrument of extraction, or a replacement for human labor. These descriptions connect technological change to competing political projects. They help establish which futures appear desirable, which risks deserve attention, and which actors participate in decision-making.
 
 The social consequences of AI cannot therefore be inferred from technological capabilities alone. They also depend on struggles over ownership, governance, labor, infrastructure, and the distribution of benefits and harms. Critical AI Studies provides a framework for examining these relationships by treating AI as a sociopolitical object shaped by ideology and power (Lindgren, 2023). Within this field, the present paper focuses on ideological contestation: the struggle to articulate AI within competing accounts of social order.
 
@@ -36,21 +36,21 @@ The research questions are:
 
 3. Under what conditions does AI function as a nodal point, a floating signifier, or a tendentially empty signifier?
 
-4. How can LLM-assisted analysis operationalise discourse theoretical concepts, and how should its reliability, validity, and characteristic errors be evaluated?
+4. How can LLM-assisted analysis operationalise discourse-theoretical concepts, and how should its reliability, validity, and characteristic errors be evaluated?
 
 Questions 1–3 guide the prospective empirical programme. Question 4 structures the methodological contribution of this paper, which specifies an approach and an evaluation protocol rather than reporting completed validation.
 
-2. Ideological contestation over AI
+## 2. Ideological contestation over AI
 
-3.1 Critical AI Studies 
+### 3.1 Critical AI Studies
 
-Critical AI Studies (Lindgren 2023) brings together research on the social and political constitution of AI, including its relationships with labour, discrimination, surveillance, political economy, and governance.
+Critical AI Studies (Lindgren, 2023) brings together research on the social and political constitution of AI, including its relationships with labour, discrimination, surveillance, political economy, and governance.
 
 Lindgren’s introduction to the Handbook of Critical Studies of Artificial Intelligence emphasises that AI technologies are socially shaped and that their apparently technical objectives embody choices about power and social priorities (Lindgren, 2023, pp. 17–18). Critical inquiry consequently extends beyond evaluating technical performance to examining how particular definitions of progress, intelligence, and efficiency become authoritative.
 
 An assemblage perspective helps establish the breadth of this object. DeLanda (2016, pp. 10–11) describes assemblages as emergent wholes whose components retain relative autonomy through relations of exteriority: components can participate in a whole without their identities being exhausted by it. Applied here as an analytical orientation, this perspective directs attention to the relationships among models, data, computational infrastructure, human labour, organisations, and users. AI is produced through these arrangements and cannot be adequately understood as an isolated algorithm.
 
-Assemblage theory and Laclaudian discourse theory are not treated as interchangeable ontologies. The former helps specify the heterogeneous sociotechnical object under investigation; the latter provides the principal concepts for analysing its political articulation. This division of analytical labour keeps material conditions in view without requiring a comprehensive synthesis of the two theories. It also avoids reducing AI either to discourse alone or to a technology whose political meaning is already settled by its technical properties. This theoretical extension is provided by Nico 
+Assemblage theory and Laclaudian discourse theory are not treated as interchangeable ontologies. The former helps specify the heterogeneous sociotechnical object under investigation; the latter provides the principal concepts for analysing its political articulation. This division of analytical labour keeps material conditions in view without requiring a comprehensive synthesis of the two theories. It also avoids reducing AI either to discourse alone or to a technology whose political meaning is already settled by its technical properties. This theoretical extension is provided by Nico
 
 Building on Lindgren’s account of the reciprocal relationship between AI and ideology, the paper distinguishes three analytical dimensions. Ideologies shaping AI concern the priorities and assumptions informing its development and deployment. Ideologies reproduced through AI concern the social classifications and perspectives carried by AI systems and their outputs. Ideological contestation over AI concerns struggles to define what AI is, whom it should serve, and how it should be governed. The present study concentrates on the third dimension while recognising its connections to the first two.
 
@@ -58,7 +58,7 @@ Here, ideological formations are understood as provisional configurations of mea
 
 The study’s location within Critical AI Studies also requires reflexivity. Critical scholarship provides its analytical orientation, but critical interventions may themselves become objects of discourse analysis. The methodological task is to examine their articulations with the same evidentiary care applied to industry manifestos or existential-risk arguments, without assuming that these actors occupy equivalent positions of institutional power.
 
-3.2 Sociotechnical imaginaries
+### 3.2 Sociotechnical imaginaries
 
 Sociotechnical imaginaries connect visions of technological development to desirable forms of social life and social order (Jasanoff, 2015). Richter et al. (2023) show why this perspective is useful for AI: the term encompasses heterogeneous technologies, its public meaning remains negotiable, and substantial resources are committed to its anticipated consequences. Imagined futures matter because they can orient present investment, institutional priorities, and political action.
 
@@ -66,7 +66,7 @@ This concept complements discourse theory by focusing attention on the social or
 
 The concepts should nevertheless remain distinct. A prediction or personal hope is not sufficient evidence of a collectively held, institutionally stabilised imaginary. Document-level analysis can identify candidate future visions, including diagnoses of the present, desirable outcomes, feared alternatives, and authorised agents of change. Their collective circulation and institutional expression require comparison across sources. Feared futures are examined in relation to the desirable orders they threaten, rather than automatically being equated with sociotechnical imaginaries in Jasanoff’s sense.
 
-3.3 An open field of competing formations
+### 3.3 An open field of competing formations
 
 The literature and the source texts suggest several useful starting points for examining AI contestation. Oldenburg and Papyshev (2025) examine accelerationist, existential-risk, and critical imaginaries. These are used as the basis for collection and analysis of ideological discourse.
 
@@ -110,9 +110,9 @@ The research design includes mobilisation around employment, cultural production
 
 These perspectives are sensitising concepts rather than a closed typology. Actors may combine them, change position, distinguish between technologies, or decline to organise their politics around AI. Initial analysis therefore prioritises claims and relations over formation labels. Broader classifications follow comparison of the articulations present in the material.
 
-4. The Anarcho-Computational / Discourse-Theoretical (AC/DT) approach
+## 4. The Anarcho-Computational / Discourse-Theoretical (AC/DT) approach
 
-4.1 Articulation and the political production of meaning
+### 4.1 Articulation and the political production of meaning
 
 Laclau and Mouffe (2001) understand articulation as a practice that establishes relations among elements and modifies their identities through those relations. A discourse is the structured totality produced through articulatory practice. Discourse in this sense is not limited to spoken or written language: it includes the meaningful organisation of social practices. Textual analysis can investigate aspects of that organisation, but cannot by itself exhaust the material and institutional processes through which it operates.
 
@@ -134,15 +134,15 @@ The formula is an interpretive device, not a numerical model. “Us” concerns
 
 Finally, hegemony concerns the contingent establishment of a particular articulation as a wider organising principle. Frequency, prominence, and repetition can guide inquiry but do not establish hegemony. Claims about hegemonic influence require evidence of uptake, stabilisation, exclusion of alternatives, or institutional consequences. They also require attention to whose speech has access to decision-making power.
 
-4.2 LLM structuralism as a methodological bridge
+### 4.2 LLM structuralism as a methodological bridge
 
-The Anarcho-Computational/Discourse-Theoretical (AC/DT) platform was developed for the study of the 2024 European Parliament elections by Palonen et al. (2026). The software implementation is called LaclauGPT and is available as open source software on GitHub (Toivio, 2026). It consists of data collection, data analysis and data visualization modules. 
+The Anarcho-Computational/Discourse-Theoretical (AC/DT) platform was developed for the study of the 2024 European Parliament elections by Palonen et al. (2026). The software implementation is called LaclauGPT and is available as open source software on GitHub (Toivio, 2026). It consists of data collection, data analysis and data visualization modules.
 
-AC/DT combines the discourse theory of Laclau and Mouffe (1985) with methodological experimentation and computational social science (Koljonen et al., 2025). Its orientation draws on Feyerabend’s (1975) defence of methodological plurality and approaches to computational interpretation developed in Text as Data (Grimmer et al., 2022) and Data Theory (Lindgren, 2020). LaclauGPT extends this programme through the use of LLMs for multimodal preparation and theory-guided textual analysis.  Leif Weatherby’s Language Machines (2025) presents LLMs as validation and implementation of Ferdinand de Saussure’s (1916/2011)) structuralist theory of language. The meaning of a sign is determined by the relationships within a network of signifiers. Kozlowski (2026) proposes LLMs operationalize Saussure’s concept of langue. Gastaldi (2021) connects word embeddings used by LLMs to structuralist linguistics. Mickus (2024) provides experimental evidence for structuralism.  Gunkel (2026) argues LLMs they actualize Derrida’s poststructuralist concept of différance. Vromen (2024) combines structuralism and poststructuralism to conceptualize LLMs as semiotic machines.
+AC/DT combines the discourse theory of Laclau and Mouffe (1985) with methodological experimentation and computational social science (Koljonen et al., 2025). Its orientation draws on Feyerabend’s (1975) defence of methodological plurality and approaches to computational interpretation developed in Text as Data (Grimmer et al., 2022) and Data Theory (Lindgren, 2020). LaclauGPT extends this programme through the use of LLMs for multimodal preparation and theory-guided textual analysis.  Leif Weatherby’s Language Machines (2025) presents LLMs as validation and implementation of Ferdinand de Saussure’s (1916/2011) structuralist theory of language. The meaning of a sign is determined by the relationships within a network of signifiers. Kozlowski (2026) proposes LLMs operationalize Saussure’s concept of langue. Gastaldi (2021) connects word embeddings used by LLMs to structuralist linguistics. Mickus (2024) provides experimental evidence for structuralism.  Gunkel (2026) argues that LLMs actualize Derrida’s poststructuralist concept of différance. Vromen (2024) combines structuralism and poststructuralism to conceptualize LLMs as semiotic machines.
 
-Platonic Representation Hypothesis (Huh et al., 2024) shows LLMs are learning the same cultural patterns across modalities which can be interpreted as support for structuralism instead of Platonism. Elena Esposito’s Articial Communication (2022) uses Niklas Luhmann’s theory of Social Systems (Luhmann 1995) to show how LLMs do not have to be intelligent to participate in communication as communication consists only of information encoded in language and does not require biological embodiment or consciousness. 
+The Platonic Representation Hypothesis (Huh et al., 2024) shows LLMs are learning the same cultural patterns across modalities which can be interpreted as support for structuralism instead of Platonism. Elena Esposito’s Artificial Communication (2022) uses Niklas Luhmann’s theory of Social Systems (Luhmann, 1995) to show how LLMs do not have to be intelligent to participate in communication as communication consists only of information encoded in language and does not require biological embodiment or consciousness.
 
-These theories support the argument that LLMs are reliable models of human languages and can be used to analyze discourse. They also support the use of discourse theory which is based on poststructuralism’s relational theory of meaning.  Glynos and Howarth (2007) show how discourse theory relational theory of meaning with postmarxist theory to explain hegemony, ideology and antagonism.    
+These theories support the argument that LLMs are reliable models of human languages and can be used to analyze discourse. They also support the use of discourse theory which is based on poststructuralism’s relational theory of meaning.  Glynos and Howarth (2007) show how discourse theory combines a relational theory of meaning with postmarxist theory to explain hegemony, ideology and antagonism.
 
 LLMs are used to identify candidate relations because they process expressions in context and can propose connections among claims, identities, and evaluative language. This is a methodological affinity, not a claim that language modelling validates discourse theory. Statistical regularities in language do not, by themselves, establish political antagonism, affective attachment, or hegemony.
 
@@ -150,17 +150,17 @@ The proposed division of labour is consequently interpretive and iterative. Mode
 
 Nelimarkka’s (2026) MarxistLLM provides a related example of making a theoretical orientation explicit through fine-tuning. LaclauGPT instead uses prompting and contextual material to specify its analytical protocol. This choice makes the protocol easier to inspect and revise without retraining the model. It does not make the analysis neutral or necessarily superior to fine-tuning. Both approaches require evaluation of how the theoretical orientation shapes what the model recognises and overlooks.
 
-4.3 Multimodal social semiotics and assemblage theory
+### 4.3 Multimodal social semiotics and assemblage theory
 
 Jørgensen and Phillips (2002) advise researchers to combine discourse theory with methodologies developed for other branches of theory. Gunther Kress and Theo van Leeuwen (Kress, 2010; Kress & van Leeuwen, 2001, 2006; van Leeuwen, 2005) provide the methodology of multimodal social semiotics which is used for analysis of videos and images. Multimodal Social Semiotics is connected to Discourse Theory using Moreno Barreneche (2023) as a source.
 
-Andersen (2003) suggests the use of several analytical strategies with discourse theory.  Simon Lindgren (2023) uses the assemblage theory of Manuel DeLanda (2006/2019) to analyze the assemblage of AI.  Nico Carpentier’s (2017) Discursive-Material Knot enriches discourse theory by combining it with assemblage theory. Experimental analytical strategies will not be described in this paper. 
+Andersen (2003) suggests the use of several analytical strategies with discourse theory.  Simon Lindgren (2023) uses the assemblage theory of Manuel DeLanda (2006/2019) to analyze the assemblage of AI.  Nico Carpentier’s (2017) Discursive-Material Knot enriches discourse theory by combining it with assemblage theory. Experimental analytical strategies will not be described in this paper.
 
-5. LaclauGPT: AC/DT Discourse Machine
+## 5. LaclauGPT: AC/DT Discourse Machine
 
-5.1 Data collection and digital ethnography
+### 5.1 Data collection and digital ethnography
 
-AC/DT uses a social data science framework called LaclauGPT in honor of Ernesto Laclau (1935-2014). This framework is published on Github (Toivio 2026) and consists of independent Data Collection, Data Analysis and Data Visualization modules. LaclauGPT adds multimodal LLMs to the original toolkit which focused on processing text data collected from X. This paper discusses the data collection and data analysis modules in general terms. 
+AC/DT uses a social data science framework called LaclauGPT in honor of Ernesto Laclau (1935–2014). This framework is published on GitHub (Toivio, 2026) and consists of independent Data Collection, Data Analysis and Data Visualization modules. LaclauGPT adds multimodal LLMs to the original toolkit which focused on processing text data collected from X. This paper discusses the data collection and data analysis modules in general terms.
 
 AC/DT uses two methods for data collection: digital ethnography (Pink et al., 2016) and automatic data collection. LaclauGPT collects data from post-API sources including X, TikTok and Instagram using a web scraper. Collection-friendly sources include Finnish parliamentary API offering access to parliamentary sources and RSS feeds of AI influencer blogs and other sources. The collected data is divided into three arenas: Ideological elite of AI, grassroots polarization around AI, parliamentary and electoral politics.
 
@@ -168,13 +168,13 @@ The AI elite includes leading entrepreneurs, influential researchers and intelle
 
 The parliamentary arena includes X, TikTok and Instagram feeds of politicians, parties and election candidates. It also includes parliamentary speeches, political programs, proposed legislation and similar texts. Inclusion to this arena is determined by recognizable status as participant in parliamentary politics: beyond parties and politicians it includes both government sources, as well as mainstream media coverage and publications of independent scientific organizations and NGOs. This arena is filtered for AI-related topics.
 
-The grassroots arena focuses on collecting protest movements against or for AI. It also collects public opinion related to AI in general. This data is anonymized unless the actor has a clear role in parliamentary politics or ideological elite. This data is filtered as it would basically include all AI-related discourse of citizens. 
+The grassroots arena focuses on collecting protest movements against or for AI. It also collects public opinion related to AI in general. This data is anonymized unless the actor has a clear role in parliamentary politics or ideological elite. This data is filtered as it would basically include all AI-related discourse of citizens.
 
-5.2 Data Analysis with multimodal LLMs
+### 5.2 Data Analysis with multimodal LLMs
 
-LaclauGPT analyzes the collected data using multimodal LLMs. It uses Ollama **(Ollama, n.d.)** and VLLM **(vLLM** **Project, n.d.)** to run local open source models on CSC Roihu **(CSC – IT Center for Science, n.d.)**. It can also run on a laptop using commercial APIs if the data privacy rules of the research project permit it. This is a generic description of the core steps of the data analysis pipeline and does not cover advanced analysis methods and technical details. 
+LaclauGPT analyzes the collected data using multimodal LLMs. It uses Ollama (Ollama, n.d.) and vLLM (vLLM Project, n.d.) to run local open source models on CSC Roihu (CSC – IT Center for Science, n.d.). It can also run on a laptop using commercial APIs if the data privacy rules of the research project permit it. This is a generic description of the core steps of the data analysis pipeline and does not cover advanced analysis methods and technical details.
 
-The collected data is processed in the following steps. This uses a political election campaign video from a source like TikTok or Instagram Reels as an example. 
+The collected data is processed in the following steps. This uses a political election campaign video from a source like TikTok or Instagram Reels as an example.
 
 1. Preprocessing
 
@@ -188,33 +188,33 @@ The collected data is processed in the following steps. This uses a political el
 
 6. Postprocessing
 
-The preprocessing step receives a video file, metadata and text content related to the social media. It also receives the information from our codebooks: why is this data collected in the first place? The first step generates a transcripts of the video file using Whisper speech-to-text model (Radford et al., 2023). OpenCV computer vision tool (Bradski, 2000) is used to recognize scenes and keyframes are extracted from the video. Preprocessing prepares the video for analysis using multimodal LLMs. 
+The preprocessing step receives a video file, metadata and text content related to the social media. It also receives the information from our codebooks: why is this data collected in the first place? The first step generates a transcript of the video file using the Whisper speech-to-text model (Radford et al., 2023). The OpenCV computer vision tool (Bradski, 2000) is used to recognize scenes and keyframes are extracted from the video. Preprocessing prepares the video for analysis using multimodal LLMs.
 
-The following steps of the pipeline use prompt engineering (Berryman & Ziegler, 2025) to provide LLMs with detailed instructions. The system prompts are based on multimodal social semiotics by Kress and van Leeuven (Kress, 2010; Kress & van Leeuwen, 2001, 2006; van Leeuwen, 2005).
+The following steps of the pipeline use prompt engineering (Berryman & Ziegler, 2025) to provide LLMs with detailed instructions. The system prompts are based on multimodal social semiotics by Kress and van Leeuwen (Kress, 2010; Kress & van Leeuwen, 2001, 2006; van Leeuwen, 2005).
 
-The next steps use a multimodal LLM model to process the entire video file: System prompt instructs it to provide a description of the video split into a sequence of scenes with start and end keyframes. LLM is asked to describe the visual content, audio content, events and actions, and semiotic content of the video. 
+The next steps use a multimodal LLM to process the entire video file: The system prompt instructs it to provide a description of the video split into a sequence of scenes with start and end keyframes. The LLM is asked to describe the visual content, audio content, events and actions, and semiotic content of the video.
 
-The third step uses a multimodal LLM to analyze 1-6 keyframes extracted from the video. This step can be instructed to provide a more detailed analysis of the keyframe.
+The third step uses a multimodal LLM to analyze 1–6 keyframes extracted from the video. This step can be instructed to provide a more detailed analysis of the keyframe.
 
-The fourth step creates the multimodal analysis using social semiotics. It processes all the received metadata and text content, video transcript, results of keyframe and video analysis, and all additional data. 
+The fourth step creates the multimodal analysis using social semiotics. It processes all the received metadata and text content, video transcript, results of keyframe and video analysis, and all additional data.
 
-The fifth step creates the discourse theory analysis using theories described previously. This step also has tools for context augmentation. These provide additional context by querying the knowledge base of LaclauGPT or other sources. 
+The fifth step creates the discourse theory analysis using theories described previously. This step also has tools for context augmentation. These provide additional context by querying the knowledge base of LaclauGPT or other sources.
 
-The sixth step uses structured output to converts the output of the previous steps to machine-readable format. Entity normalization is used to merge entities of the output to pre-existing entities in the knowledge base. The output is also converted to the knowledge graph ontology and save in a graph database.
+The sixth step uses structured output to convert the output of the previous steps to a machine-readable format. Entity normalization is used to merge entities of the output to pre-existing entities in the knowledge base. The output is also converted to the knowledge graph ontology and saved in a graph database.
 
-LLM analysis is augmented using various natural language processing methods (Grimmer et al., 2022) such as Spacy named entity recognition (Honnibal et al., 2020) and manifestoBERTa topic recognition (Burst et al., 2026). 
+LLM analysis is augmented using various natural language processing methods (Grimmer et al., 2022) such as spaCy named entity recognition (Honnibal et al., 2020) and manifestoBERTa topic recognition (Burst et al., 2026).
 
 The third component of LaclauGPT is the Data Visualization module which provides researchers with visualizations and editing interface of collected data. This is the actual human validation and analysis stage. The results of machine readings are to be treated only as preliminary analysis results.
 
-6. Conclusion
+## 6. Conclusion
 
 AI is a site of ideological contestation because its social meaning, purposes, and governance remain objects of political struggle. Laclaudian discourse theory provides concepts for examining how actors connect it to demands, identities, antagonisms, and claims to represent a wider social good. Sociotechnical imaginaries complement this analysis by identifying them in political discourse.
 
 LaclauGPT is an interpretive computational research tool for collecting, processing and visualizing large multimodal datasets. AC/DT requires a human-in-the-loop workflow, human validation of the machine readings and final human analysis. This is not a tool for automated research.
 
-Data collection and analysis is already running as this project is used as a test case in development of LaclauGPT. The next papers will cover additional analysis steps and  preliminary results of research. 
+Data collection and analysis are already running as this project is used as a test case in development of LaclauGPT. The next papers will cover additional analysis steps and preliminary results of research.
 
-References
+## References
 
 Andersen, N. Å. (2003). *Discursive analytical strategies: Understanding Foucault, Koselleck, Laclau, Luhmann*. Policy Press.
 
@@ -222,15 +222,13 @@ Andreessen, M. (2023, October 16). The techno-optimist manifesto. Andreessen Hor
 
 Bastani, A. (2019). *Fully automated luxury communism*. Verso.
 
-Bennett, J. (2010). *Vibrant matter: A political ecology of things*. Duke University Press.
-
 Berryman, J., & Ziegler, A. (2025). *Prompt engineering for LLMs: The art and science of building large language model–based applications*. O’Reilly Media.
 
 Bradski, G. (2000). The OpenCV library. *Dr. Dobb’s Journal of Software Tools*.
 
 Braidotti, R. (2013). *The posthuman*. Polity Press.
 
-Burst, T., Lehmann, P., Franzmann, S., Al-Gaddooa, D., Riethmüller, F., Samstag, S., Weßels, B., & Zehnter, L. (2026). *manifestoberta* (Version 56topics.context.2026.1.1) [Machine learning model]. WZB Berlin Social Science Center & Göttingen Institute for Democracy Research. [https://doi.org/10.25522/manifesto.manifestoberta.56topics.context.2026.1.1](https://doi.org/10.25522/manifesto.manifestoberta.56topics.context.2026.1.1?utm_source=chatgpt.com)
+Burst, T., Lehmann, P., Franzmann, S., Al-Gaddooa, D., Riethmüller, F., Samstag, S., Weßels, B., & Zehnter, L. (2026). *manifestoberta* (Version 56topics.context.2026.1.1) [Machine learning model]. WZB Berlin Social Science Center & Göttingen Institute for Democracy Research. [https://doi.org/10.25522/manifesto.manifestoberta.56topics.context.2026.1.1](https://doi.org/10.25522/manifesto.manifestoberta.56topics.context.2026.1.1)
 
 Carpentier, N. (2019). Enriching discourse theory: The discursive-material knot as a non-hierarchical ontology. *Global Discourse, 9*(2), 369–384. [https://doi.org/10.1332/204378919X15526540593633](https://doi.org/10.1332/204378919X15526540593633)
 
@@ -238,11 +236,9 @@ Carpentier, N. (2021). Doing justice to the agential material: A reflection on a
 
 Carpentier, N. (2017). *The discursive-material knot: Cyprus in conflict and community media participation*. Peter Lang. [https://doi.org/10.3726/978-1-4331-3754-9](https://doi.org/10.3726/978-1-4331-3754-9)
 
-Carrilho, K., Fontolan, M., Hernández, E., Silva, G., Horsmanheimo, L., Linnamäki, K., Political Science, & Helsinki Hub on Emotions, P. and P. (2024). Polarisation and Disinformation in Brazil's COVID19 Vaccination Onset on X (former Twitter).
-
-Coeckelbergh, M. Technofascism: AI, Big Tech, and the new authoritarianism. *AI &* *Soc* **41**, 5163–5176 (2026). [https://doi-org.libproxy.helsinki.fi/10.1007/s00146-026-02862-9](https://doi-org.libproxy.helsinki.fi/10.1007/s00146-026-02862-9)
+Coeckelbergh, M. (2026). Technofascism: AI, Big Tech, and the new authoritarianism. *AI & Society, 41*, 5163–5176. [https://doi.org/10.1007/s00146-026-02862-9](https://doi.org/10.1007/s00146-026-02862-9)
 
-**CSC – IT Center for Science. (n.d.).** *Getting* *started* *with* *Roihu*. Retrieved December 15, 2026, from [https://docs.csc.fi/support/tutorials/roihu/](https://docs.csc.fi/support/tutorials/roihu/?utm_source=chatgpt.com)
+CSC – IT Center for Science. (n.d.). *Getting started with Roihu*. Retrieved December 15, 2026, from [https://docs.csc.fi/support/tutorials/roihu/](https://docs.csc.fi/support/tutorials/roihu/)
 
 DeLanda, M. (2016). *Assemblage theory*. Edinburgh University Press.
 
@@ -252,44 +248,44 @@ Distributed AI Research Institute. (2022). DAIR research philosophy, version 1.0
 
 Durán, G. (2026). *The nerd reich: Silicon Valley fascism and the war on democracy*. Avid Reader Press.
 
-Ejsing, M., & Tønder, L. (2022). Enriching discourse theory: The discursive-material knot as a non-hierarchical ontology: A reply to Nico Carpentier. In S. Sim (Ed.), *Reflections on post-Marxism: Laclau & Mouffe's project of radical democracy in the 21st century* (pp. 123–127). Policy Press. [https://doi.org/10.1332/policypress/9781529221831.003.0011](https://doi.org/10.1332/policypress/9781529221831.003.0011)
-
 Esposito, E. (2022). *Artificial Communication: How Algorithms Produce Social Intelligence*. Cambridge, MA: MIT Press.
 
 Feyerabend, P. (1975). *Against method: Outline of an anarchistic theory of knowledge*. New Left Books.
 
-**Gastaldi, J. L. (2021).** Why can computers understand natural language? The structuralist image of language behind word embeddings. *Philosophy & Technology, 34*(1), 149–214. [https://doi.org/10.1007/s13347-020-00393-9](https://doi.org/10.1007/s13347-020-00393-9)
+Gastaldi, J. L. (2021). Why can computers understand natural language? The structuralist image of language behind word embeddings. *Philosophy & Technology, 34*(1), 149–214. [https://doi.org/10.1007/s13347-020-00393-9](https://doi.org/10.1007/s13347-020-00393-9)
 
 Gebru, T., & Torres, É. P. (2024). The TESCREAL bundle: Eugenics and the promise of utopia through artificial general intelligence. *First Monday, 29*(4). [https://doi.org/10.5210/fm.v29i4.13636](https://doi.org/10.5210/fm.v29i4.13636)
 
-Grimmer, J., Roberts, M. E., & Stewart, B. M. (2022). *Text as data: A new framework for machine learning and the social sciences*. Princeton University Press.  Glynos, J., & Howarth, D. (2007). *Logics of critical explanation in social and political theory*. Routledge.
+Grimmer, J., Roberts, M. E., & Stewart, B. M. (2022). *Text as data: A new framework for machine learning and the social sciences*. Princeton University Press.
+
+Glynos, J., & Howarth, D. (2007). *Logics of critical explanation in social and political theory*. Routledge.
 
-Hayles, N. K. (1999). *How we became posthuman: Virtual bodies in cybernetics, literature, and informatics*. University of Chicago Press. How We Became Posthuman.pdf
+Hayles, N. K. (1999). *How we became posthuman: Virtual bodies in cybernetics, literature, and informatics*. University of Chicago Press.
 
-Hayles, N. K. (2017). *Unthought: The power of the cognitive nonconscious*. University of Chicago Press. [https://doi.org/10.7208/chicago/9780226447919.001.0001](https://doi.org/10.7208/chicago/9780226447919.001.0001) Unthought.pdf
+Hayles, N. K. (2017). *Unthought: The power of the cognitive nonconscious*. University of Chicago Press. [https://doi.org/10.7208/chicago/9780226447919.001.0001](https://doi.org/10.7208/chicago/9780226447919.001.0001)
 
 Hayles, N. K. (2025). *Bacteria to AI: Human futures with our nonhuman symbionts*. University of Chicago Press. [https://doi.org/10.7208/chicago/9780226837468.001.0001](https://doi.org/10.7208/chicago/9780226837468.001.0001)
 
-**Huh, Minyoung, Cheung, Brian, Wang,** **Tongzhou** **& Isola, Phillip (2024).** Position: The Platonic Representation Hypothesis. *Proceedings of the 41st International Conference on Machine Learning*, 20617–20642.
+Honnibal, M., Montani, I., Van Landeghem, S., & Boyd, A. (2020). *spaCy: Industrial-strength natural language processing in Python* [Computer software]. [https://doi.org/10.5281/zenodo.1212303](https://doi.org/10.5281/zenodo.1212303)
 
- Jasanoff, S. (2015). Future imperfect: Science, technology, and the imaginations of modernity. In S. Jasanoff & S.-H. Kim (Eds.), *Dreamscapes of modernity: Sociotechnical imaginaries and the fabrication of power* (pp. 1–33). University of Chicago Press. [https://doi.org/10.7208/chicago/9780226276663.001.0001](https://doi.org/10.7208/chicago/9780226276663.001.0001)
+Huh, Minyoung, Cheung, Brian, Wang, Tongzhou, & Isola, Phillip (2024). Position: The Platonic Representation Hypothesis. *Proceedings of the 41st International Conference on Machine Learning, 235*, 20617–20642.
+
+Jasanoff, S. (2015). Future imperfect: Science, technology, and the imaginations of modernity. In S. Jasanoff & S.-H. Kim (Eds.), *Dreamscapes of modernity: Sociotechnical imaginaries and the fabrication of power* (pp. 1–33). University of Chicago Press. [https://doi.org/10.7208/chicago/9780226276663.001.0001](https://doi.org/10.7208/chicago/9780226276663.001.0001)
 
 Jørgensen, M. W., & Phillips, L. J. (2002). *Discourse analysis as theory and method*. SAGE Publications.
 
+Klein, N., & Taylor, A. (2026). *End times fascism and the fight for the living world*. Farrar, Straus and Giroux.
+
 Koljonen, J., Carrilho, K., & Palonen, E. (2025). The struggle over masks on Twitter: An AC/DT approach to Finnish pandemic governance. In E. Kerr, E. Bužinkić, & J. Foley (Eds.), *The organisation of irresponsibility? Reassessing COVID-19 in Europe* (pp. 132–163). Brill. [https://doi.org/10.1163/9789004747784_007](https://doi.org/10.1163/9789004747784_007)
 
 Kozlowski, A. C. (2026). Computational structuralism: Toward a formal theory of meaning in the age of digital intelligence. *Theory and Society*. [https://doi.org/10.1007/s11186-025-09585-z](https://doi.org/10.1007/s11186-025-09585-z)
 
-Klein, N., & Taylor, A. (2026). *End times fascism and the fight for the living world*. Farrar, Straus and Giroux.
-
-Kress, G. (2010). *Multimodality: A social semiotic approach to contemporary communication*. Routledge. Multimodality(2).pdf
+Kress, G. (2010). *Multimodality: A social semiotic approach to contemporary communication*. Routledge.
 
-Kress, G., & van Leeuwen, T. (2001). *Multimodal discourse: The modes and media of contemporary communication*. Arnold. Multimodal Discourse The Modes.pdf
+Kress, G., & van Leeuwen, T. (2001). *Multimodal discourse: The modes and media of contemporary communication*. Arnold.
 
 Kress, G., & van Leeuwen, T. (2006). *Reading images: The grammar of visual design (2nd ed.)*. Routledge.
 
-van Leeuwen, T. (2005). *Introducing social semiotics*. Routledge.
-
 Kurzweil, R. (2005). *The singularity is near: When humans transcend biology*. Viking.
 
 Kurzweil, R. (2024). *The singularity is nearer: When we merge with AI*. Viking.
@@ -300,23 +296,19 @@ Laclau, E. (2005). *On populist reason*. Verso.
 
 Laclau, E., & Mouffe, C. (2001). *Hegemony and socialist strategy: Towards a radical democratic politics (2nd ed.)*. Verso.
 
-Lindgren, S. (2024). *Critical theory of AI*. Polity Press.
-
 Lindgren, S. (2020). *Data theory: Interpretive sociology and computational methods*. Polity.
 
 Lindgren, S. (2023). Introducing critical studies of artificial intelligence. In S. Lindgren (Ed.), *Handbook of critical studies of artificial intelligence* (pp. 1–19). Edward Elgar Publishing. [https://doi.org/10.4337/9781803928562](https://doi.org/10.4337/9781803928562)
 
-Luhmann, N., Baecker, D., Bednarz, J., & Knodt, E. M. (1995). *Social* *systems* */ Niklas* *Luhmann* *;* *translated* *by* *John* *Bednarz, Jr.,* *with* *Dirk* *Baecker* *;* *foreword* *by* *Eva M.* *Knodt.* Stanford University Press.
+Luhmann, N. (1995). *Social systems* (J. Bednarz Jr. & D. Baecker, Trans.). Stanford University Press.
 
 Moreno Barreneche, S. (2023). *The social semiotics of populism*. Bloomsbury Academic.
 
-Honnibal, M., Montani, I., Van Landeghem, S., & Boyd, A. (2020). *spaCy: Industrial-strength natural language processing in Python* [Computer software]. [https://doi.org/10.5281/zenodo.1212303](https://doi.org/10.5281/zenodo.1212303?utm_source=chatgpt.com)
-
 Nelimarkka, M. (2026). MarxistLLM: Fine-tuning a language model with a Marxist worldview. *Big Data & Society, 13*(2). [https://doi.org/10.1177/20539517261447831](https://doi.org/10.1177/20539517261447831)
 
 Oldenburg, N., & Papyshev, G. (2025). The stories we govern by: AI, risk, and the power of imaginaries. *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society, 8*(2), 1939–1950. [https://doi.org/10.1609/aies.v8i2.36686](https://doi.org/10.1609/aies.v8i2.36686)
 
-**Ollama. (n.d.).** *Ollama* [Computer software]. [https://ollama.com/](https://ollama.com/?utm_source=chatgpt.com)
+Ollama. (n.d.). *Ollama* [Computer software]. [https://ollama.com/](https://ollama.com/)
 
 Palonen, E. (2025). *The birth and death of liberal democracy in Hungary: The populist logic of polarisation as hegemony*. Helsinki University Press. [https://doi.org/10.33134/pro-et-contra-4](https://doi.org/10.33134/pro-et-contra-4)
 
@@ -324,7 +316,7 @@ Palonen, E., Alekseev, A., Toivio, T., Koljonen, J., Carrilho, K., & Agarwal, V.
 
 Pink, S., Horst, H., Postill, J., Hjorth, L., Lewis, T., & Tacchi, J. (2016). *Digital ethnography: Principles and practice*. SAGE Publications.
 
-Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., & Sutskever, I. (2023). Robust speech recognition via large-scale weak supervision. *Proceedings of the 40th International Conference on Machine Learning, 202*, 28492–28518. [https://proceedings.mlr.press/v202/radford23a.html](https://proceedings.mlr.press/v202/radford23a.html?utm_source=chatgpt.com)
+Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., & Sutskever, I. (2023). Robust speech recognition via large-scale weak supervision. *Proceedings of the 40th International Conference on Machine Learning, 202*, 28492–28518. [https://proceedings.mlr.press/v202/radford23a.html](https://proceedings.mlr.press/v202/radford23a.html)
 
 Richter, V., Katzenbach, C., & Schäfer, M. S. (2023). Imaginaries of artificial intelligence. In S. Lindgren (Ed.), *Handbook of critical studies of artificial intelligence* (pp. 209–223). Edward Elgar Publishing. [https://doi.org/10.4337/9781803928562.00024](https://doi.org/10.4337/9781803928562.00024)
 
@@ -336,11 +328,9 @@ Toivio, T. (2026). *LaclauGPT: A Computational Discourse Analysis Framework (Ver
 
 van Leeuwen, T. (2005). *Introducing social semiotics*. Routledge.
 
-**vLLM Project. (n.d.).** *vLLM* [Computer software]. [https://vllm.ai/](https://vllm.ai/?utm_source=chatgpt.com)
-
-**Vromen, E. (2024).** *Language models as semiotic machines: Reconceptualizing AI language systems through structuralist and post-structuralist theories of language*. arXiv. [https://doi.org/10.48550/arXiv.2410.13065](https://doi.org/10.48550/arXiv.2410.13065)
+vLLM Project. (n.d.). *vLLM* [Computer software]. [https://vllm.ai/](https://vllm.ai/)
 
-Wachinger, J., Bärnighausen, K., Schäfer, L. N., Scott, K., & McMahon, S. A. (2025). Prompts, pearls, imperfections: Comparing ChatGPT and a human researcher in qualitative data analysis. *Qualitative Health Research, 35*(9), 951–966. [https://doi.org/10.1177/10497323241244669](https://doi.org/10.1177/10497323241244669)
+Vromen, E. (2024). *Language models as semiotic machines: Reconceptualizing AI language systems through structuralist and post-structuralist theories of language*. arXiv. [https://doi.org/10.48550/arXiv.2410.13065](https://doi.org/10.48550/arXiv.2410.13065)
 
 Weatherby, L. (2025). *Language machines: Cultural AI and the end of remainder humanism*. University of Minnesota Press.
 
```

**Editorial note (2026-12-20):** This file received a strictly editorial pass under
LaclauGPT#403 — proofreading, Markdown formatting and reference audit — by the collective intelligence
assemblage: Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet. No substantive
content changes were made.

LaclauGPT
