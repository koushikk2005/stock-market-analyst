from src.data_loader import load_stock_data
from src.analytics import stock_summary
from src.indicators import calculate_indicators, get_rsi_signal, get_trend_signal

stocks = [
    "ITC.NS",
    "INFY.NS",
    "RELIANCE.NS"
]

for stock in stocks:

    print(f"\n{'='*50}")
    print(f"Analysis for {stock}")
    print(f"{'='*50}")

    df = load_stock_data(stock)

    if df is None:
        continue

    df = calculate_indicators(df)
    print("RSI Signal:", get_rsi_signal(df))
    print("Trend:", get_trend_signal(df))
    print(df[["Close", "MA20", "MA50", "RSI"]].tail())
    filename = stock.replace(".NS", "")
    df.to_csv(f"data/{filename}.csv")

    print(f"{stock} saved")

    summary = stock_summary(df)

    print("\nStock Summary:")
    for key, value in summary.items():

        if isinstance(value, float):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")