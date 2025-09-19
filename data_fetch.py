import yfinance as yf
import pandas as pd
import sqlite3
from datetime import datetime

def setup_database(db_path: str = 'historical_data.db'):
    """
    Create the prices table if it doesn't exist.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS prices (
            symbol TEXT,
            date TEXT,
            open REAL,
            high REAL,
            low REAL,
            close REAL,
            adj_close REAL,
            volume INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def force_recreate_prices_table(db_path: str = 'historical_data.db'):
    """
    Drop and recreate the prices table for a clean schema.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('DROP TABLE IF EXISTS prices;')
    conn.commit()
    conn.close()
    setup_database(db_path)

def download_data(symbol: str, start: str, end: str) -> pd.DataFrame:
    """
    Download historical price data for a given symbol and date range.
    """
    df = yf.download(symbol, start=start, end=end)
    df = df.reset_index()  # Remove any index
    df['symbol'] = symbol
    # Flatten MultiIndex columns if present
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = ['_'.join([str(i) for i in col if i]).strip('_') for col in df.columns.values]
    return df

def store_data(df: pd.DataFrame, db_path: str = 'historical_data.db'):
    """
    Store DataFrame into SQLite database under 'prices' table.
    Handles all column renaming and missing columns robustly.
    """
    # Try to match both 'Open' and 'Open_SYMBOL' style columns
    rename_dict = {}
    for col in ['Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume']:
        for c in df.columns:
            if c.lower().startswith(col.lower()):
                rename_dict[c] = col.lower().replace(' ', '_')
    rename_dict['Date'] = 'date'
    rename_dict['symbol'] = 'symbol'
    df = df.rename(columns=rename_dict)
    # Ensure all required columns exist
    for col in ['symbol', 'date', 'open', 'high', 'low', 'close', 'volume']:
        if col not in df.columns:
            df[col] = None
    if 'adj_close' not in df.columns:
        df['adj_close'] = df['close']
    df = df[['symbol', 'date', 'open', 'high', 'low', 'close', 'adj_close', 'volume']]
    df.columns = [str(c) for c in df.columns]
    print('DataFrame columns:', df.columns)
    print('DataFrame head:')
    print(df.head())
    conn = sqlite3.connect(db_path)
    df.to_sql('prices', conn, if_exists='append', index=False)
    conn.close() 