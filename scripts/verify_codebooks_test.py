"""Tests for the shared-codebook validator (#222/#421).

Run directly or collect with pytest. The checks exercise the rule helpers added when
check_codebook was split, using temporary YAML fixtures only.
"""

from __future__ import annotations

import importlib.util
import sys
import tempfile
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().with_name("verify_codebooks.py")
spec = importlib.util.spec_from_file_location("verify_codebooks", MODULE_PATH)
assert spec and spec.loader
codebooks = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = codebooks
spec.loader.exec_module(codebooks)


def _check(text: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "codebook.yaml"
        path.write_text(text, encoding="utf-8")
        return codebooks.check_codebook(path)


VALID = """\
codebook_id: demo
format_version: "1"
version: "1.0"
title: Demo
project: ai26
entries:
  - id: concept_one
    kind: concept
    english:
      definition: A concept
      label: Concept one
      wikipedia: https://en.wikipedia.org/wiki/Concept
    finnish: null
    sources:
      - citation: Example 2026
"""


def test_valid_codebook_has_no_problems() -> None:
    assert _check(VALID) == []


def test_duplicate_ids_and_model_provenance_state_are_reported() -> None:
    broken = VALID.replace("codebook_id: demo", "codebook_id: Demo") + (
        "  - id: concept_one\n"
        "    kind: concept\n"
        "    english: {definition: Another concept, label: Concept one}\n"
        "    sources: [{citation: Example 2026}]\n"
        "    provenance: model\n"
        "    state: canonical\n"
    )
    problems = _check(broken)
    assert any("codebook_id must match" in item for item in problems)
    assert any("duplicate id 'concept_one'" in item for item in problems)
    assert any(
        "model-originated entries must stay state: discovered" in item
        for item in problems
    )


def test_sign_requires_finnish_block_and_wikipedia_url_format() -> None:
    broken = VALID.replace("kind: concept", "kind: sign").replace(
        "    finnish: null\n",
        "    finnish: {definition: '', wikipedia: http://example.org}\n",
    )
    problems = _check(broken)
    assert any("finnish.definition is required for signs" in item for item in problems)
    assert any("finnish.wikipedia must be a Wikipedia URL" in item for item in problems)


if __name__ == "__main__":
    for name, value in sorted(globals().items()):
        if name.startswith("test_") and callable(value):
            value()
            print(f"PASS {name}")
