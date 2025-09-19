import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from data_fetch import setup_database, download_data, store_data
from db import get_data
from backtest import moving_average_crossover, calculate_performance

# ----------------------
# Database Initialization
# ----------------------
setup_database()

# ----------------------
# Session State for Backtest Results
# ----------------------
if 'backtest_results' not in st.session_state:
    st.session_state['backtest_results'] = None

# ----------------------
# Sidebar: Data Download
# ----------------------
st.sidebar.header("Download Data")
symbol = st.sidebar.text_input("Symbol (e.g. AAPL)", value="AAPL")
start_download = st.sidebar.date_input("Start Date for Download", value=datetime(2020, 1, 1))
end_download = st.sidebar.date_input("End Date for Download", value=datetime.today())
if st.sidebar.button("Download & Store Data"):
    # Download and store data in the database
    df_download = download_data(symbol, str(start_download), str(end_download))
    store_data(df_download)
    st.sidebar.success(f"Data for {symbol} downloaded and stored.")

# ----------------------
# Main Panel: Backtest Controls
# ----------------------
st.title("Backtesting Trading Strategies Dashboard")
st.header("Run Backtest")
symbol_bt = st.text_input("Symbol for Backtest", value="AAPL")
start_bt = st.date_input("Backtest Start Date", value=datetime(2021, 1, 1))
end_bt = st.date_input("Backtest End Date", value=datetime.today())
short_window = st.slider("Short MA Window", 5, 50, 20)
long_window = st.slider("Long MA Window", 10, 200, 50)

# Run backtest and store results in session state
if st.button("Run Backtest"):
    df = get_data(symbol_bt, str(start_bt), str(end_bt))
    if df.empty:
        st.error("No data found for the selected symbol and date range. Please download data first.")
        st.session_state['backtest_results'] = None
    else:
        # Apply strategy and calculate metrics
        df_bt = moving_average_crossover(df, short_window, long_window)
        metrics, df_bt = calculate_performance(df_bt)
        # Prepare trade list
        trades = df_bt[df_bt['positions'].isin([1, -1])][['date', 'close', 'positions']].copy()
        trades['type'] = trades['positions'].map({1: 'Buy', -1: 'Sell'})
        trades = trades[['date', 'type', 'close']].rename(columns={'close': 'price'})
        # Store all results in session state
        st.session_state['backtest_results'] = {
            'df_bt': df_bt,
            'metrics': metrics,
            'trades': trades,
            'short_window': short_window,
            'long_window': long_window,
            'symbol_bt': symbol_bt
        }

