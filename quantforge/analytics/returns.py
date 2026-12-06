"""Return and drawdown calculations."""
import pandas as pd


def simple_returns(prices: pd.DataFrame | pd.Series) -> pd.DataFrame | pd.Series:
    """Compute simple percentage returns; first observation remains NaN."""
    if (prices <= 0).any().any() if isinstance(prices, pd.DataFrame) else (prices <= 0).any():
        raise ValueError("Prices must be positive.")
    return prices.pct_change(fill_method=None)


def drawdown_series(returns: pd.Series) -> pd.Series:
    """Compute drawdown from a return series, including an initial wealth value of one."""
    clean = returns.fillna(0.0)
    wealth = (1.0 + clean).cumprod()
    return wealth / wealth.cummax() - 1.0
