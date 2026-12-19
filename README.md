# Crypto Price Pipeline

A daily data pipeline that ingests cryptocurrency prices from the CoinGecko API, loads them into PostgreSQL, transforms and tests them with dbt, and orchestrates the whole run with Apache Airflow.

## Architecture

```mermaid
flowchart LR
    A[CoinGecko API] -->|load.py| B[(Postgres: raw_crypto_prices)]
    B -->|dbt source| C[stg_crypto_prices]
    C -->|dbt ref| D[crypto_daily_summary + tests]
    D --> E[Dashboard]
    F[Airflow DAG - daily] -.orchestrates.-> A
```

## Tech stack

- **Python** (requests, psycopg2) - ingestion
- **PostgreSQL** (Docker) - storage
- **dbt** (dbt-postgres) - transformation and data quality tests
- **Apache Airflow** (LocalExecutor, Docker) - orchestration
- **Docker / docker-compose** - containerisation

## What it does

1. **Ingest** - `load.py` fetches current prices for bitcoin, ethereum and solana from the CoinGecko API.
2. **Load** - the data lands in Postgres as `raw_crypto_prices`, untouched.
3. **Stage** - the dbt model `stg_crypto_prices` cleans and standardises the raw rows.
4. **Model** - `crypto_daily_summary` aggregates to one row per coin per day (avg price, high, low, number of fetches).
5. **Test** - dbt data quality checks run on every build: `not_null`, `accepted_values`, source freshness, and singular tests catching zero/negative prices and impossible highs/lows.
6. **Orchestrate** - an Airflow DAG (`crypto_pipeline`) runs daily: `run_ingest >> run_dbt`.
7. **Serve** - a dashboard on top of the summary table (mockup).

## How to run

Requires Docker Desktop.

1. Start the Postgres container and set `DB_PASSWORD` in a `.env` file (gitignored).
2. From the `airflow` folder: `docker compose up -d --build`
3. Open the Airflow UI at `http://localhost:8080` (default `airflow` / `airflow`).
4. Trigger the `crypto_pipeline` DAG and watch `run_ingest` then `run_dbt` complete.
