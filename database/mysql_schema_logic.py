from sqlalchemy import create_engine
import pandas as pd

# Connection String
DB_URL = "mysql+pymysql://<USER>:<PASSWORD>@<HOST>:<PORT>/finance_data"
engine = create_engine(DB_URL)

def normalize_and_store(df, table_name, if_exists='replace'):
    """Normalizes time columns to MySQL DATETIME format and ensures data types."""
    # Ensure 'time' is formatted correctly for MySQL
    df.rename(columns={'date': 'time', 'Date': 'time'}, inplace=True)
    df['time'] = pd.to_datetime(df['time']).dt.strftime('%Y-%m-%d %H:%M:%S')
    
    # Convert uint64 to int64 for MySQL compatibility
    for col in df.select_dtypes(include=['uint64']).columns:
        df[col] = df[col].astype('int64')
        
    # Load to database
    df.to_sql(name=table_name, con=engine, if_exists=if_exists, index=False)
    print(f"Data successfully stored in table '{table_name}'")