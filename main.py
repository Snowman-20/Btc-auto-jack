
"""
BTCUSDT 半自动交易系统
第一阶段：项目初始化
目前仅用于测试，不执行真实交易。
"""

PROJECT_NAME = "BTC Auto Jack"
SYMBOL = "BTCUSDT"
TIMEFRAME = "15m"


def main():
    print("=" * 40)
    print(PROJECT_NAME)
    print("=" * 40)
    print(f"交易品种：{SYMBOL}")
    print(f"分析周期：{TIMEFRAME}")
    print("系统状态：初始化成功")
    print("交易模式：模拟分析")
    print("真实下单：需要人工确认")
    print("=" * 40)


if __name__ == "__main__":
    main()