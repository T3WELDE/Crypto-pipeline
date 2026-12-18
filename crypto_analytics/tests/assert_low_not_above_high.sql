SELECT * 
FROM {{ref('stg_crypto_prices')}}
WHERE low_24h>high_24h