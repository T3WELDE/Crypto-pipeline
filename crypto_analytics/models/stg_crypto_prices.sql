SELECT
    lower(trim(id)) as coin_id ,
    round(current_price,2) as current_price,
    round(high_24h, 2) as high_24h,
    round(low_24h, 2) as low_24h,
    total_volume,
    fetched_at,
    date(fetched_at) as price_date
FROM {{source('raw','raw_crypto_prices')}}

