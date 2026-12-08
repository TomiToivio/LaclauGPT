# R2 — proposal for `THEORY.md`: reframed object, Neo-Marxist register, double observation

**Status:** proposed, 2026-12-08; agent proposal for Tomi. Deliverable for phase **R2** of
[#224](https://github.com/TomiToivio/LaclauGPT/issues/224).

**This file edits nothing.** `THEORY.md` is untouched; every insert below is written out in full so
it can be accepted, amended or rejected wholesale. Tomi owns the file and the decision.

**Anchor:** `THEORY.md` at `main`, read 2026-12-08 (604 lines, 18 sections). Quoted current text is
exact.

---

## 0. What changes, in one paragraph

`THEORY.md` currently opens from a post-foundational, relational account of politics and treats
political economy only as context (the Luhmann introduction is even marked *"not an operational
method"*). The reframe makes the **object** wider — far-right populism inside technofeudal
cybercapitalism, with AI as one theme — and adds a **second observational level**. The minimal
honest edit is therefore three inserts and one amendment: a sub-section stating the object, a
sub-section stating the double observation, a translation table between the three registers, and a
narrowed Luhmann sentence. Nothing in §2–§13 (discourse theory, Palonen, method translation) needs
to move: the Laclauan apparatus is still the coding grammar; it stops being the whole theory.

## 1. Where the change lands

| # | Location | Operation | Effect |
|---|---|---|---|
| A | end of `## 1. Theoretical orientation` | **new `### 1.1`** | states the object and the three registers |
| B | after A | **new `### 1.2`** | states first-order / second-order observation and the coding consequence |
| C | inside B | **new `### 1.3`** | translation rules between registers |
| D | `## Purpose`, the Luhmann sentence | **one-clause amendment** | allows the optional second-order layer without making systems theory the ontology |
| E | `## 14. Machine-readable concept registry` | **five registry entries** | political-economy and observation concepts become citable objects |
| F | `## 15. Theory invariants for code and agents` | **three invariants** | the new concepts become guards, not adjectives |

No section is renumbered: 1.1–1.3 sit inside §1, which is the only place that changes its meaning.

## 2. Insert A — `### 1.1 The object of the study`

> ### 1.1 The object of the study
>
> The study's object is **far-right populism inside technofeudal cybercapitalism**, not AI as such.
> AI is one theme of that formation — currently the most visible one — and the analysis asks how
> the political economy of AI is articulated into populist chains of equivalence, and how a national
> political system observes a global reordering it does not control.
>
> Three registers are in play, and they are not interchangeable:
>
> - **Neo-Marxist political economy** names the constraints and the stakes: rent, ownership,
>   infrastructure, dependency, extraction. It explains why some articulations are available and
>   others are expensive.
> - **Post-Marxist discourse theory** (Laclau, Mouffe; Palonen's operationalisation) explains the
>   articulation: how demands are linked, how a frontier is drawn, how a particularity comes to
>   stand for a totality.
> - **Systems theory** (Luhmann) explains the observer: which distinctions a social system uses, and
>   what it cannot see.
>
> A claim must say which register is speaking. Political economy may not be read off a text by
> vocabulary alone; discourse analysis may not assert a material relation it has not evidenced;
> systems theory may not be used as a synonym for "context".
>
> Technofeudalism is treated as a **hypothesis actors articulate and scholarship proposes**, not as
> an established periodisation. The corpus can show that a technofeudal imaginary is
> articulated; it cannot show that the economy has become feudal.

## 3. Insert B — `### 1.2 Double observation`

> ### 1.2 Double observation
>
> Global events — the accelerationist programme, far-right realignment, the concentration of compute
> and data — are observed **first-order** by political actors: they see *what is happening*. The
> analysis observes **second-order** how Finnish society and politics observe those events: which
> distinctions they use, which communications connect to which, and what their use of distinctions
> makes invisible.
>
> The consequence for coding is concrete. An utterance is not only classified by what it claims about
> AI; the analysis also reconstructs the **distinction** it operates with — friend/enemy, us/them,
> security/opportunity, national/global, growth/extraction, legality/expediency — and the **system
> code** through which an institution processes it (power, law, security, economy, science).
>
> Three rules follow:
>
> 1. **Non-connection is data.** A theme that fails to become connectable in a system — a proposal
>    with no decision attached, a risk with no addressee — is recorded as a non-connection, not as
>    missing material.
> 2. **The observer is inside the observation.** The study's own distinctions (arena, formation,
>    frontier) are historical artefacts too; they must be stated, not naturalised.
> 3. **The two levels are not merged.** Second-order coding applies to institutional text
>    (parliamentary, ministerial, party programme) and is recorded in its own fields. It does not
>    replace Laclauan formation coding and must not be summed into it.

## 4. Insert C — `### 1.3 Translation rules between registers`

> ### 1.3 Translation rules between registers
>
> | From → to | Permitted move | Forbidden move |
> |---|---|---|
> | Political economy → discourse | identify the *stake* an articulation refers to (rent, dependency, ownership), with the passage that names it | inferring an actor's class position from the articulation, or the articulation from the position |
> | Discourse → political economy | show that a demand is articulated with a material stake and travels across arenas | treating a shared vocabulary as evidence that a material relation exists |
> | Either → systems theory | state which distinction or code the communication uses, and what it excludes | using "system" or "environment" as decoration, or as a causal explanation without mechanism |
> | Systems theory → either | explain why an articulation was connectable or not in a given system | claiming that functional differentiation *determines* the discourse |
>
> The registers may contradict each other. That contradiction is a **finding** and is reported as
> such; it is not resolved by choosing the most convenient register per paragraph.

## 5. Amendment D — the existing Luhmann sentence

Current text (exact, `## Purpose`):

> The Baraldi–Corsi–Esposito keyword introduction to Luhmann is cited as a Stage 3 concept map; it
> supplies vocabulary for the comparison, not an operational method.

Proposed replacement:

> The Baraldi–Corsi–Esposito keyword introduction to Luhmann is cited as a Stage 3 concept map; it
> supplies vocabulary for the comparison and for the **optional second-order observation layer**
> described in §1.2, not an ontology for the discourse-analytic core: that layer codes two
> distinctions in institutional text, is recorded in its own fields, and is never merged into
> Laclauan formation coding.

Why an amendment rather than a contradiction: as written, the sentence would forbid §1.2. The
replacement keeps its original force (no systems ontology, no operationalisation of Luhmann's
apparatus) while allowing the narrow coding layer the reframe needs.

## 6. Insert E — five registry entries for `## 14`

Registered like the existing entries, with `requires` and `rejects` so the code cannot use them as
adjectives:

```yaml
  technofeudalism:
    id: PE_TECHNOFEUDALISM
    level: interpretation
    definition: hypothesis that rent from control of digital infrastructure, not profit from production, organises accumulation
    requires: [articulated_claim, named_mechanism]
    rejects: [periodisation_assertion, vocabulary_only]
    primary_sources: [varoufakis_2023, couldry_mejias_2019]

  data_colonialism:
    id: PE_DATA_COLONIAL
    level: document
    definition: relation in which human activity is appropriated as data under asymmetric control and value capture
    requires: [appropriation, asymmetry_of_power_or_ownership, value_capture]
    rejects: [mere_mention_of_data, consent_framed_sharing, analogy_without_relation]
    primary_sources: [couldry_mejias_2019, mohamed_png_isaac_2020]

  protocol_control:
    id: PE_PROTOCOL
    level: interpretation
    definition: control exercised through technical standards that decide what may connect, be addressed and be routed
    requires: [standard_or_protocol_referenced, control_effect_stated]
    rejects: [decentralisation_as_freedom, network_as_absence_of_power]
    primary_sources: [galloway_2004]

  dependency_tier:
    id: PE_DEPENDENCY_TIER
    level: corpus
    definition: position of an actor or country in a tiered data economy (global, meso, local) with asymmetric control over infrastructure
    requires: [tier_evidence, relation_between_tiers]
    rejects: [geographic_shortcut, development_stage_typology]
    primary_sources: [hung_2024]

  second_order_observation:
    id: ST_OBSERVATION_2
    level: document_institutional
    definition: reconstruction of the distinction and system code through which an institution observes an event
    requires: [distinction_reconstructed, code_identified, institutional_text]
    rejects: [psychological_inference, opinion_classification, merging_with_formation_coding]
    primary_sources: [luhmann_1995, baraldi_corsi_esposito_2021]
```

Two notes on the entries. `technofeudalism` is registered at `interpretation` level, not
`document`: it cannot be coded from a single passage as a fact, only as an articulated claim.
`dependency_tier` is `corpus` level because a tier is a relation between records, not a property of
one.

## 7. Insert F — three invariants for `## 15`

> - **Political-economy concepts require their test.** A record may carry `data_colonialism` only
>   when the passage satisfies appropriation, asymmetry and value capture; `technofeudalism` only as
>   an articulated claim with a named mechanism. Vocabulary alone never satisfies either.
> - **Second-order codes are separate and abstain.** `second_order_observation` is coded only on
>   institutional text, in its own field, with `abstain` available and expected when the distinction
>   cannot be reconstructed from the passage. It is never aggregated with formation labels.
> - **Registers may not silently switch.** Every empirical claim in an analysis output names its
>   register; a paragraph that moves from political economy to discourse without marking the move
>   is a defect, not a synthesis.

## 8. What this may not license

- **Economism.** Reading an actor's articulation off their class position, or treating the
  political economy as the hidden truth of which discourse is the symptom. Laclau was written
  against precisely this, and the translation table forbids it.
- **Discursive idealism.** Treating technofeudalism as one more story, or a document's mention of
  rent as evidence that rent extraction occurs.
- **Luhmann as decoration.** If the second-order layer does not change what is coded, it should be
  deleted rather than cited.
- **"Fascist mess" as an epithet.** The phrase may organise the study's intuition; it may not appear
  as a finding. If far-right populism is to be measured, it needs a definition and an operational
  boundary (§R4), not an adjective.

## 9. Effects on the rest of `THEORY.md`

- §2–§13: unchanged. Articulation, nodal points, frontier, Palonen's formula and the method
  translation stay the coding grammar.
- §14: five entries (E). The existing `not_equivalent_to` discipline is reused.
- §15: three invariants (F).
- §16–§18: no text change; §17's source-to-implementation map gains nothing until R3 proposes
  codebook fields, which is a separate document.

## 10. What this does not establish

- It does not establish that far-right populism is the right frame for the corpus; that is Tomi's
  decision (§9.1 of #224), and it is prior to any coding.
- It does not decide whether Luhmann is a full empirical layer or a governing meta-section
  (#224 §9.3). This proposal is written to work under the *narrower* answer; if Tomi chooses the
  fuller layer, §1.2 needs expansion, not a rewrite.
- It does not add a source, a dataset or a codebook field. Those are R3 and, if approved, the
  Collection decision in #224 §13.
