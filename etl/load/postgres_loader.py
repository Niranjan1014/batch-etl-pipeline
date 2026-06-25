"""Load module: Upserts transformed data into PostgreSQL data warehouse."""
import json, os, psycopg2
from psycopg2.extras import execute_values

TRANSFORMED_PATH = "/tmp/transformed_coins.json"
DB_CONFIG = {
    "host": os.getenv("POSTGRES_HOST", "localhost"),
    "port": os.getenv("POSTGRES_PORT", 5432),
    "dbname": os.getenv("POSTGRES_DB", "crypto_dw"),
    "user": os.getenv("POSTGRES_USER", "etl_user"),
    "password": os.getenv("POSTGRES_PASSWORD", ""),
}


def load_to_warehouse(**context):
    with open(TRANSFORMED_PATH) as f:
        data = json.load(f)
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    execute_values(cur,
        "INSERT INTO dim_coins (coin_id, symbol, name) VALUES %s ON CONFLICT (coin_id) DO UPDATE SET symbol=EXCLUDED.symbol, name=EXCLUDED.name",
        [(r["coin_id"], r["symbol"], r["name"]) for r in data["dim_coins"]])
    execute_values(cur,
        "INSERT INTO fact_prices (coin_id, date, price_usd, market_cap, volume_24h, price_change_pct) VALUES %s ON CONFLICT (coin_id, date) DO NOTHING",
        [(r["coin_id"], r["date"], r["price_usd"], r["market_cap"], r["volume_24h"], r["price_change_pct"]) for r in data["fact_prices"]])
    conn.commit()
    cur.close()
    conn.close()
    print(f"Loaded {len(data['fact_prices'])} rows.")
