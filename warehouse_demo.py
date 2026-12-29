"""Credential-free synthetic hospital analytics demonstration."""
import argparse
from pathlib import Path
import duckdb

def build(path):
    with duckdb.connect(str(path)) as db:
        db.execute("""
        CREATE OR REPLACE TABLE dim_facility AS
        SELECT * FROM (VALUES (1, 'North'), (2, 'South')) t(facility_id, facility_name);
        CREATE OR REPLACE TABLE dim_date AS
        SELECT CAST(i AS INTEGER) date_id, DATE '2025-01-01' + CAST(i AS INTEGER) admission_date
        FROM range(90) t(i);
        CREATE OR REPLACE TABLE fact_stay AS
        SELECT i+1 stay_id, i+1 synthetic_patient_id,
               CAST(i%90 AS INTEGER) date_id, CAST(i%2+1 AS INTEGER) facility_id,
               CAST(i%14+1 AS INTEGER) length_of_stay
        FROM range(1000) t(i);
        CREATE OR REPLACE VIEW mart_facility AS
        SELECT f.facility_name, COUNT(*) admissions,
               SUM(s.length_of_stay) bed_days,
               AVG(s.length_of_stay) mean_length_of_stay
        FROM fact_stay s JOIN dim_facility f USING(facility_id)
        GROUP BY f.facility_name;
        """)
        return db.execute("SELECT * FROM mart_facility ORDER BY facility_name").fetchall()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("demo.duckdb"))
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output already exists; choose a new demo file.")
    for row in build(args.output):
        print(row)
