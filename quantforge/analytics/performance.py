"""Portfolio-level performance statistics."""
import numpy as np
import pandas as pd
from quantforge.analytics.returns import drawdown_series


def performance_summary(
    returns: pd.Series,
    *,
    periods_per_year: int = 252,
    risk_free_rate: float = 0.0,
) -> dict[str, float]:
    """Calculate common annualized metrics from periodic simple returns."""
    r = returns.dropna().astype(float)
    if r.empty:
        return {k: float("nan") for k in (
            "total_return", "cagr", "annualized_volatility", "sharpe",
            "sortino", "max_drawdown", "calmar"
        )}
    if periods_per_year <= 0:
        raise ValueError("periods_per_year must be positive.")
    wealth = (1 + r).cumprod()
    years = len(r) / periods_per_year
    total = float(wealth.iloc[-1] - 1)
    cagr = float(wealth.iloc[-1] ** (1 / years) - 1) if wealth.iloc[-1] > 0 else float("nan")
    vol = float(r.std(ddof=1) * np.sqrt(periods_per_year)) if len(r) > 1 else float("nan")
    rf_period = (1 + risk_free_rate) ** (1 / periods_per_year) - 1
    excess = r - rf_period
    sharpe = float(excess.mean() / excess.std(ddof=1) * np.sqrt(periods_per_year)) if len(r) > 1 and excess.std(ddof=1) > 0 else float("nan")
    downside = np.minimum(excess.to_numpy(), 0.0)
    downside_dev = float(np.sqrt(np.mean(downside ** 2)) * np.sqrt(periods_per_year))
    sortino = float(excess.mean() * periods_per_year / downside_dev) if downside_dev > 0 else float("nan")
    max_dd = float(drawdown_series(r).min())
    calmar = float(cagr / abs(max_dd)) if max_dd < 0 else float("nan")
    return {
        "total_return": total, "cagr": cagr, "annualized_volatility": vol,
        "sharpe": sharpe, "sortino": sortino, "max_drawdown": max_dd, "calmar": calmar,
    }
