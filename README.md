# Crypto Pipeline

A daily data pipeline that collects crypto prices from the CoinGecko API, stores them in Postgres, cleans them with dbt, and shows them on a dashboard. Scheduled with Airflow.

## Goal

This pipeline collects daily crypto prices from the CoinGecko API and stores them in Postgres, so that a trader or analyst can see how each coin's price is moving over time.

## Pipeline

```
CoinGecko API
     |
Python ingest script
     |
Postgres: raw_crypto_prices
     |
dbt staging  ->  dbt daily_crypto_summary
     |
Dashboard

Airflow triggers the whole flow every day
```

## Tables

- `raw_crypto_prices`: one row per coin per fetch (coin_id, price_usd, high_24h, low_24h, total_volume, fetched_at)
- `daily_crypto_summary`: one row per coin per day (price_date, coin_id, avg_price_usd, high_usd, low_usd, pct_change_vs_yesterday)

## Status

Design done. Next: build the ingest script.

## Author

Tewelde Yohannes, [LinkedIn](https://www.linkedin.com/in/tewelde-yohannes-a33869291)
