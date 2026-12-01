from ta.momentum import RSIIndicator

def calculate_indicators(df):

    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()

    rsi = RSIIndicator(close=df["Close"], window=14)
    df["RSI"] = rsi.rsi()

    return df


def get_trend_signal(df):

    latest_ma20 = df["MA20"].iloc[-1]
    latest_ma50 = df["MA50"].iloc[-1]

    if latest_ma20 > latest_ma50:
        return "Bullish"

    elif latest_ma20 < latest_ma50:
        return "Bearish"

    return "Neutral"

def get_rsi_signal(df):

    latest_rsi = df["RSI"].iloc[-1]

    if latest_rsi > 70:
        return "Overbought"

    elif latest_rsi < 30:
        return "Oversold"

    return "Neutral"