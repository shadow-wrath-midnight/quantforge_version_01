"""Backtest result container."""
from dataclasses import dataclass
import pandas as pd


@dataclass(frozen=True)
class BacktestResult:
    """Aligned outputs from one simulation."""

    asset_returns: pd.DataFrame
    weights: pd.DataFrame
    gross_returns: pd.Series
    turnover: pd.Series
    costs: pd.Series
    net_returns: pd.Series
    equity_curve: pd.Series

    def summary(self, periods_per_year: int = 252, risk_free_rate: float = 0.0) -> dict[str, float]:
        from quantforge.analytics.performance import performance_summary
        return performance_summary(
            self.net_returns, periods_per_year=periods_per_year, risk_free_rate=risk_free_rate
        )
