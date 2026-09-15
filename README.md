# CSV Data Quality

A lightweight Python project for running pandas-based data quality checks and source-vs-target validation on CSV files.

## Quick start

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install the project in development mode:

   ```bash
   python -m pip install -e ".[dev]"
   ```

3. Place CSV files in `data/raw/`.

## Scripts

### Single-file quality profile

Profiles a CSV (row/column counts, null rates, distinct counts). When the file path contains `employees.csv`, it also runs employee-specific checks (null/negative salary, duplicate `emp_id`).

```bash
python scripts/run_dq_checks.py data/raw/employees.csv
```

### Source vs target validation

Compares a source and target transactions CSV: quality profiles, missing `transaction_id`s (set and merge approaches), and daily amount totals (`outer` join with differences).

```bash
python scripts/src_tgt_validation.py \
  data/raw/transactions_source.csv \
  data/raw/transactions_target.csv
```

> Always activate `.venv` first (or use `.venv/bin/python ...`). Otherwise you may get `ModuleNotFoundError: No module named 'data_quality'`.

## Project layout

```text
data/raw/        Original CSV files (not committed)
data/processed/  Cleaned or intermediate data (not committed)
notebooks/       Exploratory data quality notebooks
outputs/         Reports and check results (not committed)
scripts/         CLI entry points
  run_dq_checks.py       Single-file DQ profile (+ employees checks)
  src_tgt_validation.py  Source vs target transaction validation
src/data_quality/
  io.py                  load_csv()
  checks.py              profile_dataframe()
tests/           Automated tests
```

## Sample data

Local examples under `data/raw/` (gitignored):

| File | Used by |
|---|---|
| `employees.csv` | `run_dq_checks.py` |
| `transactions_source.csv` / `transactions_target.csv` | `src_tgt_validation.py` |

## Tests

```bash
pytest
```

## Expected next steps

- Parameterize hardcoded transaction columns in `src_tgt_validation.py`
- Detect file type by schema (columns) instead of filename for employee checks
- Move reusable validation helpers from scripts into `src/data_quality/`
