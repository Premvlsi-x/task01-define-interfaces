# Task 01 – Define interfaces (Embedded Systems Internship, practice project)

All data here is **synthetic/fictional**. No real accounts, credentials, personal information, or production systems are used.

## Contents
```
task01/
├── README.md                              this file
├── input/
│   ├── original/
│   │   ├── practice-data.csv              supplied input, unchanged (24 rows, 6 fields)
│   │   └── data-dictionary.csv            supplied field descriptions
│   └── synthetic/                         labeled synthetic test inputs
│       ├── SYNTHETIC_T02_empty.csv
│       ├── SYNTHETIC_T02_missing_value.csv
│       └── SYNTHETIC_T03_constraint_violation.csv
├── work/
│   ├── practice-data.working.csv          working copy (no changes made)
│   └── validate_interface.py              validator (Python 3, standard library only)
└── output/
    ├── interface_spec.md                  INTERFACE SPEC (main deliverable)
    ├── validation-results.csv             3 validation cases: expected / observed / evidence
    └── validation_log.txt                 raw validator output, exit codes, input SHA-256
```

## Tools
- Python 3 (standard library only: `csv`, `sys`, `datetime`).
- Plain text and CSV editors for the spec and results.

## Steps to reproduce
1. Confirm the original input: `sha256sum input/original/practice-data.csv` should print `6f5d8d56d99f12ff550b38f4541d94d1ff35ab2aa442d00bc5d5c5357cc0eaea`.
2. Run the normal case: `python3 work/validate_interface.py input/original/practice-data.csv` → expected `PASS`, exit 0.
3. Run the missing/empty cases:
   - `python3 work/validate_interface.py input/synthetic/SYNTHETIC_T02_empty.csv` → expected `FAIL`, exit 1.
   - `python3 work/validate_interface.py input/synthetic/SYNTHETIC_T02_missing_value.csv` → expected `FAIL`, exit 1 (line 6, value missing).
4. Run the constraint-violation case: `python3 work/validate_interface.py input/synthetic/SYNTHETIC_T03_constraint_violation.csv` → expected `FAIL`, exit 1 (value 250 out of range; sensor `pressure` unknown).
5. Compare with `output/validation_log.txt` and `output/validation-results.csv`.

## Original-to-output workflow
1. **Original**: `input/original/practice-data.csv` is kept untouched.
2. **Working copy**: copied to `work/practice-data.working.csv` before any change. No change was needed, so the working copy is identical to the original.
3. **Validation**: `work/validate_interface.py` runs on the original and on each synthetic test file.
4. **Output**: results go to `output/validation-results.csv` and `output/validation_log.txt`. The spec is in `output/interface_spec.md`.

No values in the original file were modified, filled, or removed. Missing values in the synthetic test are flagged, not repaired.

## Assumptions and limitations
See section 5 and section 8 of `output/interface_spec.md`. Most important:
- **Units are not defined in the source.** Units for `value` and `threshold` are treated as dimensionless practice values. This needs confirmation from the supervisor.
- The 0–100 range is a chosen constraint, not a sourced specification.
- The synthetic test files are hand-made variants of the practice file.

## Notes for the reviewer
- Pass/fail in `validation-results.csv` records whether the observed behavior matched the expected behavior. For T02 and T03 the expected result is a rejection, so a FAIL from the validator is a PASS for the test.
