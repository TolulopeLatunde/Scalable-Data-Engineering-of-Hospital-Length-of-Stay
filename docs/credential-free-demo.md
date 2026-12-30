# Credential-free warehouse demonstration

Run with Python 3.12:
```sh
python -m pip install -r requirements-demo.txt
python warehouse_demo.py --output demo.duckdb
python -m pytest -q
```

The deterministic synthetic dataset contains 1,000 admissions, two facilities and 90 admission dates. No real patient records or credentials are used. Each synthetic patient has one admission; this is not a longitudinal patient model.

The facility mart exposes admissions, bed-days and mean length of stay. Use the mart to trace the KPI definitions and check the totals against synthetic admissions. It rebuilds the full dataset on every run. The MySQL notebook, prediction benchmark and Tableau study run separately.

The CLI refuses an existing output file. Use a new disposable path. Tests check uniqueness, referential integrity, positive stay duration, reconciliation and repeatability. The GitHub Actions history shows the results of the automated checks.
