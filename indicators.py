
def ema(values, period):
    """计算指数移动平均线 EMA"""
    if len(values) < period:
        return None

    multiplier = 2 / (period + 1)
    result = sum(values[:period]) / period

    for price in values[period:]:
        result = (price - result) * multiplier + result

    return result


def rsi(values, period=14):
    """计算相对强弱指标 RSI"""
    if len(values) <= period:
        return None

    changes = [
        values[i] - values[i - 1]
        for i in range(1, len(values))
    ]

    gains = [max(change, 0) for change in changes]
    losses = [max(-change, 0) for change in changes]

    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period

    for i in range(period, len(changes)):
        avg_gain = (
            avg_gain * (period - 1) + gains[i]
        ) / period

        avg_loss = (
            avg_loss * (period - 1) + losses[i]
        ) / period

    if avg_loss == 0:
        return 100.0

    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def atr(klines, period=14):
    """根据K线计算平均真实波幅 ATR"""
    if len(klines) <= period:
        return None

    true_ranges = []

    for i in range(1, len(klines)):
        high = float(klines[i][2])
        low = float(klines[i][3])
        previous_close = float(klines[i - 1][4])

        true_range = max(
            high - low,
            abs(high - previous_close),
            abs(low - previous_close)
        )

        true_ranges.append(true_range)

    return sum(true_ranges[-period:]) / period


def analyze_indicators(klines):
    """汇总技术指标"""
    closes = [float(kline[4]) for kline in klines]

    return {
        "ema7": ema(closes, 7),
        "ema25": ema(closes, 25),
        "ema99": ema(closes, 99),
        "rsi14": rsi(closes, 14),
        "atr14": atr(klines, 14)
    }