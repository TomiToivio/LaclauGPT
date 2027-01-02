"""Regression cases for the public canonical record."""

import json
import unittest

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
