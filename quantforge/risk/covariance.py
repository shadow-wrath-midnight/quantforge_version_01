"""Covariance and component risk calculations."""
import numpy as np
import pandas as pd


def covariance_matrix(returns: pd.DataFrame, *, annualize: bool = True, periods_per_year: int = 252) -> pd.DataFrame:
    """Estimate sample covariance matrix, optionally annualized."""
    if periods_per_year <= 0:
        raise ValueError("periods_per_year must be positive.")
    cov = returns.dropna(how="all").cov()
    return cov * periods_per_year if annualize else cov


def risk_contributions(weights: pd.Series, covariance: pd.DataFrame) -> pd.Series:
    """Calculate each asset's contribution to portfolio volatility.

    Contributions sum to portfolio volatility when covariance is positive semidefinite and
    portfolio volatility is non-zero.
    """
    aligned = weights.reindex(covariance.index).fillna(0.0)
    cov = covariance.loc[aligned.index, aligned.index].to_numpy(dtype=float)
    w = aligned.to_numpy(dtype=float)
    variance = float(w @ cov @ w)
    if variance <= 0:
        raise ValueError("Portfolio variance must be positive.")
    marginal = cov @ w / np.sqrt(variance)
    return pd.Series(w * marginal, index=aligned.index, name="risk_contribution")
