#!/usr/bin/env python3
"""Offline defensive alert triage; reads CSV only and never contacts assets."""
import argparse, csv, re
from collections import Counter
from datetime import datetime

REQUIRED = ["alert_id", "timestamp", "asset", "event", "severity", "source"]
SEVERITIES = {"low", "medium", "high", "critical"}

def validate(path):
    errors, records = [], []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED:
            return [], [f"Header mismatch: expected {REQUIRED}, got {reader.fieldnames}"]
        for line, row in enumerate(reader, start=2):
            for key in REQUIRED:
                if row.get(key) is None or not row[key].strip():
                    errors.append(f"row {line}: missing required value '{key}'")
            if row.get("severity", "").strip().lower() not in SEVERITIES:
                errors.append(f"row {line}: invalid severity '{row.get('severity')}'")
            try:
                datetime.strptime(row.get("timestamp", ""), "%Y-%m-%dT%H:%M:%SZ")
            except ValueError:
                errors.append(f"row {line}: timestamp must be ISO 8601 UTC (YYYY-MM-DDTHH:MM:SSZ)")
            if not any(e.startswith(f"row {line}:") for e in errors):
                records.append(row)
    return records, errors

def main():
    ap = argparse.ArgumentParser(description="Offline defensive alert summary")
    ap.add_argument("--input", default="data/practice-data.csv")
    args = ap.parse_args()
    records, errors = validate(args.input)
    print(f"Records accepted: {len(records)}")
    print(f"Validation errors: {len(errors)}")
    for err in errors: print("ERROR:", err)
    if not records and not errors: print("INFO: input is empty; no alerts to triage.")
    counts = Counter(r["severity"].lower() for r in records)
    for level in ["critical", "high", "medium", "low"]:
        print(f"{level}: {counts[level]}")
    print("\\nSuggested handling: prioritize critical/high for analyst review; preserve evidence.")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
