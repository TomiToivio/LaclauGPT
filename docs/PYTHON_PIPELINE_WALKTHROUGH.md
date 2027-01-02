# Synthetic pipeline walkthrough

**Issue:** [#421](https://github.com/TomiToivio/LaclauGPT/issues/421)

This is the hub's runnable synthetic walkthrough. The hub has no pipeline code of its own: it holds the
shared contract and the cross-module parity fixture. The invented record is
[`fixtures/cross_module/canonical_parity_v1.json`](../fixtures/cross_module/canonical_parity_v1.json),
one JSON object whose identity is
`source_url = https://example.invalid/laclaugpt/synthetic/record-001`.

The fixture is invented on purpose: `.invalid` is a reserved domain, the model provider is `fake`,
and the codebook reference is `synthetic-codebook`. It carries the canonical envelope sections
`source`, `content`, `provenance`, `review` and `analysis`, with provenance stages for both
`collection` and `analysis` and a review status of `PROVISIONAL`.

## Run it

From the repository root:

```bash
python scripts/verify_cross_module_fixture.py
```

Expected output (exit status 0):

```text
Cross-module canonical parity fixture passed JSON/JSONL/CSV/SQLite regression checks.
```

What the command verifies:

1. the fixture is one JSON object and passes `assert_contract`: `fixture_version`, `source_url`,
   `source_native_ids.legacy_document_id`, `source.raw_metadata.legacy_optional_field`, the four
   content collections (`transcripts`, `ocr`, `frames`, `media_references`), the codebook reference,
   the fake model provider, the uncertainty target, the candidate's `CANDIDATE_INTERPRETATION` /
   `PROVISIONAL` state, the record's `PROVISIONAL` review state, and both provenance stages;
2. JSON, JSONL, CSV and SQLite round trips each preserve the complete canonical semantics — the
   reconstructed record must equal the original object, not merely contain the same fields.

Missing or malformed input exits non-zero. For example, removing `content.frames` fails the
explicit invariant check; a non-object JSON payload fails with `Expected one JSON object`.
Missing required nested keys can instead fail with the missing key name.

## Where the components continue the trace

The hub fixture stops at the shared contract boundary. The component repositories provide their own
invented examples for the remaining workflow. They illustrate component behavior but are not a single
record transported end to end through all three modules. Cross-module parity and component-specific
walkthrough tests are separate checks.

- **Collection** — cross-module handoff: [Researcher walkthrough](https://github.com/TomiToivio/LaclauGPT-Data-Collection/blob/main/docs/RESEARCHER_WALKTHROUGH.md) and the runnable `examples/synthetic_walkthrough/`.
- **Analysis** — stage order, request preparation and proposal application: [Active pipeline walkthrough](https://github.com/TomiToivio/LaclauGPT-Data-Analysis/blob/main/docs/ACTIVE_PIPELINE_WALKTHROUGH.md) and `examples/synthetic_walkthrough/`.
- **Visualization** — dashboard fixtures: [Synthetic walkthrough](https://github.com/TomiToivio/LaclauGPT-Data-Visualization/blob/main/examples/SYNTHETIC_WALKTHROUGH.md).

## Checking a refactor

Before and after any refactor that touches the fixture, its schema or the verifier:

```bash
python scripts/verify_cross_module_fixture.py
python -m unittest discover -s scripts -p test_cross_module_fixture.py
python -O -m unittest discover -s scripts -p test_cross_module_fixture.py
git diff --name-only
```

If the verifier still prints the line above, the canonical fixture survived. If a round trip changes
any nested field, identity or review state, it exits non-zero and names the failed check — do not
merge the change with a weakened check. The two test commands exercise both successful and failing
cases, including nested metadata drift that does not change identity or review status, even when
Python's `assert` statements are disabled.

AI (愛) - Don't Collapse The Wave Function!

---

**Editing regime: HUMAN-IN-THE-LOOP.** This document is collaboratively written and maintained by a
collective-intelligence assemblage consisting of Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT + Language +
Internet. Human participants retain agency, editorial authority and responsibility. AI-assisted contributions are
attributed to LaclauGPT.