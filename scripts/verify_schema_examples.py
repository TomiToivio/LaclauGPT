#!/usr/bin/env python3
"""Check that the public example index is true, and that one synthetic record still traces (#244).

`docs/SCHEMA_EXAMPLES.md` tells a reader which examples exist and which upstream specification each one
follows. Two things can make that page lie: a file that was renamed or deleted, and a schema added without a
row. Both are cheap to detect, so this script detects them.

It also re-runs the trace the page promises: one invented record, from collection provenance to a
provisional analysis object to the review state a view must respect. The parity invariants themselves are
checked by `scripts/verify_cross_module_fixture.py`; this script checks the parts that page asserts.

Usage::

    python scripts/verify_schema_examples.py
"""

from __future__ import annotations

import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "SCHEMA_EXAMPLES.md"
SCHEMAS = ROOT / "schemas"
FIXTURE = ROOT / "fixtures" / "cross_module" / "canonical_parity_v1.json"
ACDT_SCHEMA = SCHEMAS / "acdt_result.v1.schema.json"

TOOL_DOCS = {
    "RDF": "https://www.w3.org/TR/rdf11-concepts/",
    "JSON-LD": "https://www.w3.org/TR/json-ld11/",
    "SHACL": "https://www.w3.org/TR/shacl/",
    "MongoDB": "https://www.mongodb.com/docs/",
    "FalkorDB": "https://docs.falkordb.com/",
    "Pydantic": "https://docs.pydantic.dev/",
}

PATH_PREFIXES = (
    "schemas/",
    "fixtures/",
    "docs/",
    "codebooks/",
    "deploy/",
    "scripts/",
    "src/",
    "analysis/",
)


def doc_text() -> str:
    return DOC.read_text(encoding="utf-8")


def referenced_paths(text: str) -> list[str]:
    """Backticked repository paths named on the page."""
    found: list[str] = []
    for token in re.findall(r"`([^`\n]+)`", text):
        token = token.strip()
        if not token.startswith(PATH_PREFIXES) or " " in token:
            continue
        found.append(token.rstrip("/"))
    return sorted(set(found))


def check_paths(paths: list[str]) -> list[str]:
    failures: list[str] = []
    for rel in paths:
        matches = glob.glob(str(ROOT / rel))
        if not matches:
            failures.append(
                f"{rel}: named in docs/SCHEMA_EXAMPLES.md but does not exist"
            )
    return failures


def check_tool_docs(text: str) -> list[str]:
    return [
        f"{name}: documentation link {url} is not cited"
        for name, url in TOOL_DOCS.items()
        if url not in text
    ]


def check_schema_index(text: str) -> list[str]:
    """Every schema file has a row somewhere on the page."""
    failures: list[str] = []
    for schema in sorted(SCHEMAS.iterdir()):
        if schema.is_dir() or schema.name.startswith("."):
            continue
        if schema.name not in text:
            failures.append(
                f"schemas/{schema.name}: on disk but not described in docs/SCHEMA_EXAMPLES.md"
            )
    return failures


def _check_trace_fields(record: dict) -> list[str]:
    failures: list[str] = []
    for field in (
        "source_url",
        "source_native_ids",
        "source",
        "content",
        "analysis",
        "provenance",
        "review",
    ):
        if field not in record:
            failures.append(f"fixture: missing top-level field {field!r}")
    stages = {p.get("stage") for p in record.get("provenance", [])}
    for stage in ("collection", "analysis"):
        if stage not in stages:
            failures.append(f"fixture: no provenance entry for stage {stage!r}")
    return failures


def _check_trace_analysis(record: dict) -> list[str]:
    failures: list[str] = []
    analysis = record.get("analysis", {})
    if not analysis.get("codebook_refs"):
        failures.append("fixture: analysis carries no codebook reference")
    if not analysis.get("model_runs"):
        failures.append("fixture: analysis carries no model run")
    if not analysis.get("uncertainty"):
        failures.append("fixture: analysis carries no uncertainty record")

    objects = analysis.get("analysis_objects") or []
    if not objects:
        failures.append("fixture: analysis carries no analysis object")
    else:
        obj = objects[0]
        if obj.get("epistemic_type") != "CANDIDATE_INTERPRETATION":
            failures.append(
                "fixture: analysis object is not typed as CANDIDATE_INTERPRETATION"
            )
        if obj.get("review_status") != "PROVISIONAL":
            failures.append("fixture: analysis object is not PROVISIONAL")
    if record.get("review", {}).get("status") != "PROVISIONAL":
        failures.append("fixture: record review is not PROVISIONAL")
    return failures


def _check_acdt_fixtures() -> list[str]:
    failures: list[str] = []
    # The AC/DT fixtures are two-sided on purpose: some are current-schema results, the rest are legacy-shaped
    # inputs that the adapter has to normalise. A set that lost one side would stop testing the contract.
    schema = json.loads(ACDT_SCHEMA.read_text(encoding="utf-8"))
    required = set(schema.get("required", []))
    current = legacy = 0
    for sample in sorted((ROOT / "fixtures" / "acdt").glob("*.json")):
        payload = json.loads(sample.read_text(encoding="utf-8"))
        if str(payload.get("schema_version", "")).startswith("acdt-result/"):
            current += 1
            missing = required - set(payload)
            if missing:
                failures.append(
                    f"{sample.relative_to(ROOT)}: missing required AC/DT fields {sorted(missing)}"
                )
        else:
            legacy += 1
    if not current:
        failures.append("fixtures/acdt: no current-schema AC/DT result left")
    if not legacy:
        failures.append(
            "fixtures/acdt: no legacy-shaped input left to test the adapter"
        )
    return failures


def _check_jsonld() -> list[str]:
    jsonld = ROOT / "fixtures" / "knowledge_graph" / "example.jsonld"
    graph = json.loads(jsonld.read_text(encoding="utf-8"))
    context = graph.get("@context")
    if not context:
        return ["fixtures/knowledge_graph/example.jsonld: no @context"]
    if not (jsonld.parent / context).resolve().is_file():
        return [
            f"fixtures/knowledge_graph/example.jsonld: @context {context!r} does not resolve"
        ]
    return []


def check_trace() -> list[str]:
    """The documented path: collection provenance -> provisional analysis object -> review state."""
    record = json.loads(FIXTURE.read_text(encoding="utf-8"))
    failures: list[str] = []
    failures.extend(_check_trace_fields(record))
    failures.extend(_check_trace_analysis(record))
    failures.extend(_check_acdt_fixtures())
    failures.extend(_check_jsonld())
    return failures


def main() -> int:
    text = doc_text()
    paths = referenced_paths(text)
    failures = (
        check_paths(paths)
        + check_tool_docs(text)
        + check_schema_index(text)
        + check_trace()
    )

    print(f"docs/SCHEMA_EXAMPLES.md: {len(paths)} repository paths checked")
    print(f"schemas/: {len(list(SCHEMAS.glob('*.*')))} files indexed")
    print(
        "trace: collection provenance -> CANDIDATE_INTERPRETATION -> PROVISIONAL review"
    )

    if failures:
        print("\nFAILED:")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print("Public examples, tool documentation and the synthetic trace are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
