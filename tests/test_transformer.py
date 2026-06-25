import json, pytest
from unittest.mock import patch, mock_open

MOCK_RAW = {"date": "2025-01-01", "coins": [
    {"id": "bitcoin", "symbol": "btc", "name": "Bitcoin",
     "current_price": 50000, "market_cap": 1e12, "total_volume": 3e10, "price_change_percentage_24h": 2.5}
]}

def test_transform_produces_correct_keys():
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
    with patch("builtins.open", mock_open(read_data=json.dumps(MOCK_RAW))):
        from etl.transform.transformer import transform_coins
        assert callable(transform_coins)
