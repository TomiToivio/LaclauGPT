"""Regression cases for the public canonical record."""

import copy
import json
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from verify_cross_module_fixture import FIXTURE, assert_contract, verify


class ContractTest(unittest.TestCase):
    def test_round_trips(self) -> None:
        verify(FIXTURE)

    def test_empty_record(self) -> None:
        with self.assertRaisesRegex(ValueError, "fixture_version"):
            assert_contract({})

    def test_missing_media(self) -> None:
        record = json.loads(FIXTURE.read_text(encoding="utf-8"))
        record["content"]["frames"] = []
        with self.assertRaisesRegex(ValueError, "frames"):
            assert_contract(record)

    def test_silent_promotion(self) -> None:
        record = json.loads(FIXTURE.read_text(encoding="utf-8"))
        record["review"]["status"] = "APPROVED"
        with self.assertRaisesRegex(ValueError, "record review status"):
            assert_contract(record)

    def test_non_object_fixture(self) -> None:
        path = Mock(spec=Path)
        path.read_text.return_value = "[]"
        with self.assertRaisesRegex(TypeError, "Expected one JSON object"):
            verify(path)

    def test_nested_transport_drift(self) -> None:
        record = json.loads(FIXTURE.read_text(encoding="utf-8"))
        reconstructed = copy.deepcopy(record)
        candidate = reconstructed["analysis"]["analysis_objects"][0]
        candidate["metadata"]["legacy_optional_score"] = 0.1
        # The named invariant checks still pass: complete round-trip equality must catch the drift.
        assert_contract(reconstructed)
        with patch("verify_cross_module_fixture.json_roundtrip", return_value=reconstructed):
            with self.assertRaisesRegex(ValueError, "JSON round trip changed canonical semantics"):
                verify(FIXTURE)
