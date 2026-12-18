CREATE table IF NOT EXISTS raw_crypto_prices(
    ID              TEXT,
    current_price   DECIMAL,
    high_24h        DECIMAL,
    low_24h         DECIMAL,
    total_volume    BIGINT,
    fetched_at      TIMESTAMP
);



SELECT * FROM raw_crypto_prices;

CREATE TABLE IF

INSERT INTO raw_crypto_prices (id, current_price, high_24h, low_24h, total_volume, fetched_at)
VALUES ('test', 1, 1, 1, 93398640834, NOW());

DELETE FROM raw_crypto_prices WHERE id = 'test'

SELECT version ();
