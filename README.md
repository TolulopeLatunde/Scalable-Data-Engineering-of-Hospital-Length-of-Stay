# Hospital length-of-stay data warehouse

A portfolio prototype for transforming hospital admission data into a relational star schema for downstream analytics and predictive modelling. This is not a clinically validated system.

## Quick start: credential-free demo

A separate DuckDB implementation uses deterministic synthetic data and exposes a facility-level KPI mart. No database password or cloud account is required. See [setup and validation](docs/credential-free-demo.md). The legacy MySQL implementation is described below.

## Business problem

Hospital capacity planning benefits from reliable admission-level data and consistent measures of length of stay. The project explores how a dimensional warehouse can support this analysis.

## Architecture

```mermaid
flowchart LR
 A[CSV input] --> B[Python and pandas]
 B --> C[MySQL dimensions]
 B --> D[Fact Stay]
 C --> D
 D --> E[Downstream SQL analytics]
```

The notebook creates date, patient-characteristic, diagnosis and facility dimensions and a stay fact table. The existing patient dimension groups identical characteristics; it does not establish unique patient identity. Do not use it for distinct patient counts.

## Repository contents

- `Object Relational Mapping LoS_Star Schema.ipynb`: legacy ETL prototype.
- `HospitalLengthOfStayDW.sql`: existing SQL dump; review before importing into an isolated environment.
- `Hospital Length of Stay Warehouse SQL.sql`: SQL script.
- `requirements.txt`: notebook dependencies (version ranges; not a tested lockfile).

## Local setup

Use a disposable MySQL instance with a dedicated account and an empty warehouse. Install dependencies with `python -m pip install -r requirements.txt`. Set environment variables `LOS_CSV_PATH`, `MYSQL_USER`, `MYSQL_PASSWORD` and optionally `MYSQL_HOST` before launching JupyterLab. Use only appropriately licensed, non-sensitive sample data. The notebook creates a database named `HospitalLengthOfStayDW`; the account needs suitable permissions. Do not run against a production database.

## Engineering status and limitations

The notebook no longer intentionally drops the database and refuses to append to a populated fact table. Credentials are supplied through environment variables. Historical commits may still contain old credentials; rotate any real credentials previously committed. The SQL dump has not yet been reviewed for sensitive data or destructive statements.

The loader remains row-oriented, with partial commits and no verified incremental loading, source-key uniqueness or automated integration tests. A failed load may require rebuilding a disposable test database. The revised notebook has not yet been executed against MySQL. AWS RDS deployment and performance improvements are not independently verified.

## Related portfolio work

- [Length-of-stay prediction](https://github.com/TolulopeLatunde/Predicting-Hospital-Length-of-Stay-Project)
- [Tableau visualisation](https://github.com/TolulopeLatunde/Hospital-Length-of-Stay-Visualisation-Tableau)

These are related projects; automated integration has not yet been verified.
