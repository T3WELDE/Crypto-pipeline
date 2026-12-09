


SELECT
    coin_id,
    price_date,
    avg(current_price) as avg_price_usd,
    max(high_24h) as high_price,
    min(low_24h) as low_price,
    count(*) as num_fetches
FROM {{ref('stg_crypto_prices')}} --read from staging model
GROUP BY coin_id, price_date