# Source inventory and ontology mapping — AI26 #321 (increment 1)

**Status:** proposed, 2026-12-11; agent source inventory + concept mapping for
[#321](https://github.com/TomiToivio/LaclauGPT/issues/321) (NGO arena, layered parliamentary
context, HEPP/PLEDGE/CO3/ENDURE, NHI framing). Doc-only: no code, no reprocessing, no validation
claims. Manuscript/canon untouched.

**Verification level per item:** `[landing page]` = checked on the linked page (title, series,
version, license status where shown); `[full text]` = full text read; `[to verify]` = cited from the
issue and not yet checked page-level in this increment. This is an initial inventory, not a
comprehensive full-text reading (the issue's own comment makes the same limit explicit).

---

## 1. HEPP — Helsinki Hub on Emotions, Populism and Polarisation

**Operational thesis (priority dimension):** rhetorical-performative, post-foundational populism;
heuristic *Populism = Us^Affect1 + Frontier^Affect2* (Palonen/Sumnercrantz).

| Source | Version / identifier | License / availability | Verification |
|---|---|---|---|
| HEPP hub (University of Helsinki) | — | public group pages | [landing page] |
| HEPP Working Paper Series | Vols 1–5; ISSN 2737-3657; HEPP5 (2025) incl. CO3-focused social-contract papers | open repository (Helda, hdl.handle.net/10138/337955) | [landing page] |
| Palonen (2020), *Populismin muoto, diskursiivisuus ja retoriikka* | article | researchportal (Finnish) | [to verify full text] |
| Palonen (2021), *Democracy vs. demography* | doi:10.1177/0725513620983686 | publisher | [to verify] |
| Nationalism, populism or peopleism? | doi:10.1111/nana.12920 | publisher | [to verify] |
| Protecting the future 'Us' | doi:10.1080/1472586X.2023.2249430 | publisher | [to verify] |

**Concept mapping (reuse existing ontology, do not duplicate):** `formula_of_populism_us`,
`formula_of_populism_frontier`, `equivalence`, `difference`, `nodal_point`, `floating_signifier`,
`affective_investment` already exist in the AI26 analysis vocabulary (PROPOSED_CONCEPTS.md,
step_05). The HEPP dimension mainly adds: `affective_polarisation` (as distinct from ideological
and discursive polarisation) and explicit two-sided affect coding. EN/FI labels:
`populism`/`populismi`, `polarisation`/`polarisaatio`, `affect`/`tunteet (affektit)`.

**Guardrails (proposal):** never infer population-level polarisation from one post; separate
nationalism from populism; Phase 1 records observable rhetorical/visual/sonic/embodied cues only,
Phase 2 interprets articulation.

## 2. PLEDGE — grievance politics

**Operational thesis:** EMRes (Emotional Mechanism of Ressentiment) and EMSoS (Emotional Mechanism
of Solidarity-Oriented Sharing); grievance politics as emotional mechanism, not party label.

| Source | Version / identifier | License / availability | Verification |
|---|---|---|---|
| PLEDGE Conceptual Framework | v1 (June 2025) | project site | [landing page] |
| PLEDGE Codebook | v1, living document; Zenodo record 15704254 (PDF download) | Zenodo (downloadable; exact license line to verify in record) | [landing page + Zenodo link confirmed] |
| PLEDGE project (cordis.eu/project/id/101132560) | Horizon Europe | public | [to verify] |

**Concept mapping:** add `grievance_politics`/`epäkohtiin_perustuva_politiikka`,
`ressentiment`/`ressentiment`, `solidarity`/`solidaarisuus`, `perceived_injustice`,
`attribution_of_responsibility`, `victimhood_narrative`, `collective_demand`. Map against the
existing `collective_subjects`, `demands`, `us/them` fields in the canonical analysis model — do not
create a second parallel grievance ontology.

**Guardrails (proposal):** a grievance is not evidence of anti-democracy; an isolated emotional
word is not evidence of a psychological mechanism; read the current authorized codebook's exact
criteria before implementation.

## 3. CO3 — social contracts

**Operational thesis:** Continuous Contract Construction; plural, contested social contracts;
narratives vs practices vs lived experience; continuity vs rupture.

| Source | Version / identifier | License / availability | Verification |
|---|---|---|---|
| CO3 project site | — | public | [landing page] |
| CO3 on CORDIS | id 101132631 | public | [landing page] |
| The European Social Contract — A Discursive Tool (doi:10.1111/eulj.70026) | journal article | publisher | [to verify] |

**Concept mapping:** add `social_contract`/`yhteiskuntasopimus`, `legitimacy`,
`inclusion_exclusion`, `distribution`, `institutional_trust`, `participation`,
`continuity_rupture`. AI26 extension: ownership of AI infrastructure, labour, redistribution,
accountability, access to collective intelligence.

**Guardrail (proposal):** distinguish a discursive claim about the social contract from an
observed contract; a proposed renegotiation is a claim, not a fact.

## 4. ENDURE — resilience (generalised)

**Operational thesis:** generalise the pandemic-specific framework to adversity and societal
transformation, preserving original historical context.

| Source | Version / identifier | License / availability | Verification |
|---|---|---|---|
| ENDURE project site | — | public | [landing page] |
| ENDURE outputs/publications page | — | public | [landing page] |
| HRZZ international-project note (project completed) | — | public | [landing page] |

**Concept mapping:** add `resilience`/`resilienssi`, `shock_stressor`, `affected_community`,
`vulnerabilities`, `unequal_impacts`, `adaptation`, `recovery`, `transformation`. AI26 extension
(proposal only, NOT ENDURE's own definition): *ontological resilience* = capacity to maintain or
reconstruct meaningful identities, relationships, democratic agency and legitimate governance under
challenges to foundational assumptions.

**Guardrails (proposal):** resilience claims ≠ observed outcomes; resilience ≠ preservation of an
unjust order; mark the AI26 "ontological resilience" extension as a proposed operational
definition, not ENDURE's.

## 5. AI26 NHI framing literature

**Thesis:** study ideological contestation over AI as non-human intelligence under posthumanism,
new materialism, speculative realism; heuristic AI = HUMAN + LLM + LANGUAGE + INTERNET; no
presupposed machine consciousness, autonomous agency, extraterrestrial existence, or single
metaphysics.

| Source | Version / identifier | License / availability | Verification |
|---|---|---|---|
| Wendt (2015), *Quantum Mind and Social Science* | book (Cambridge UP) | publisher | [to verify pages] |
| Wendt (2026), *The Last Humans* (academic.oup.com/book/63308) | book | publisher | [to verify] |
| Pasulka (2026), *The Others* (published 28 July) | book | publisher | [to verify] |
| Kuhn (1962), *The Structure of Scientific Revolutions* | book | standard | [known] |
| Mitzen (2006), Ontological Security in World Politics (doi:10.1177/1354066106067346) | article | publisher | [to verify] |
| Kinnvall & Mitzen (2020), Anxiety, fear, and ontological security | article (Cambridge) | publisher | [to verify] |
| Haraway, Hayles, Barad, Bennett, DeLanda, Braidotti | bibliography to verify | — | [to verify] |

**Operational categories (proposal):** `nhi_referent` (AI / nonhuman biological / alleged
UAP-related / other-ambiguous), `human_exceptionalism`, `attributed_agency` /
`attributed_consciousness` / `attributed_intelligence` / `attributed_life`, `evidence_status`
(observed/attributed/hypothetical/contested/unknown), `prior_worldview`, `perceived_anomaly`,
`proposed_replacement_worldview`, `claimed_rupture`, `affective_response`, `political_frontier`,
`legitimacy`, `ontological_shock`/`ontologinen_shokki`, `paradigm_change`/`paradigman_muutos` (with
Kuhn: distinguish scientific paradigm change from cultural worldview change).

**Guardrails (proposal):** NHI lens never applied retroactively to EP24 unless evidence warrants
it; Wendt/Pasulka claims are attributed/theoretical, not empirical premises; transfer of *The Last
Humans* to AI is an explicit analogy, never empirical equivalence.

---

## 6. Mapping discipline (used throughout)

- **Reuse before create:** every proposed ID above is checked against the existing ontology
  (`PROPOSED_CONCEPTS.md`, `codebooks/ai26` schema v1, canonical analysis fields). New entries are
  extensions, not parallel systems; concept IDs are versioned and multilingual (EN/FI).
- **Evidence labels:** each proposal carries evidence requirements and counterexamples; absent or
  unknown is a valid value; no mandatory positive coding.
- **Separate corpora:** the theoretical reference corpus (these sources) stays separate from the
  empirical AI26/EP24 data corpus; epistemic circularity is avoided by keeping the two roles
  explicit (`corpus_role`).
- **EP24 boundary:** no private EP24 material in public KBs or external APIs; validated only on
  authorized private samples, with separate validation samples and reported disagreements.

## 7. Next steps (not done here)

1. Full-text/page-level verification of the `[to verify]` items (licences, page locators, DOI
   metadata) and the PLEDGE Zenodo license line.
2. Draft the actual versioned codebook entries and source-registry additions — in a later increment
   of #321, coordinated with #313 (entity resolution) and #309 (research topics).
3. Decide with Tomi which theoretical dimensions enter the AI26 codebook v2 and in what order
   (HEPP priority; PLEDGE/CO3/ENDURE as proposed optional extensions).

---
*No manuscript text was modified; no code, dataset or canon change; no validation claimed. Sources
listed above were verified at the level marked. LaclauGPT*