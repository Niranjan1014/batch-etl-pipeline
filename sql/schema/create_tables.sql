CREATE TABLE IF NOT EXISTS dim_coins (
    coin_id    VARCHAR(50) PRIMARY KEY,
    symbol     VARCHAR(20) NOT NULL,
    name       VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_id    SERIAL PRIMARY KEY,
    full_date  DATE UNIQUE NOT NULL,
    day        SMALLINT,
    month      SMALLINT,
    year       SMALLINT,
    quarter    SMALLINT,
    is_weekend BOOLEAN
);

CREATE TABLE IF NOT EXISTS fact_prices (
    id               SERIAL PRIMARY KEY,
    coin_id          VARCHAR(50) REFERENCES dim_coins(coin_id),
    date             DATE NOT NULL,
    price_usd        NUMERIC(20,8),
    market_cap       NUMERIC(25,2),
    volume_24h       NUMERIC(25,2),
    price_change_pct NUMERIC(10,4),
    loaded_at        TIMESTAMP DEFAULT NOW(),
    UNIQUE(coin_id, date)
);
