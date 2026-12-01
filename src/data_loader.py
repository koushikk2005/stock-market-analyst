import yfinance as yf

def load_stock_data(ticker):

    try:

        df = yf.download(
    ticker,
    start="2020-01-01"
    )

        if df.empty:
            raise ValueError("No data found")

        # Flatten MultiIndex columns
        if hasattr(df.columns, "levels"):
            df.columns = df.columns.get_level_values(0)

        return df

    except Exception as e:

        print(f"Error loading {ticker}: {e}")

        return None