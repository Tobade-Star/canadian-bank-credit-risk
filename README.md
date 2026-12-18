# Canadian bank credit risk
**How much reported revenue did five banks set aside for credit losses?**  
FY2024–FY2025 · Python + SQLite · [Results](results.md) · [Source register](SOURCES.md)

![Provision expense as a share of revenue across five Canadian banks](comparison.svg)

Across the five banks, provision expense rose **C$2.24 billion**. RBC accounted for just over half of that increase. BMO was the only bank to report lower provisions in dollars.

**Why the denominator matters.** TD's provisions rose C$253 million while its provision-to-revenue ratio fell 78 basis points. Reported revenue grew faster, helped by a gain on the Schwab sale. A lower ratio alone cannot establish better credit quality.

## Reproduce the table
Run from the repository root with Python 3.10+ and SQLite 3.25+. No packages or API keys required.

```sh
python compare.py
python -m unittest
```

[Ten observations](disclosures.csv) → [validation](compare.py) → [SQL window functions](compare.sql) → [results](results.md). The chart is a snapshot of the table. Tests check totals, directions, duplicate keys, missing periods and the saved results.

## Reading the numbers
PCL is provision for credit losses. The denominator here is consolidated reported revenue. This measure captures the size of a period expense relative to revenue. It differs from provisions divided by average loans, a default probability or a regulatory capital ratio. Comparing different loan mixes, one-time gains and geographic exposures requires further work.

Independent educational analysis · Oluwatobi Adegbola · [Portfolio](https://github.com/Tobade-Star)
