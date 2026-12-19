
from market_data import get_price, get_klines
from strategy import generate_signal
from risk_manager import check_signal


PROJECT_NAME = "BTC Auto Jack"
SYMBOL = "BTCUSDT"
TIMEFRAME = "15m"

# 仅用于模拟测试，不代表你的真实账户余额
SIMULATED_BALANCE = 1000.0


def main():
    print("=" * 45)
    print(PROJECT_NAME)
    print("=" * 45)

    try:
        # 1. 获取实时行情
        price_data = get_price()
        current_price = price_data["mark_price"]

        # 2. 获取15分钟K线
        klines = get_klines(TIMEFRAME, 150)

        # 3. 分析策略信号
        analysis = generate_signal(klines)

        print(f"交易品种：{SYMBOL}")
        print(f"标记价格：{current_price:.2f}")
        print(f"资金费率：{price_data['funding_rate']:.6f}")
        print(f"策略信号：{analysis['signal']}")
        print(f"分析理由：{analysis['reason']}")

        # 4. 风控检查
        signal = analysis["signal"]

        if signal in ("LONG", "SHORT"):
            atr_value = analysis["atr14"]

            if signal == "LONG":
                stop_loss = current_price - atr_value * 1.5
            else:
                stop_loss = current_price + atr_value * 1.5

            risk_result = check_signal(
                signal,
                SIMULATED_BALANCE,
                current_price,
                stop_loss
            )

            print("\n风控检查：")
            print(risk_result)

        else:
            print("\n风控结果：暂不允许交易，继续观察。")

        print("\n真实下单：关闭")
        print("当前模式：模拟分析")

    except Exception as error:
        print("系统运行异常：", str(error))

    print("=" * 45)


if __name__ == "__main__":
    main()