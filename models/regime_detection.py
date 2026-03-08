from arch import arch_model
from hmmlearn.hmm import GaussianHMM
import numpy as np

def calculate_garch_volatility(df):
    """Calculates conditional volatility using a GARCH(1,1) model."""
    scaled_returns = df['log_returns'] * 100 
    am = arch_model(scaled_returns, vol='Garch', p=1, q=1, rescale=False)
    res = am.fit(disp='off', show_warning=False)
    
    # Return annualized volatility and dynamic stop distance
    df['garch_vol'] = res.conditional_volatility / 100
    df['stop_distance_pct'] = 1.51 * df['garch_vol'] # Optimized boundary
    return df

def train_hmm_regimes(df, components=3):
    """Trains a Gaussian Hidden Markov Model to identify market regimes."""
    X_train = df[['log_returns', 'garch_vol']].values
    model = GaussianHMM(
        n_components=components, 
        covariance_type="diag", 
        n_iter=1000, 
        random_state=42
    )
    model.fit(X_train)
    df['regime'] = model.predict(X_train)
    return df, model