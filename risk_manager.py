
# BTCUSDT 风险管理模块
# 当前仅用于模拟计算，不执行真实交易。

MAX_RISK_PER_TRADE = 0.005
MAX_LEVERAGE = 3
MAX_MARGIN_USAGE = 0.20


def calculate_position(
    account_balance,
    entry_price,
    stop_loss,
    leverage=MAX_LEVERAGE
):
    """
    根据账户余额、入场价和止损价计算模拟仓位。

    LONG：止损价必须低于入场价
    SHORT：止损价必须高于入场价
    """

    if account_balance <= 0:
        return {"approved": False, "reason": "账户余额无效"}

    if entry_price <= 0 or stop_loss <= 0:
        return {"approved": False, "reason": "价格必须大于0"}

    if leverage <= 0 or leverage > MAX_LEVERAGE:
        return {
            "approved": False,
            "reason": f"杠杆超过模拟风控上限 {MAX_LEVERAGE} 倍"
        }

    stop_distance = abs(entry_price - stop_loss)

    if stop_distance <= 0:
        return {"approved": False, "reason": "止损距离无效"}

    risk_amount = account_balance * MAX_RISK_PER_TRADE

    # 根据止损距离计算仓位数量
    quantity = risk_amount / stop_distance

    # 限制最大名义仓位
    max_notional = account_balance * leverage
    quantity_by_leverage = max_notional / entry_price

    quantity = min(quantity, quantity_by_leverage)

    notional = quantity * entry_price
    required_margin = notional / leverage

    # 限制保证金占用
    max_margin = account_balance * MAX_MARGIN_USAGE

    if required_margin > max_margin:
        quantity = max_margin * leverage / entry_price
        notional = quantity * entry_price
        required_margin = notional / leverage

    actual_risk = quantity * stop_distance

    return {
        "approved": True,
        "quantity_btc": round(quantity, 6),
        "entry_price": entry_price,
        "stop_loss": stop_loss,
        "notional_usdt": round(notional, 2),
        "required_margin_usdt": round(required_margin, 2),
        "estimated_risk_usdt": round(actual_risk, 2),
        "leverage": leverage
    }


def check_signal(signal, account_balance, entry_price, stop_loss):
    """策略信号通过风控检查"""

    if signal not in ("LONG", "SHORT"):
        return {
            "approved": False,
            "reason": "当前没有有效交易信号"
        }

    if signal == "LONG" and stop_loss >= entry_price:
        return {
            "approved": False,
            "reason": "做多止损必须低于入场价"
        }

    if signal == "SHORT" and stop_loss <= entry_price:
        return {
            "approved": False,
            "reason": "做空止损必须高于入场价"
        }

    result = calculate_position(
        account_balance,
        entry_price,
        stop_loss
    )

    result["signal"] = signal
    return result