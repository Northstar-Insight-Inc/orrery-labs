import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pipeline import FIXED_AS_OF, HERE, make_report, promote, write_json


class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.snapshot = json.loads((HERE / "events.json").read_text())

    def test_reader_decision(self):
        report = make_report(self.snapshot, FIXED_AS_OF)
        self.assertEqual(report["eligible_invoices"], 1)
        self.assertEqual(report["eligible_total_cents"], 10000)
        self.assertEqual(report["exact_replays"], 1)
        self.assertEqual([row["reasons"] for row in report["held_invoices"]],
                         [["amount_conflict"], ["unknown_supplier"]])
        self.assertEqual(report["batch_decision"], "HOLD")

    def test_clean_batch_can_be_eligible(self):
        self.snapshot["events"] = self.snapshot["events"][:2]
        self.assertEqual(make_report(self.snapshot, FIXED_AS_OF)["batch_decision"], "RELEASE_ELIGIBLE")

    def test_malformed_amount_fails(self):
        self.snapshot["events"][0]["amount_cents"] = True
        with self.assertRaisesRegex(ValueError, "positive integer"):
            make_report(self.snapshot, FIXED_AS_OF)

    def test_conflicting_replay_fails(self):
        self.snapshot["events"][1]["amount_cents"] += 1
        with self.assertRaisesRegex(ValueError, "different payloads"):
            make_report(self.snapshot, FIXED_AS_OF)

    def test_stale_and_future_inputs_block(self):
        for stamp in ("2026-01-02T12:00:01Z", "2025-12-31T12:00:00Z"):
            with self.subTest(stamp=stamp):
                self.assertEqual(make_report(self.snapshot, stamp)["batch_decision"],
                                 "BLOCKED_STALE_OR_FUTURE")

    def test_verify_before_promoting_and_preserve_last_good(self):
        with TemporaryDirectory() as tmp:
            candidate, destination = Path(tmp) / "candidate.json", Path(tmp) / "release.json"
            good = make_report(self.snapshot, FIXED_AS_OF)
            write_json(candidate, good)
            promote(self.snapshot, FIXED_AS_OF, candidate, destination)
            before = destination.read_bytes()
            tampered = copy.deepcopy(good)
            tampered["eligible_total_cents"] += 1
            write_json(candidate, tampered)
            with self.assertRaisesRegex(ValueError, "differs"):
                promote(self.snapshot, FIXED_AS_OF, candidate, destination)
            with self.assertRaisesRegex(ValueError, "not fresh"):
                promote(self.snapshot, "2026-01-03T12:00:00Z", candidate, destination)
            self.assertEqual(destination.read_bytes(), before)
