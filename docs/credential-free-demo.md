# Credential-free warehouse demonstration

Run with Python 3.12:
```sh
python -m pip install -r requirements-demo.txt
python warehouse_demo.py --output demo.duckdb
python -m pytest -q
```

The deterministic synthetic dataset contains 1,000 admissions, two facilities and 90 admission dates. No real patient records or credentials are used. Each synthetic patient has one admission; this is not a longitudinal patient model.

The facility mart exposes admissions, bed-days and mean length of stay. These illustrate KPI definitions and reconciliation, not actual healthcare findings. The demo is separate from the legacy MySQL notebook and does not establish integration with the prediction or Tableau repositories. It is a full-refresh demonstration, not an incremental production pipeline.

The CLI refuses an existing output file. Use a new disposable path. Tests check uniqueness, referential integrity, positive stay duration, reconciliation and repeatability. CI is configured; verify its run before claiming tests pass.
