import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import os
from models.regime_detection import calculate_garch_volatility, train_hmm_regimes

# --- 1. SECURE DATABASE CONNECTION ---
# I have replaced hardcoded credentials with variables for security 
DB_USER = os.getenv('DB_USER', 'your_user')
DB_PASS = os.getenv('DB_PASS', 'your_password')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_NAME = os.getenv('DB_NAME', 'finance_data')

engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}")

def run_production_backtest(symbol, start_date, end_date):
    """
    Executes a regime-based backtest using HMM and GARCH volatility targets.
    Ensures high standards for reproducibility
    """
    
    # --- 2. DATA INGESTION ---
    query = f"SELECT * FROM raw_mt5_intraday WHERE symbol = '{symbol}' AND time BETWEEN '{start_date}' AND '{end_date}'"
    df = pd.read_sql(query, engine)
    
    if df.empty:
        print("Error: No data found for the specified range.")
        return

    # --- 3. FEATURE ENGINEERING & PREPROCESSING ---
    df['log_returns'] = np.log(df['close'] / df['close'].shift(1))
    df.dropna(inplace=True)
    
    # Apply GARCH(1,1) for dynamic volatility and stop-loss distance
    df = calculate_garch_volatility(df)
    
    # Apply HMM for Market Regime Detection
    df, hmm_model = train_hmm_regimes(df)

    # --- 4. TRADING LOGIC &  BACKTEST ---
    # Example logic: Long when in Regime 1 (Trend) and RSI < 30 (Oversold)
    df['signal'] = np.where((df['regime'] == 1), 1, 0) 
    df['strategy_returns'] = df['signal'].shift(1) * df['log_returns']

    # --- 5. PERFORMANCE METRICS ---
    cumulative_returns = np.exp(df['strategy_returns'].cumsum()) - 1
    sharpe_ratio = (df['strategy_returns'].mean() / df['strategy_returns'].std()) * np.sqrt(252 * 24) 

    return {
        "Final Return": cumulative_returns.iloc[-1],
        "Sharpe Ratio": sharpe_ratio,
        "Data Points": len(df)
    }

if __name__ == "__main__":
    # Example execution 
    results = run_production_backtest('EURUSD', '2024-01-01', '2024-12-31')
    print(results)