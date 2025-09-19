import pandas as pd
import numpy as np

# ----------------------
# Moving Average Crossover Strategy
# ----------------------
def moving_average_crossover(df: pd.DataFrame, short_window: int = 20, long_window: int = 50) -> pd.DataFrame:
    """
    Add moving average crossover signals to the DataFrame.
    Buy when short MA crosses above long MA, sell when it crosses below.
    """
    df = df.copy()
    df['short_ma'] = df['close'].rolling(window=short_window, min_periods=1).mean()
    df['long_ma'] = df['close'].rolling(window=long_window, min_periods=1).mean()
    df['signal'] = 0
    df.loc[short_window:, 'signal'] = (
        df['short_ma'][short_window:] > df['long_ma'][short_window:]
    ).astype(int)
    df['positions'] = df['signal'].diff().fillna(0)
    return df

# ----------------------
# Performance Metrics Calculation
# ----------------------
def calculate_performance(df: pd.DataFrame) -> tuple:
    """
    Calculate performance metrics for the strategy and return both metrics and the modified DataFrame.
    Metrics: cumulative return, Sharpe ratio, max drawdown, win rate.
    """
    df = df.copy()
    df['returns'] = df['close'].pct_change().fillna(0)
    df['strategy_returns'] = df['returns'] * df['signal'].shift(1).fillna(0)
    cumulative_return = (1 + df['strategy_returns']).prod() - 1
    sharpe = (
        df['strategy_returns'].mean() / df['strategy_returns'].std(ddof=0)
        * np.sqrt(252)
        if df['strategy_returns'].std(ddof=0) != 0 else 0
    )
    max_drawdown = ((df['strategy_returns'].cumsum().cummax() - df['strategy_returns'].cumsum()).max())
    win_rate = (df['strategy_returns'] > 0).sum() / len(df['strategy_returns'])
    metrics = {
        'Cumulative Return': cumulative_return,
        'Sharpe Ratio': sharpe,
        'Max Drawdown': max_drawdown,
        'Win Rate': win_rate
    }
    return metrics, df

# ----------------------
# RSI Indicator Calculation
# ----------------------
def calculate_rsi(df: pd.DataFrame, period: int = 14) -> pd.Series:
    """
    Calculate the Relative Strength Index (RSI) for a given DataFrame and period.
    RSI measures momentum; values above 70 indicate overbought, below 30 indicate oversold.
    """
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period, min_periods=1).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period, min_periods=1).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi 