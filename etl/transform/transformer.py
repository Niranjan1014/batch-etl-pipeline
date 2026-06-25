"""Transform module: Cleans and reshapes raw CoinGecko data."""
import json
import pandas as pd

RAW_DATA_PATH = "/tmp/raw_coins.json"
TRANSFORMED_PATH = "/tmp/transformed_coins.json"


def transform_coins(**context) -> str:
    with open(RAW_DATA_PATH) as f:
        raw = json.load(f)
    df = pd.DataFrame(raw["coins"])
    dim_coins = df[["id", "symbol", "name"]].drop_duplicates()
    dim_coins.columns = ["coin_id", "symbol", "name"]
    fact = df[["id", "current_price", "market_cap", "total_volume", "price_change_percentage_24h"]].copy()
    fact.columns = ["coin_id", "price_usd", "market_cap", "volume_24h", "price_change_pct"]
    fact["date"] = raw["date"]
    result = {"dim_coins": dim_coins.to_dict(orient="records"), "fact_prices": fact.to_dict(orient="records")}
    with open(TRANSFORMED_PATH, "w") as f:
        json.dump(result, f)
    print(f"Transformed {len(fact)} records")
    return TRANSFORMED_PATH
