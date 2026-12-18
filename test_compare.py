from pathlib import Path
import sqlite3
import tempfile
import unittest
from compare import ROOT, compare, report


class Disclosures(unittest.TestCase):
    def test_totals_and_direction(self):
        data = {r[0]: r[1:] for r in compare()}
        self.assertEqual(sum(r[0] for r in data.values()), 19541)
        self.assertEqual(data["RBC"][1], 1130)
        self.assertLess(data["TD"][-1], 0)
        self.assertGreater(data["TD"][1], 0)
        self.assertEqual((ROOT / "results.md").read_text(), report())

    def test_missing_or_duplicate_disclosure(self):
        rows = (ROOT / "disclosures.csv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("\n".join(rows[:-1]))
            with self.assertRaises(ValueError):
                compare(path)
            path.write_text("\n".join(rows + [rows[1]]))
            with self.assertRaises(sqlite3.IntegrityError):
                compare(path)
