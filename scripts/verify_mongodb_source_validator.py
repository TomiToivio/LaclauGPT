#!/usr/bin/env python3
"""Compare a module's exported BSON validator to the canonical contract."""
import argparse
import json
from pathlib import Path

CANONICAL = Path(__file__).resolve().parents[1] / "schemas/mongodb_source_record_v1.json"


def differences(expected, actual):
    want, got = expected["$jsonSchema"], actual.get("$jsonSchema", {})
    problems = []
    for key in ("bsonType", "additionalProperties"):
        if want[key] != got.get(key):
            problems.append(key)
    if set(want["required"]) != set(got.get("required", [])):
        problems.append("required fields")
    for field in sorted(set(want["properties"]) | set(got.get("properties", {}))):
        left = dict(want["properties"].get(field, {}))
        right = dict(got.get("properties", {}).get(field, {}))
        # BSON union order has no semantic meaning.
        for rule in (left, right):
            if isinstance(rule.get("bsonType"), list):
                rule["bsonType"] = sorted(rule["bsonType"])
        if left != right:
            problems.append(f"properties.{field}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path, help="JSON output of module validator")
    args = parser.parse_args()
    expected = json.loads(CANONICAL.read_text())
    actual = json.loads(args.candidate.read_text())
    issues = differences(expected, actual)
    for issue in issues:
        print(f"Mismatch: {issue}")
    if not issues:
        print("Canonical BSON validator parity: PASS")
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
