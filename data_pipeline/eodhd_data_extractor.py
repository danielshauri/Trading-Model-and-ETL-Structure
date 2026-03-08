import requests
import pandas as pd
from database.schema_logic import normalize_and_store

API_TOKEN = "YOUR_EODHD_API_KEY"

def fetch_eodhd_data(symbol, start_date, end_date, api_token=API_TOKEN):
    """
    Extracts institutional-grade EOD data within a specific date range.
    Format for dates: 'YYYY-MM-DD'
    """
    url = (f"https://eodhd.com/api/eod/{symbol}?"
           f"from={start_date}&to={end_date}&api_token={api_token}&fmt=json")
    
    response = requests.get(url)
    if response.status_code == 200:
        df = pd.DataFrame(response.json())
        df['date'] = pd.to_datetime(df['date'])
        
        # Storing for Data Audit baseline
        normalize_and_store(df, table_name="benchmark_eodhd", if_exists="replace")
    else:
        print(f"Failed to fetch EODHD data. Status: {response.status_code}")