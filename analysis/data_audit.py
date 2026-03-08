import numpy as np
import pandas as pd

def calculate_purity_metrics(df, test_col, benchmark_col="close_eodhd"):
    """Calculates RMSE, MAE, and Pearson Correlation to validate data accuracy."""
    
    # Mean Absolute Error (MAE)
    abs_errors = np.abs(df[benchmark_col] - df[test_col])
    mae = np.mean(abs_errors)
    
    # Root Mean Squared Error (RMSE) - Penalizes large outliers
    rmse = np.sqrt(np.mean((df[benchmark_col] - df[test_col])**2))
    
    # Pearson Correlation - Directional accuracy
    correlation = df[benchmark_col].corr(df[test_col])
    
    # Volatility Analysis (Annualized)
    log_returns_test = np.log(df[test_col] / df[test_col].shift(1))
    vol_test = np.std(log_returns_test) * np.sqrt(252)
    
    return {
        "MAE": mae,
        "RMSE": rmse,
        "Correlation": correlation,
        "Volatility": vol_test
    }