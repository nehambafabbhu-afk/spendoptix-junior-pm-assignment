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


def normalize_separators(value):
    """Normalize comma/slash separators and whitespace for comparisons only."""
    return " ".join(
        str(value or "").strip().lower().replace(",", " ").replace("/", " ").replace("+", " + ").split()
    )


def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in EXPECTED if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        rows = list(reader)
        for line_number, row in enumerate(rows, start=2):
            if None in row or any(row.get(c) is None for c in EXPECTED):
                raise ValueError(f"Malformed CSV row at line {line_number}")
        return rows


def audit(rows):
    findings = []
    identity_names = {
        "bhaskar.com", "dainik bhaskar",
        "ndtv.com", "ndtv.in", "ndtv",
        "way2news", "way2news - short news app",
        "facebook.com", "whatsapp.com",
        "zee news", "dailyhunt.in",
    }
    language_names = {
        "bhaskar.com", "zee news", "ndtv.com", "ndtv.in",
        "way2news - short news app", "dailyhunt.in",
    }

    for r in rows:
        name = " ".join(r["site_or_app"].strip().lower().split())
        row_id = r["row"]
        platform = normalize_separators(r["platform"])
        environment = normalize_separators(r["environment"])
        language = normalize_separators(r["language"])

        if name in identity_names:
            findings.append((row_id, "publisher_identity_review",
                "Verify publisher entity, domain/app identifier and authorised seller; possible relationships are not confirmed merges."))

        mobile_ott = platform == "mobile ott" and environment == "app ott"
        generic_meta_web = name in {"facebook.com", "whatsapp.com"}
        market_or_deal_check = name == "netflix"
        placement_ambiguous_app = name == "way2news"
        youth_brand_suitability = name == "roblox"
        if (mobile_ott or generic_meta_web or market_or_deal_check
                or placement_ambiguous_app or youth_brand_suitability):
            findings.append((row_id, "classification_review",
                "Verify inventory environment, placement, format, market/deal eligibility or brand-suitability context before activation."))

        # Targeted language checks; do not flag every English-language row.
        # The normalized representation also handles comma/slash variants
        # such as 'Telugu, Tamil, + Hindi' and 'Telugu/Tamil/+Hindi'.
        has_plus_language_notation = "+ hindi" in language
        has_nonstandard_multilingual_label = language == "multilingual"
        if name in language_names or has_plus_language_notation or has_nonstandard_multilingual_label:
            findings.append((row_id, "language_review",
                "Confirm publisher language coverage and normalize the language taxonomy without changing the source label."))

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
