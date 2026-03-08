import yfinance as yf
from database.schema_logic import normalize_and_store

def fetch_yahoo_data(symbol, start_date, end_date):
    """Extracts historical daily data from Yahoo Finance."""
    print(f"Fetching {symbol} from Yahoo Finance...")
    ticker = yf.Ticker(symbol)
    df = ticker.history(start=start_date, end=end_date)
    
    # Standardize column names for the SQL database
    df.reset_index(inplace=True)
    df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
    
    # Push to MySQL 'raw_yahoo_data' table
    normalize_and_store(df, table_name="raw_yahoo_data", if_exists="append")