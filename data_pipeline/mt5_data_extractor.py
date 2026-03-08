import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime
from database.schema_logic import normalize_and_store

def fetch_mt5_range(symbol, start_date, end_date, timeframe=mt5.TIMEFRAME_H1):
    """
    Extracts intraday bars (OHLC) between two specific datetime coordinates.
    Example start_date: datetime(2024, 1, 1)
    """
    if not mt5.initialize():
        print("MT5 initialization failed")
        return

    # Fetching data for the specific range
    rates = mt5.copy_rates_range(symbol, timeframe, start_date, end_date)
    mt5.shutdown()
    
    if rates is None or len(rates) == 0:
        print("No data found for the specified MT5 range.")
        return

    df = pd.DataFrame(rates)
    df['time'] = pd.to_datetime(df['time'], unit='s')
    
    # Store in MySQL for strategy execution
    normalize_and_store(df, table_name="raw_mt5_intraday", if_exists="append")