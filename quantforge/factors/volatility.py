"""Historical realized volatility factor."""
import numpy as np
import pandas as pd


def realized_volatility(returns: pd.DataFrame, window: int = 63, annualize: bool = True) -> pd.DataFrame:
    """Rolling sample standard deviation of returns."""
    if window < 2:
        raise ValueError("window must be at least 2.")
    result = returns.rolling(window, min_periods=window).std(ddof=1)
    return result * np.sqrt(252) if annualize else result
