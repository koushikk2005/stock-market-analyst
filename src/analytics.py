def current_price(df):
    return float(df["Close"].iloc[-1])

def highest_price(df):
    return float(df["High"].max())

def lowest_price(df):
    return float(df["Low"].min())

def average_volume(df):
    return float(df["Volume"].mean())

def volatility(df):
    returns = df["Close"].pct_change()
    return returns.std() * 100


def latest_rsi(df):
    return float(df["RSI"].iloc[-1])

def stock_summary(df):
    return {
        "Current Price": current_price(df),
        "Highest Price": highest_price(df),
        "Lowest Price": lowest_price(df),
        "Average Volume": average_volume(df),
        "Volatility": volatility(df),
        "RSI": latest_rsi(df)
    }