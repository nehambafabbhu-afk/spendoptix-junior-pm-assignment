#!/usr/bin/env python3
"""Conservative data-quality audit for the SpendOptix sample inventory.

Usage:
    python code/inventory_auditor.py data/original_inventory.csv

The script preserves source values and reports review flags. It does not
claim that suspected publisher relationships are confirmed duplicates.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

EXPECTED = [
    "row", "site_or_app", "platform", "environment", "media_type",
    "reach_m", "floor_cpm_inr", "language"
]

def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in EXPECTED if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        return list(reader)

def audit(rows):
    findings = []
    for r in rows:
        name = r["site_or_app"].strip().lower()
        row_id = r["row"]
        if name in {"bhaskar.com", "dainik bhaskar"}:
            findings.append((row_id, "publisher_identity_review",
                "Possible Bhaskar relationship; domain/app identity not proven."))
        if name in {"ndtv.com", "ndtv.in", "ndtv"}:
            findings.append((row_id, "publisher_identity_review",
                "Possible NDTV relationship; confirm app bundle/domain and seller."))
        if name in {"way2news", "way2news - short news app"}:
            findings.append((row_id, "publisher_identity_review",
                "Possible same publisher; do not merge without app/domain identifiers."))
        if r["platform"] == "Mobile OTT" and r["environment"] == "App/OTT":
            findings.append((row_id, "classification_review",
                "Validate whether this is OTT/app inventory and confirm video placement."))
        if name in {"facebook.com", "whatsapp.com"}:
            findings.append((row_id, "classification_review",
                "Domain label alone may not identify the actual app/property or ad product."))
        if r["language"].strip().lower() in {"english", "multilingual"} or "+hindi" in r["language"].lower():
            findings.append((row_id, "language_review",
                "Normalize language taxonomy and confirm supported languages."))
    return findings

def main():
    source = Path(sys.argv[1] if len(sys.argv) > 1 else "data/original_inventory.csv")
    rows = read_rows(source)
    findings = audit(rows)
    row_ids = [r["row"] for r in rows]
    summary = {
        "row_count": len(rows),
        "duplicate_row_ids": len(row_ids) - len(set(row_ids)),
        "missing_values_in_source_columns": sum(
            1 for r in rows for c in EXPECTED if not str(r[c]).strip()
        ),
        "flag_counts": dict(Counter(f[1] for f in findings)),
        "policy": "Preserve source values; flag uncertainty; do not auto-merge or invent data."
    }
    out = source.parent
    with open(out / "data_quality_report.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["row", "issue_type", "finding", "recommended_action"])
        for row_id, kind, note in findings:
            w.writerow([row_id, kind, note, "Verify with publisher/app identifiers and supply-path evidence."])
    with open(out / "audit_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
