# spendoptix-junior-pm-assignment
Junior Product Manager take-home: inventory data audit, verification and product recommendations.
## Project Overview

This project evaluates the quality and reliability of digital advertising inventory data for SpendOptix.

## Project Structure

- `data/` – Original and cleaned inventory datasets
- `code/` – Python data-quality audit script
- `docs/` – Assignment analysis and recommendations

## Key Activities

1. Inventory data quality audit
2. Publisher and programmatic supply verification
3. Inventory discovery and planner experience recommendations

## Approach

Preserve original data, flag inconsistencies, document assumptions and avoid unsupported conclusions.

## AI Disclosure

ChatGPT was used for analytical assistance and writing review. Python was used for data-quality checks. Findings and assumptions were reviewed and documented.

## Run the audit script

From the repository root, with Python 3 installed:

```bash
python code/inventory_auditor.py data/original_inventory.csv
```

The script writes `data_quality_report.csv` and `audit_summary.json` in the same folder as the input CSV. These are generated outputs; the script does not verify seller authorisation or campaign eligibility.
