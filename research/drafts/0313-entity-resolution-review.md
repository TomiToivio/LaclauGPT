# #313 — Entity resolution review and manuscript suggestions

**Status:** pending human review. **Prepared:** 2026-12-11. **Manuscript edit authorized:** no.
**Paper:** LaclauGPT_Ideological_Contestation_Over_AI.md, §§3.4, 4.2, 4.4.

## Review of A1–A6

- A1: accept the entity layer as a separate validation object, but avoid asserting that resolution is uniquely where interpretability is lost. Source segmentation, attribution and translation also matter.
- A2: qualify the cascade. An authority identifier must identify the mentioned referent, not merely a candidate with that name. A public fact must be corroborated and context-compatible. Exact labels can be ambiguous. A conflict at any tier blocks automatic resolution; do not fall through to a weaker tier. Distinguish no candidate, ambiguous, conflicting, insufficient context and privacy-restricted.
- A3: replace the blanket transliteration veto with review unless a verified scoped alias establishes identity. An acronym differing by one letter may be a typo or a distinct institution; never infer identity from spelling alone. Contrast order applies to propositions, not actor identity. Parentheses are evidence, not automatically a disqualifier. Actor, organization, role, ideology, and signifier are distinct kinds.
- A4: distinguish entity-link accuracy from clustering and theoretical coding. Report denominators, coverage and error by language, arena, entity type and decision method where sample sizes support it. Evaluate detection misses separately. Include unknown/NIL and ambiguous cases. Evaluate candidate recall separately from accepted link precision; compare automatic and human-assisted coverage. Use independent double annotation, adjudication, frozen registry/rules and a held-out sample grouped by source/actor as appropriate. Never treat synthetic unit tests as empirical validation.
- A5: preserve the distinction between authorized preservation, secondary use and release; record decisions privately. Do not imply that consent is always the applicable legal basis or that every political mention identifies a person's political opinion. Metadata disclosure is separately reviewed.
- A6: distinguish source observation, measurement, candidate interpretation, confirmed interpretation and research claim under the canonical contract. Human acceptance of an identity link does not confirm an ideological interpretation.

## Suggested manuscript wording (comments only)

§3.4, stage 4, currently begins “Match recurring names and expressions to a persistent codebook.” Suggested clarification for the author: actor reference resolution and the analysis of signification are separate operations. Preserve the source expression and its attributed context even when a reviewed identity link connects it to a registry entry. Lexical similarity proposes candidates; it does not establish identity or equivalential articulation. The same expression may perform different political functions, and different expressions may refer to the same actor.

§4.2: evaluate the identity layer separately, recording missed mentions, incorrect links, unresolved mentions and clustering errors. Report coverage alongside conditional precision, and separate candidate retrieval, automatic decisions and reviewed decisions. Evaluate theoretical interpretations independently.

§4.4: separately document permission to preserve, reuse and disclose source material and derived annotations. Release only disclosure-reviewed artifacts, with provenance and epistemic/review status intact.

## Evidence and limits

Reviewed issue #313, the current manuscript, AGENTS.md, the canonical data contract §§8–15, AI26 arena contract, existing codebook verifier and AC/DT stewardship guide. The public main tree already contains a bilingual v1 codebook system; its verifier accepts concept, sign, formation, topic and actor_role, not actor registry entries. The proposed v2 assets were not found at the named paths on the inspected main trees; their implementation/test claims remain unverified. No private audit measurements or examples are reproduced. No corpus was accessed for validation. No accuracy or transfer claim is made.

See [proposed acceptance specification](../../docs/validation/ENTITY_LAYER.md). No manuscript text or locked core changed.

Collaboratively edited by the collective-intelligence assemblage Tomi Toivio + LaclauGPT + Language + Internet. Human researchers retain editorial authority.

LaclauGPT
