import numpy as np
import pandas as pd
from quantforge.analytics.performance import performance_summary
from quantforge.risk.var import historical_var, historical_cvar
from quantforge.risk.covariance import risk_contributions


def test_performance_summary_positive_returns():
    returns = pd.Series([0.01] * 252)
    summary = performance_summary(returns)
    assert summary["total_return"] > 0
    assert summary["max_drawdown"] == 0


def test_cvar_is_at_least_var_for_loss_tail():
    returns = pd.Series([-0.10, -0.05, -0.02, 0.0, 0.01, 0.02])
    assert historical_cvar(returns, 0.8) >= historical_var(returns, 0.8)


def test_risk_contributions_sum_to_volatility():
    cov = pd.DataFrame([[0.04, 0.01], [0.01, 0.09]], index=["A", "B"], columns=["A", "B"])
    weights = pd.Series([0.5, 0.5], index=["A", "B"])
    contributions = risk_contributions(weights, cov)
    portfolio_vol = np.sqrt(weights.to_numpy() @ cov.to_numpy() @ weights.to_numpy())
    assert np.isclose(contributions.sum(), portfolio_vol)
