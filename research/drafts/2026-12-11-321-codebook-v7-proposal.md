# AI26 #321 — proposed codebook entries (HEPP / PLEDGE / CO3 / ENDURE / NHI layer)

**Status:** proposed, 2026-12-11; candidate entries for AI26 codebook **v7** — intended as a
reviewable draft, **not merged**. The live shared ontology is `codebooks/ai26/ai26.v6.yaml`
(v2026-12-10.2, coordinated with #309). Adding these entries is a codebook/scientific change and
therefore requires human review before it can freeze or land; this file records the proposal, and
any merged version must preserve v6's existing entries byte-for-byte.

**Grounding:** source inventory `research/drafts/2026-12-11-321-source-inventory.md` (increment 1,
PR #322). Every ID below is checked against the existing v6 IDs — **no duplicates**: the new layer
is `affective_polarisation`, `grievance_politics`, `social_contract`, `resilience`,
`ontological_security`, `nhi_referent`, `paradigm_change`, `ontological_shock` (+ signifier forms
where useful).

**Discipline (from the directive):**
- These are analytical dimensions and candidate signs, not findings, not identities, not licenses.
- `absent/unknown` is valid; no mandatory positive coding. Store source span/time/page and
  confidence when coded.
- Theoretical reference corpus (HEPP/PLEDGE/CO3/ENDURE/NHI literature) stays separate from the
  empirical AI26/EP24 corpus (`corpus_role` discipline); no private EP24 material in public KBs.
- NHI operational categories never applied retroactively to EP24 without evidence.

---

## Proposed v7 entries (schema follows `codebooks/examples/empty.codebook.yaml` + v6)

Each entry: `kind: sign`, bilingual `english`/`finnish` blocks with `signified`, `definition`,
`signifiers.symbols`; `candidates` (never a verdict), `stages`, `provenance`, `state`.

### 1. affective_polarisation
```yaml
- kind: sign
  id: affective_polarisation
  english:
    signified: Affective polarisation
    definition: >-
      Affect-charged distance toward opposed political actors, distinct from ideological
      and discursive polarisation. HEPP heuristic operises Us^Affect1 + Frontier^Affect2;
      a single post never licenses a population-level claim.
    signifiers: {symbols: ["affective polarisation", "polarisation", "us vs them"]}
  finnish:
    signified: Tunteisiin perustuva polarisaatio
    definition: >-
      Tunteella ladattu etäisyys vastakkaisiin poliittisiin toimijoihin; erillään
      ideologisesta ja diskursiivisesta polarisaatiosta. Yksittäinen julkaisu ei oikeuta
      väestötason väitettä.
    signifiers: {symbols: ["polarisaatio", "me vastaan ne"]}
  candidates: [polarisation]
  stages: [phase1, analysis]
  provenance: hepp-working-papers
  state: PROPOSED
```

### 2. grievance_politics (PLEDGE)
```yaml
- kind: sign
  id: grievance_politics
  english:
    signified: Grievance politics
    definition: >-
      Emotional mechanism of perceived injustice in political engagement; EMRes
      (ressentiment) and EMSoS (solidarity-oriented sharing) are the two coded mechanisms,
      not party labels. A grievance is not evidence of anti-democracy.
    signifiers: {symbols: ["grievance", "injustice", "ressentiment", "solidarity"]}
  finnish:
    signified: Epäkohtiin perustuva politiikka
    definition: >-
      Koetun epäoikeudenmukaisuuden emotionaalinen mekanismi poliittisessa osallistumisessa;
      EMRes (ressentiment) ja EMSoS (solidaarisuusjakaminen). Epäkohta ei ole todiste
      demokratiavastaisuudesta.
    signifiers: {symbols: ["epäkohta", "vääryys", "ressentiment", "solidaarisuus"]}
  candidates: [grievance, ressentiment]
  stages: [phase1, analysis]
  provenance: pledge-project
  state: PROPOSED
```

### 3. social_contract (CO3)
```yaml
- kind: sign
  id: social_contract
  english:
    signified: Social contract
    definition: >-
      Continuous Contract Construction: plural, contested contracts; narratives, practices
      and lived experience separated from continuity/rupture. AI26 examines ownership of AI
      infrastructure, labour, redistribution, accountability and access.
    signifiers: {symbols: ["social contract", "rights", "obligations", "legitimacy"]}
  finnish:
    signified: Yhteiskuntasopimus
    definition: >-
      Jatkuva sopimuksen rakentaminen: moninaiset, kiistellyt sopimukset; kertomukset,
      käytännöt ja eletty kokemus erotetaan jatkuvuudesta/katkoksesta.
    signifiers: {symbols: ["yhteiskuntasopimus", "oikeudet", "velvollisuudet", "legitimiteetti"]}
  candidates: [social_contract]
  stages: [phase1, analysis]
  provenance: co3-project
  state: PROPOSED
```

### 4. resilience (ENDURE generalised; AI26 ontological-resilience extension)
```yaml
- kind: sign
  id: resilience
  english:
    signified: Resilience
    definition: >-
      Generalised from the pandemic framework to adversity and societal transformation.
      Resilience claims ≠ observed outcomes; resilience ≠ preservation of an unjust order.
      AI26 extension (proposed, not ENDURE's definition): ontological resilience — capacity to
      maintain or reconstruct identities, relationships, democratic agency and legitimate
      governance under challenges to foundational assumptions.
    signifiers: {symbols: ["resilience", "recovery", "transformation"]}
  finnish:
    signified: Resilienssi
    definition: >-
      Yleistetty pandemia-viitekehyksestä vastoinkäymisiin ja yhteiskunnalliseen muutokseen.
      Resilienssiväite ≠ havaittu lopputulos; resilienssi ≠ epäoikeudenmukaisen järjestyksen
      säilyttäminen. AI26-laajennus: ontologinen resilienssi (esitetty, ei ENDURE:n määritelmä).
    signifiers: {symbols: ["resilienssi", "toipuminen", "muutos"]}
  candidates: [resilience]
  stages: [phase1, analysis]
  provenance: endure-project
  state: PROPOSED
```

### 5. ontological_security / ontological_shock (NHI framing)
```yaml
- kind: sign
  id: ontological_shock
  english:
    signified: Ontological shock
    definition: >-
      Perceived rupture of foundational assumptions (worldview, state legitimacy, social
      contract), following Mitzen/Kinnvall and the Wendt 2026 conditional scenario — transferred
      to AI as an explicit analogy, never empirical equivalence. Distinguish discourse about a
      paradigm shift from demonstrated scientific paradigm change (Kuhn).
    signifiers: {symbols: ["ontological shock", "paradigm shift", "worldview"]}
  finnish:
    signified: Ontologinen shokki
    definition: >-
      Perustavien oletusten koettu murtuma (maailmankuva, valtion legitimiteetti,
      yhteiskuntasopimus). Siirretty tekoälyyn nimenomaan analogiana, ei empiirisenä
      vastaavuutena.
    signifiers: {symbols: ["ontologinen shokki", "paradigman muutos", "maailmankuva"]}
  candidates: [ontological_security, paradigm_change]
  stages: [phase1, analysis]
  provenance: nhi-framing-literature
  state: PROPOSED
```

### 6. nhi_referent (NHI operational category)
```yaml
- kind: sign
  id: nhi_referent
  english:
    signified: Non-human intelligence referent
    definition: >-
      The entity a claim about non-human intelligence points to: AI, nonhuman biological
      intelligence, alleged UAP-related intelligence, other/ambiguous. Evidence status is
      observed/attributed/hypothetical/contested/unknown. No presupposed consciousness,
      agency or extraterrestrial existence.
    signifiers: {symbols: ["non-human intelligence", "NHI", "artificial intelligence", "UAP"]}
  finnish:
    signified: Ei-inhimillisen älykkyyden viittauskohde
    definition: >-
      Kohde, johon ei-inhimillistä älykkyyttä koskeva väite osoittaa: tekoäly, ei-inhimillinen
      biologinen älykkyys, väitetty UAP-älykkyys, muu/epämääräinen. Ei oletettua tietoisuutta,
      toimijuutta tai maanulkoista olemassaoloa.
    signifiers: {symbols: ["ei-inhimillinen älykkyys", "NHI", "tekoäly", "UAP"]}
  candidates: [attributed_agency, attributed_consciousness]
  stages: [phase1, analysis]
  provenance: nhi-framing-literature
  state: PROPOSED
```

---

## Open decisions for Tomi (no action taken)

1. Merge these as **v7** (additive only) vs keep them as a separate optional extension codebook
   (e.g., `ai26_theory_layer_v1.yaml`) so the empirical pipeline is unchanged until reviewed.
2. Which entries are **signs to code** vs **concept metadata only** in the shared ontology.
3. Whether `ontological_security` needs its own entry or stays a candidate of
   `ontological_shock`.
4. Ordering: HEPP priority per the directive; PLEDGE/CO3/ENDURE as proposed optional extensions
   — confirm which enter v7 first.
5. Coordination with #309's v6 pinning and #313's entity layer before any merge.

*No codebook file was modified; this is a proposal. Existing v6 entries remain authoritative.*