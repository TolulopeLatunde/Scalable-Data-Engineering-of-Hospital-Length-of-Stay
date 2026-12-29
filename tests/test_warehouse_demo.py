import duckdb
from warehouse_demo import build

def test_warehouse(tmp_path):
    path = tmp_path / "test.duckdb"
    rows = build(path)
    assert len(rows) == 2
    assert sum(row[1] for row in rows) == 1000
    with duckdb.connect(str(path), read_only=True) as db:
        assert db.execute("SELECT COUNT(*)-COUNT(DISTINCT stay_id) FROM fact_stay").fetchone()[0] == 0
        assert db.execute("SELECT COUNT(*) FROM fact_stay WHERE length_of_stay < 1").fetchone()[0] == 0
        assert db.execute("SELECT COUNT(*) FROM fact_stay LEFT JOIN dim_facility USING(facility_id) WHERE facility_name IS NULL").fetchone()[0] == 0
        assert db.execute("SELECT COUNT(*) FROM fact_stay LEFT JOIN dim_date USING(date_id) WHERE admission_date IS NULL").fetchone()[0] == 0
        assert sum(row[2] for row in rows) == db.execute("SELECT SUM(length_of_stay) FROM fact_stay").fetchone()[0]
    assert build(path) == rows
