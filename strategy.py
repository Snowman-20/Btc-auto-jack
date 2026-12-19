
from indicators import analyze_indicators


def generate_signal(klines):
    """
    BTCUSDT 策略信号模块
    只分析行情，不执行真实交易。
    """

    if len(klines) < 100:
        return {
            "signal": "WAIT",
            "reason": "K线数量不足，需要至少100根"
        }

    indicators = analyze_indicators(klines)

    ema7 = indicators["ema7"]
    ema25 = indicators["ema25"]
    ema99 = indicators["ema99"]
    rsi14 = indicators["rsi14"]
    atr14 = indicators["atr14"]

    price = float(klines[-1][4])

    if None in (ema7, ema25, ema99, rsi14, atr14):
        return {
            "signal": "WAIT",
            "reason": "技术指标数据不足"
        }

    # 多头趋势
    bullish = (
        ema7 > ema25 > ema99
        and price > ema7
    )

    # 空头趋势
    bearish = (
        ema7 < ema25 < ema99
        and price < ema7
    )

    if bullish and 50 < rsi14 < 70:
        signal = "LONG"
        reason = "均线多头排列，RSI处于偏强区域"

    elif bearish and 30 < rsi14 < 50:
        signal = "SHORT"
        reason = "均线空头排列，RSI处于偏弱区域"

    else:
        signal = "WAIT"
        reason = "趋势或动能条件不一致，暂时观望"

    return {
        "signal": signal,
        "reason": reason,
        "price": round(price, 2),
        "ema7": round(ema7, 2),
        "ema25": round(ema25, 2),
        "ema99": round(ema99, 2),
        "rsi14": round(rsi14, 2),
        "atr14": round(atr14, 2)
    }