#!/usr/bin/env python3
"""Validate a virtual sensor interface CSV against the spec in interface_spec.md.

Usage:
    python3 validate_interface.py <input.csv>

Prints one line per check and exits 0 if all checks pass, 1 otherwise.
Synthetic practice data only.
"""
import csv
import sys
from datetime import datetime

EXPECTED_HEADER = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUS = {"open", "pending", "closed"}
VALUE_RANGE = (0, 100)        # assumption A3 in spec
THRESHOLD_RANGE = (0, 100)    # assumption A3 in spec
EXPECTED_ROWS = 24            # documented size of practice-data.csv


def check_file(path):
    errors = []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        return [f"file not found: {path}"]
    except UnicodeDecodeError:
        return ["file is not valid UTF-8"]

    if not rows or all(not any(c.strip() for c in r) for r in rows):
        return ["input is empty (no header, no rows)"]

    header = [h.strip() for h in rows[0]]
    if header != EXPECTED_HEADER:
        errors.append(f"header mismatch: expected {EXPECTED_HEADER}, got {header}")
        return errors

    data = rows[1:]
    if len(data) == 0:
        errors.append("no data rows after header")
        return errors
    if len(data) != EXPECTED_ROWS:
        errors.append(f"row count {len(data)} != documented {EXPECTED_ROWS}")

    seen_ids = set()
    for i, r in enumerate(data, start=2):  # line numbers in file
        if len(r) != 6:
            errors.append(f"line {i}: expected 6 fields, got {len(r)}")
            continue
        sid, ts, sensor, value, threshold, status = [c.strip() for c in r]

        if not sid:
            errors.append(f"line {i}: sample_id missing (do not silently fill)")
        elif sid in seen_ids:
            errors.append(f"line {i}: duplicate sample_id {sid}")
        seen_ids.add(sid)

        try:
            datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            errors.append(f"line {i}: timestamp not ISO 8601 UTC: '{ts}'")

        if sensor not in ALLOWED_SENSORS:
            errors.append(f"line {i}: unknown sensor '{sensor}'")

        for name, raw, (lo, hi) in (("value", value, VALUE_RANGE),
                                    ("threshold", threshold, THRESHOLD_RANGE)):
            if raw == "":
                errors.append(f"line {i}: {name} missing (do not silently fill)")
                continue
            try:
                v = int(raw)
            except ValueError:
                errors.append(f"line {i}: {name} not an integer: '{raw}'")
                continue
            if not (lo <= v <= hi):
                errors.append(f"line {i}: {name} {v} outside documented range {lo}-{hi}")

        if status not in ALLOWED_STATUS:
            errors.append(f"line {i}: unknown status '{status}'")

    return errors


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    errors = check_file(sys.argv[1])
    if errors:
        print(f"FAIL ({len(errors)} issue(s)) - {sys.argv[1]}")
        for e in errors:
            print("  -", e)
        return 1
    print(f"PASS - {sys.argv[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
