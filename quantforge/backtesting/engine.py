"""Daily portfolio backtesting engine."""
from __future__ import annotations
import pandas as pd
from quantforge.config import BacktestConfig
from quantforge.exceptions import BacktestError
from quantforge.backtesting.result import BacktestResult


class BacktestEngine:
    """Simulate daily close-to-close returns using lagged target weights.

    Signals formed after close t become active for return t+1. Transaction costs are
    proportional to one-way turnover in target weights. The simulator assumes a fully
    invested long-only portfolio when target weights sum to one.
    """

    def __init__(self, config: BacktestConfig | None = None) -> None:
        self.config = config or BacktestConfig()

    def run(self, close: pd.DataFrame, target_weights: pd.DataFrame) -> BacktestResult:
        """Run a simulation on aligned wide close-price and target-weight matrices."""
        if close.empty or target_weights.empty:
            raise BacktestError("Prices and target weights cannot be empty.")
        if not close.index.equals(target_weights.index) or not close.columns.equals(target_weights.columns):
            raise BacktestError("Prices and target weights must have identical indexes and columns.")
        if not close.index.is_monotonic_increasing or close.index.has_duplicates:
            raise BacktestError("Price index must be sorted and unique.")
        if (target_weights.fillna(0) < -1e-12).any().any():
            raise BacktestError("This engine supports long-only weights.")
        row_sums = target_weights.fillna(0).sum(axis=1)
        if (row_sums > 1.000001).any():
            raise BacktestError("Target weights cannot exceed 100% gross exposure.")
        asset_returns = close.pct_change(fill_method=None)
        weights = target_weights.fillna(0.0).shift(1).fillna(0.0)
        # Renormalize only across assets with valid returns; missing observations are not zero returns.
        valid = asset_returns.notna()
        effective = weights.where(valid, 0.0)
        invested = effective.sum(axis=1)
        effective = effective.div(invested.where(invested > 0), axis=0).fillna(0.0)
        gross = (effective * asset_returns.fillna(0.0)).sum(axis=1)
        previous = weights.shift(1).fillna(0.0)
        turnover = (weights - previous).abs().sum(axis=1)
        # Costs are charged on portfolio target-weight changes, including the first deployment.
        costs = turnover * (self.config.cost_bps / 10_000.0)
        net = gross - costs
        equity = self.config.initial_capital * (1.0 + net.fillna(0.0)).cumprod()
        return BacktestResult(
            asset_returns=asset_returns, weights=weights, gross_returns=gross,
            turnover=turnover, costs=costs, net_returns=net, equity_curve=equity,
        )
