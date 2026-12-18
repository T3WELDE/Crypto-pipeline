
-- singular test: returns rows where current_price is zero or negative (passes = no rows)

SELECT * 
FROM {{ref ('stg_crypto_prices')}}
WHERE current_price <=0