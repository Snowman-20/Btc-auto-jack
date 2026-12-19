
import json
import urllib.request
from urllib.parse import urlencode

BASE_URL = "https://fapi.binance.com"


def get_json(path, params=None):
    """获取 Binance 公开行情数据"""
    url = BASE_URL + path

    if params:
        url += "?" + urlencode(params)

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "BTC-Auto-Jack/1.0"}
    )

    with urllib.request.urlopen(request, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def get_price():
    """获取最新价格、标记价格和资金费率"""
    return get_json(
        "/fapi/v1/premiumIndex",
        {"symbol": "BTCUSDT"}
    )


def get_klines(interval="15m", limit=100):
    """获取K线数据"""
    return get_json(
        "/fapi/v1/klines",
        {
            "symbol": "BTCUSDT",
            "interval": interval,
            "limit": limit
        }
    )


def get_market_data():
    """汇总市场数据"""
    price = get_price()

    return {
        "symbol": "BTCUSDT",
        "mark_price": float(price["markPrice"]),
        "index_price": float(price["indexPrice"]),
        "funding_rate": float(price["lastFundingRate"]),
        "klines_15m": get_klines("15m", 100),
        "klines_1h": get_klines("1h", 100)
    }


if __name__ == "__main__":
    data = get_market_data()

    print("BTCUSDT 行情数据获取成功")
    print("标记价格：", data["mark_price"])
    print("指数价格：", data["index_price"])
    print("资金费率：", data["funding_rate"])
    print("15分钟K线数量：", len(data["klines_15m"]))
    print("1小时K线数量：", len(data["klines_1h"]))