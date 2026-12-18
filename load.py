import os
import psycopg2
import requests
from dotenv import load_dotenv

load_dotenv()

import requests

conn = psycopg2.connect(host=os.getenv("DB_HOST", "localhost"), port=5433, dbname="postgres", user="postgres", password=os.getenv("DB_PASSWORD"))



url = "https://api.coingecko.com/api/v3/coins/markets"
params = {"vs_currency": "usd", "ids": "bitcoin,ethereum,solana"}
r = requests.get(url, params=params, timeout = 10)
r.raise_for_status()
data = r.json()

cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS raw_crypto_prices (
    id TEXT,
    current_price DECIMAL,
    high_24h DECIMAL,
    low_24h DECIMAL,
    total_volume BIGINT,
    fetched_at TIMESTAMP
)
""")

for coin in data:
    cur.execute("INSERT INTO raw_crypto_prices (id, current_price, high_24h, low_24h, total_volume, fetched_at) VALUES (%s, %s, %s, %s, %s, NOW())",
        (coin["id"], coin["current_price"], coin["high_24h"], coin["low_24h"], coin["total_volume"]))

 


conn.commit()

cur.execute("SELECT * FROM raw_crypto_prices;")
rows = cur.fetchall()
for row in rows:
    print(row)
conn.close()

