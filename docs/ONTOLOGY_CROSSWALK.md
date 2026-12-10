# Ontology crosswalk: reuse first, own only what is ours (issue #259)

`schemas/ontology_crosswalk.v1.yaml` maps every term in `schemas/laclaugpt-rdf-profile.ttl` to an
external vocabulary or to a stated reason for staying local. `scripts/verify_ontology_crosswalk.py`
checks it, and CI runs the check, so the profile cannot grow a term that nobody owns.

```bash
python scripts/verify_ontology_crosswalk.py
# crosswalk laclaugpt-crosswalk-2026-12-09: 39 terms (12 mapped, 27 local with a stated reason),
# 5 explicit non-equivalences
```

## The rule, in one line

**Reuse an external term when it means the same thing; declare a local term when nothing external
means it; never claim equivalence for a term that is the project's contribution.**

That third clause is the one that matters. A vocabulary that maps `laclaugpt:Antagonism` to some
generic `conflict` predicate has not integrated anything — it has deleted the distinction the pipeline
exists to make.

## The imported set, and nothing else

Eleven namespaces, each with a stated job. An addition has to argue against the purpose, not merely be
plausible.

| Prefix | Vocabulary | What it does here |
|---|---|---|
| `skos` | SKOS | controlled vocabularies, preferred labels, broader/narrower |
| `prov` | PROV-O | runs, generation, attribution — every analytical object's provenance |
| `oa` | Web Annotation | evidence spans and selectors: text quote, time range, image region |
| `time` | OWL-Time | intervals, instants, ongoing periods |
| `geosparql` | GeoSPARQL | spatial features and geometries (#843) |
| `dcterms` | Dublin Core Terms | titles, identifiers, dates, rights on sources |
| `schema` | schema.org | persons, organisations, places as published entities |
| `rdf` / `rdfs` / `owl` / `xsd` | RDF stack | graph primitives, labels, declarations, datatypes |

Deliberately **not** imported, with reasons recorded in the file: CIDOC-CRM, FRBR/LRM, SIOC, Akoma
Ntoso, and full upper ontologies (BFO, DOLCE). The short version: they each impose an apparatus —
custody, bibliography, forum structure, legislation, or a metaphysical commitment about continuants —
that would restructure our records around something other than discourse.

Akoma Ntoso deserves a note: it is the right tool for legislative *text*, and Finnish parliamentary
material will eventually need one. It is the wrong tool for the analytical vocabulary, so when that
layer arrives it arrives beside this profile, not inside it.

## What stays local, and why

`27 of 39` terms are local. That is not a failure to integrate; it is the theory being ours.

- **Contested concepts.** `Articulation`, `ChainOfEquivalence`, `Antagonism`, `DiscursiveFrontier` and
  the three signifier roles carry claims about identity change, blockage and partial fixation. No
  general ontology asserts them, and mapping them to generic relations erases exactly what Laclau and
  Mouffe established.
- **Roles, not types.** `NodalPointRole`, `EmptySignifierRole` and `FloatingSignifierRole` are
  assignments valid in one formation and not another. Encoding them as intrinsic classes would
  essentialise a signifier, which the theory forbids.
- **Method objects.** `Evidence`, `Observation` and `Reading` (Stage 1) and `Claim` and `Candidate`
  (Stage 2). `oa:Annotation` supplies the *structure* of an annotation, which is why `Evidence` and
  `Statement` are `subClassOf oa:Annotation` — but nothing external says "a reading must cite
  observations and carry an alternative", which is our method.
- **Review state and confidence.** Our `reviewState` is project policy; PROV records who asserted
  something, not whether a researcher accepted it.

## The five non-equivalences

These are written down because they are the mappings a reader will assume:

| Assumed mapping | Why it is wrong |
|---|---|
| Discourse Graphs `Claim` → `laclaugpt:Claim` | Theirs is a scholarly synthesis statement (layer 3); ours is an analysis candidate (layer 2). Same word, different object. |
| Discourse Graphs `supports` → `hasEquivalentMoment` | Evidential support is argumentative; equivalence is discursive. |
| Discourse Graphs `opposes` → `Antagonism` | Opposition is possible without a blocked identity; antagonism requires one. |
| `owl:sameAs` → `hasEquivalentMoment` | Chain equivalence preserves difference; `sameAs` asserts identity. |
| `skos:Concept` → `Signifier` | A controlled-vocabulary unit is not a contested signifier, though they often coincide. |

The verifier refuses an `equivalentClass` link for any term on the theoretical list, so this cannot be
reintroduced by a later convenience edit.

## Stage 1 and Stage 2 additions

Nothing external covers multimodal social semiotics: Kress and van Leeuwen's vocabulary has no
standard ontology, and the nearest general idea (a "mode of communication") is not formalised. So the
profile now declares `Evidence`, `Observation`, `Reading`, `SemioticResource`, `Mode`, `Claim` and
`Candidate`, each with a comment saying where the concept comes from and what it must not be confused
with. Two properties connect the levels: `hasObservation` and `supportedBy`.

These are additive; no existing term changed meaning, and the SHACL shapes are untouched.

## How to extend this

1. Add the term to `schemas/laclaugpt-rdf-profile.ttl`.
2. Add an entry to the crosswalk — either `target` + `relation`, or `local` + `reason`.
3. Run `python scripts/verify_ontology_crosswalk.py`. It fails on an unmapped term, on an unapproved
   prefix, on a `local` entry with no reason, and on `equivalentClass` for a theoretical term.

That is the whole process. There is no third step, and no registry to update by hand in two places.

## Editing note

This document is edited collaboratively by the collective intelligence: an assemblage of Tomi Toivio
(tomi.toivio@helsinki.fi) + LaclauGPT + Language + Internet.

LaclauGPT
