# Interface Spec: Virtual Sensor Monitor (Task 01 – Define interfaces)

Status: practice project. All data is fictional/synthetic. No real client, account, or production system is involved.

## 1. Scope
Defines the input interface for the virtual sensor records in `practice-data.csv` (24 records, 6 fields), the allowed values, units, and the validation rules a consumer must enforce.

## 2. Format
| Item | Specification |
|---|---|
| File type | CSV, UTF-8, comma separator |
| Header | Required, exactly one row, names as in section 3 |
| Rows | 24 data rows (documented size of practice file) |
| Timestamp | ISO 8601 UTC, format `YYYY-MM-DDTHH:MM:SSZ` |
| Line ending | Any standard (LF or CRLF) |

## 3. Fields

| # | Field | Type | Unit | Allowed values / range | Missing value policy |
|---|---|---|---|---|---|
| 1 | sample_id | string | none | `SAMPLE-` + 4 digits, unique within file | Reject row; never auto-generate |
| 2 | timestamp | datetime | UTC | ISO 8601 UTC as above | Reject row |
| 3 | sensor | enum string | none | `voltage`, `current`, `temperature` | Reject row |
| 4 | value | integer | **not defined in source** (see A1) | 0–100 inclusive (see A3) | Reject row; do not fill |
| 5 | threshold | integer | **not defined in source** (see A1) | 0–100 inclusive (see A3) | Reject row; do not fill |
| 6 | status | enum string | none | `open`, `pending`, `closed` | Reject row |

## 4. Units
The source `data-dictionary.csv` describes `value` and `threshold` only as "fictional practice value". No physical unit is given.

- **Declared unit for value and threshold: dimensionless practice unit (none).**
- Units such as V, A, or °C are **not** assumed for the matching sensor, because the source does not state them. If the supervisor confirms units, update this table and the dictionary together.

## 5. Assumptions
- **A1** Units for `value` and `threshold` are not defined in the source; treated as dimensionless practice values.
- **A2** Observed data (in `practice-data.csv`) ranges from 6 to 92 for `value` and from 40 to 60 for `threshold`. Hourly timestamps run from 2026-01-01T08:00Z to 2026-01-02T07:00Z.
- **A3** The 0–100 range for `value` and `threshold` is a chosen constraint. It covers all observed data but is not sourced from a specification. Documented here so the validator can test it.
- **A4** `status` vocabulary (`open`, `pending`, `closed`) is taken from the observed data only.
- **A5** A missing value is never filled in. Rows with missing required fields are rejected and reported.

## 6. Validation rules (implemented in `work/validate_interface.py`)
1. Header must match section 3 exactly.
2. Row count must equal 24 (documented size). Mismatch is reported.
3. `sample_id` must be non-empty and unique.
4. `timestamp` must parse as ISO 8601 UTC.
5. `sensor` must be one of the allowed values.
6. `value` and `threshold` must be non-empty integers in 0–100.
7. `status` must be one of the allowed values.
8. Empty input (no header, no rows) is rejected.

## 7. Validation evidence
See `output/validation-results.csv` (3 cases) and `output/validation_log.txt` (raw run output with exit codes and input checksum).

## 8. Limitations
- Only 24 records; the rules are not tested on large or real data.
- Units are not defined by the source (A1). Any unit-dependent check is not possible until the supervisor confirms.
- The 0–100 range (A3) is an assumption, not a measured or specified limit.
- Timestamps are checked for format only, not for ordering or gaps.
- The validator checks structure and ranges. It does not check whether readings are physically plausible.
- Synthetic test files are hand-made variants of the practice file; they are labeled `SYNTHETIC_` in `input/synthetic/`.
