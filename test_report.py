"""Check the public aggregate files without opening source records."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class Report(unittest.TestCase):
    def test_aggregate_consistency(self):
        root = Path(__file__).parent
        report = json.loads((root / "results.json").read_text())
        self.assertTrue(ElementTree.parse(root / "figure.svg").getroot().tag.endswith("}svg"))
        self.assertEqual(report["unique_casualties"], report["rows_at_casualty_grain"])
        self.assertEqual(report["naive_sum"] - report["unique_casualties"], 420050)
        self.assertEqual(report["inconsistent_events"], 0)
        self.assertGreater(report["unique_casualties"], report["collisions"])