# ----------------------
# Results Display Section
# ----------------------
if st.session_state['backtest_results'] is not None:
    # Unpack results from session state
    df_bt = st.session_state['backtest_results']['df_bt']
    metrics = st.session_state['backtest_results']['metrics']
    trades = st.session_state['backtest_results']['trades']
    short_window = st.session_state['backtest_results']['short_window']
    long_window = st.session_state['backtest_results']['long_window']
    symbol_bt = st.session_state['backtest_results']['symbol_bt']

    # --- Performance Metrics ---
    st.subheader("Performance Metrics")
    st.write({k: f"{v:.2%}" if 'Return' in k or 'Rate' in k else f"{v:.2f}" for k, v in metrics.items()})

    # --- Price & Moving Averages Chart ---
    st.subheader("Price & Moving Averages")
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df_bt['date'], df_bt['close'], label='Close Price')
    ax.plot(df_bt['date'], df_bt['short_ma'], label=f'Short MA ({short_window})')
    ax.plot(df_bt['date'], df_bt['long_ma'], label=f'Long MA ({long_window})')
    # Annotate buy/sell signals
    buys = df_bt[df_bt['positions'] == 1]
    sells = df_bt[df_bt['positions'] == -1]
    ax.plot(buys['date'], buys['close'], '^', markersize=10, color='g', label='Buy Signal')
    ax.plot(sells['date'], sells['close'], 'v', markersize=10, color='r', label='Sell Signal')
    ax.legend()
    st.pyplot(fig)

    # --- RSI Indicator Chart ---
    from backtest import calculate_rsi
    st.subheader("RSI Indicator")
    rsi_period = st.slider("RSI Period", 2, 30, 14)
    if len(df_bt) > rsi_period:
        try:
            df_bt['rsi'] = calculate_rsi(df_bt, period=rsi_period)
            df_bt['rsi'] = df_bt['rsi'].fillna(0)
            fig_rsi, ax_rsi = plt.subplots(figsize=(10, 2))
            ax_rsi.plot(df_bt['date'], df_bt['rsi'], label=f'RSI ({rsi_period})', color='purple')
            ax_rsi.axhline(70, color='red', linestyle='--', linewidth=1)
            ax_rsi.axhline(30, color='green', linestyle='--', linewidth=1)
            ax_rsi.set_ylabel('RSI')
            ax_rsi.set_ylim(0, 100)
            ax_rsi.legend()
            st.pyplot(fig_rsi)
        except Exception as e:
            st.warning(f"Could not calculate or plot RSI: {e}")
    else:
        st.warning("Not enough data to calculate RSI for this period.")

    # --- Equity Curve Chart (Strategy vs. Buy & Hold) ---
    df_bt['buy_hold_returns'] = df_bt['close'].pct_change().fillna(0)
    df_bt['buy_hold_equity'] = (1 + df_bt['buy_hold_returns']).cumprod()
    st.subheader("Equity Curve (Strategy vs. Buy & Hold)")
    df_bt['equity_curve'] = (1 + df_bt['strategy_returns']).cumprod()
    fig2, ax2 = plt.subplots(figsize=(10, 3))
    ax2.plot(df_bt['date'], df_bt['equity_curve'], label='Strategy Equity Curve')
    ax2.plot(df_bt['date'], df_bt['buy_hold_equity'], label='Buy & Hold Equity Curve', linestyle='--')
    ax2.set_ylabel('Equity (Growth of $1)')
    ax2.legend()
    st.pyplot(fig2)

    # --- Trade List Table & Download ---
    st.subheader("Trade List")
    st.dataframe(trades)
    st.download_button(
        label="Download Trade List as CSV",
        data=trades.to_csv(index=False),
        file_name=f"{symbol_bt}_trade_list.csv",
        mime="text/csv"
    )

    # --- Trade Statistics Summary ---
    st.subheader("Trade Statistics Summary")
    num_trades = len(trades)
    if num_trades > 1:
        trade_gains = trades['price'].diff().dropna()
        avg_gain = trade_gains.mean()
        holding_periods = pd.to_datetime(trades['date']).diff().dt.days.dropna()
        avg_holding = holding_periods.mean()
    else:
        avg_gain = 0
        avg_holding = 0
    st.write({
        'Number of Trades': num_trades,
        'Average Gain/Loss per Trade': f"{avg_gain:.2f}",
        'Average Holding Period (days)': f"{avg_holding:.1f}"
    })

    # --- Backtest Data Table & Download ---
    st.subheader("Backtest Data")
    st.dataframe(df_bt[['date', 'close', 'short_ma', 'long_ma', 'signal', 'positions', 'strategy_returns']])
    st.download_button(
        label="Download Results as CSV",
        data=df_bt.to_csv(index=False),
        file_name=f"{symbol_bt}_backtest_results.csv",
        mime="text/csv"
    )

    # --- Excel Export ---
    import io
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        metrics_df = pd.DataFrame(list(metrics.items()), columns=['Metric', 'Value'])
        metrics_df.to_excel(writer, sheet_name='Metrics', index=False)
        trades.to_excel(writer, sheet_name='Trade List', index=False)
        df_bt[['date', 'close', 'short_ma', 'long_ma', 'signal', 'positions', 'strategy_returns', 'buy_hold_equity']].to_excel(writer, sheet_name='Backtest Data', index=False)
    st.download_button(
        label="Download Excel Report",
        data=output.getvalue(),
        file_name=f"{symbol_bt}_backtest_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    ) 