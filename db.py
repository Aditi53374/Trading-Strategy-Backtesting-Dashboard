import sqlite3
import pandas as pd

def get_data(symbol: str, start: str, end: str, db_path: str = 'historical_data.db') -> pd.DataFrame:
    """
    Fetch historical price data for a symbol between start and end dates from the database.
    """
    conn = sqlite3.connect(db_path)
    query = f"""
        SELECT date, open, high, low, close, adj_close, volume FROM prices
        WHERE symbol = ? AND date BETWEEN ? AND ?
        ORDER BY date
    """
    df = pd.read_sql(query, conn, params=(symbol, start, end), parse_dates=['date'])
    conn.close()
    return df 