"""Extract module: Pulls top 100 coins from CoinGecko API."""
import requests
import json
import os
from datetime import date

BASE_URL = os.getenv("COINGECKO_BASE_URL", "https://api.coingecko.com/api/v3")
RAW_DATA_PATH = "/tmp/raw_coins.json"


def extract_coins(**context) -> str:
    url = f"{BASE_URL}/coins/markets"
    params = {"vs_currency": "usd", "order": "market_cap_desc", "per_page": 100, "page": 1}
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    with open(RAW_DATA_PATH, "w") as f:
        json.dump({"date": str(date.today()), "coins": data}, f)
    print(f"Extracted {len(data)} coins for {date.today()}")
    return RAW_DATA_PATH
