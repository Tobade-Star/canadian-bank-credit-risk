"""Rebuild the FY2025 comparison with Python 3.10+ and SQLite."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def compare(source=ROOT / "disclosures.csv"):
    db = sqlite3.connect(":memory:")
    try:
        db.execute("""CREATE TABLE filings(
          bank TEXT NOT NULL, year INTEGER CHECK(year IN (2024,2025)),
          revenue INTEGER CHECK(revenue>0), pcl INTEGER, net_income INTEGER,
          PRIMARY KEY(bank,year))""")
        with source.open(encoding="utf8", newline="") as f:
            for row in csv.DictReader(f):
                db.execute("INSERT INTO filings VALUES (?,?,?,?,?)", (
                    row["bank"], *[int(row[k]) for k in ("year","revenue","pcl","net_income")]))
        rows = db.execute((ROOT / "compare.sql").read_text()).fetchall()
        if len(rows) != 5 or any(r[3] is None for r in rows) or db.execute(
                "SELECT count(*) FROM filings").fetchone()[0] != 10:
            raise ValueError("Expected five banks with both fiscal years")
        return rows
    finally:
        db.close()


def report():
    rows = compare()
    lines = ["# Credit provisions across five Canadian banks", "",
             "FY2025 vs FY2024 · Reported figures in CAD millions", "",
             "| Bank | FY25 PCL | Change ($m) | FY24 PCL / revenue | FY25 PCL / revenue | Change (bp) |",
             "|:--|--:|--:|--:|--:|--:|"]
    for bank, pcl, delta, old, new, bp in rows:
        lines.append(f"| {bank} | {pcl:,} | {delta:+,} | {old:.2f}% | {new:.2f}% | {bp:+.0f} |")
    lines += ["", f"**Total PCL:** {sum(r[1] for r in rows):,} vs "
              f"{sum(r[1]-r[2] for r in rows):,} a year earlier.",
              "", "Basis points use unrounded ratios. See README for interpretation."]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(report(), end="")
