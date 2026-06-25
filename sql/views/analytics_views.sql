CREATE OR REPLACE VIEW vw_daily_price_change AS
SELECT c.name, c.symbol, f.date, f.price_usd, f.price_change_pct,
       RANK() OVER (PARTITION BY f.date ORDER BY f.price_change_pct DESC) AS daily_rank
FROM fact_prices f
JOIN dim_coins c ON f.coin_id = c.coin_id;

CREATE OR REPLACE VIEW vw_top_gainers AS
SELECT * FROM vw_daily_price_change WHERE daily_rank <= 10;
