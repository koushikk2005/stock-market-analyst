import plotly.graph_objects as go


def plot_price_chart(df, stock_name):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["Close"],
            mode="lines",
            name="Close Price"
        )
    )

    fig.update_layout(
        title=f"{stock_name} Closing Price",
        xaxis_title="Date",
        yaxis_title="Price (₹)",
        template="plotly_white",
        hovermode="x unified"
    )

    fig.show()


def plot_ma_chart(df, stock_name):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["Close"],
            name="Close"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["MA20"],
            name="MA20"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["MA50"],
            name="MA50"
        )
    )

    fig.update_layout(
        title=f"{stock_name} Moving Averages",
        xaxis_title="Date",
        yaxis_title="Price",
        template="plotly_white",
        hovermode="x unified"
    )

    fig.show()

def plot_volume_chart(df, stock_name):

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=df.index,
            y=df["Volume"],
            name="Volume"
        )
    )

    fig.update_layout(
        title=f"{stock_name} Trading Volume",
        xaxis_title="Date",
        yaxis_title="Volume",
        template="plotly_white"
    )

    fig.show()

def plot_rsi_chart(df, stock_name):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["RSI"],
            name="RSI"
        )
    )

    fig.add_hline(
        y=70,
        line_dash="dash",
        annotation_text="Overbought"
    )

    fig.add_hline(
        y=30,
        line_dash="dash",
        annotation_text="Oversold"
    )

    fig.update_layout(
        title=f"{stock_name} RSI",
        xaxis_title="Date",
        yaxis_title="RSI",
        template="plotly_white"
    )

    fig.show()