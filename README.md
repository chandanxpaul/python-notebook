# CSV Data Quality

A lightweight Python project for running pandas-based data quality checks against CSV files.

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

3. Place source CSV files in `data/raw/`.

4. Run a basic quality profile:

   ```bash
   python scripts/run_dq_checks.py data/raw/example.csv
   ```

## Project layout

```text
data/raw/        Original CSV files (not committed)
data/processed/  Cleaned or intermediate data (not committed)
notebooks/       Exploratory data quality notebooks
outputs/         Reports and check results (not committed)
scripts/         CLI entry points for DQ runs
src/             Reusable pandas DQ helpers
tests/           Automated tests
```

## Expected next steps

Add file-specific schemas and checks under `src/data_quality/` as new CSV sources are introduced.
