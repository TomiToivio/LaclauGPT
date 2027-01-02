"""Offline regression guard for the shared cross-module canonical fixture."""

from __future__ import annotations

import csv
import io
import json
import sqlite3
from pathlib import Path

FIXTURE = (
    Path(__file__).resolve().parents[1]
    / "fixtures"
    / "cross_module"
    / "canonical_parity_v1.json"
)
EXPECTED_URL = "https://example.invalid/laclaugpt/synthetic/record-001"


def assert_contract(record: dict) -> None:
    """Check identity, evidence and review state even under optimized Python."""

    def require(condition: bool, field: str) -> None:
        if not condition:
            raise ValueError(f"Unexpected or missing {field}")

    require(record.get("fixture_version") == "1.0.0", "fixture_version")
    require(record.get("source_url") == EXPECTED_URL, "source_url")
    require(
        record["source_native_ids"]["legacy_document_id"] == "legacy-001",
        "legacy_document_id",
    )
    require(
        record["source"]["raw_metadata"]["legacy_optional_field"]
        == "must-survive-roundtrip",
        "legacy_optional_field",
    )
    content = record["content"]
    for field in ("transcripts", "ocr", "frames", "media_references"):
        require(bool(content.get(field)), field)

    analysis = record["analysis"]
    require(
        analysis["codebook_refs"][0]["id"] == "synthetic-codebook", "codebook reference"
    )
    require(analysis["model_runs"][0]["provider"] == "fake", "model provider")
    require(
        analysis["uncertainty"][0]["target_id"] == "obj_candidate_001",
        "uncertainty target",
    )

    # Storage must preserve the difference between a proposal and a reviewed finding.
    candidate = analysis["analysis_objects"][0]
    require(candidate["epistemic_type"] == "CANDIDATE_INTERPRETATION", "epistemic type")
    require(candidate["review_status"] == "PROVISIONAL", "candidate review status")
    require(record["review"]["status"] == "PROVISIONAL", "record review status")
    for stage in ("collection", "analysis"):
        require(
            any(entry["stage"] == stage for entry in record["provenance"]),
            f"{stage} provenance",
        )


def json_roundtrip(record: dict) -> dict:
    return json.loads(json.dumps(record, sort_keys=True))


def jsonl_roundtrip(record: dict) -> dict:
    payload = json.dumps(record, sort_keys=True) + "\n"
    return json.loads(payload.splitlines()[0])


def csv_roundtrip(record: dict) -> dict:
    # CSV is an adapter, not an alternative schema. Nested sections are encoded as JSON.
    row = {
        key: (
            json.dumps(value, sort_keys=True)
            if isinstance(value, (dict, list))
            else value
        )
        for key, value in record.items()
    }
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(row))
    writer.writeheader()
    writer.writerow(row)
    buf.seek(0)
    parsed = next(csv.DictReader(buf))
    out = {}
    for key, original in record.items():
        value = parsed[key]
        out[key] = json.loads(value) if isinstance(original, (dict, list)) else value
    return out


def sqlite_roundtrip(record: dict) -> dict:
    con = sqlite3.connect(":memory:")
    try:
        con.execute(
            "CREATE TABLE records (source_url TEXT PRIMARY KEY, payload TEXT NOT NULL)"
        )
        con.execute(
            "INSERT INTO records(source_url, payload) VALUES (?, ?)",
            (record["source_url"], json.dumps(record, sort_keys=True)),
        )
        payload = con.execute(
            "SELECT payload FROM records WHERE source_url = ?", (record["source_url"],)
        ).fetchone()[0]
        return json.loads(payload)
    finally:
        con.close()


def verify(path: Path) -> None:
    """Compare every reconstructed record with the same synthetic input."""
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict):
        raise TypeError("Expected one JSON object")
    assert_contract(record)
    for name, adapter in (
        ("JSON", json_roundtrip),
        ("JSONL", jsonl_roundtrip),
        ("CSV", csv_roundtrip),
        ("SQLite", sqlite_roundtrip),
    ):
        roundtripped = adapter(record)
        assert_contract(roundtripped)
        if roundtripped != record:
            raise ValueError(f"{name} round trip changed canonical semantics")


def main() -> None:
    try:
        verify(FIXTURE)
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        IndexError,
        AttributeError,
    ) as exc:
        raise SystemExit(f"Check {FIXTURE.name}: {exc}") from None
    print(
        "Cross-module canonical parity fixture passed JSON/JSONL/CSV/SQLite regression checks."
    )


if __name__ == "__main__":
    main()
