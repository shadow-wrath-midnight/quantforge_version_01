"""End-to-end deterministic QuantForge demonstration."""
from pathlib import Path
import pandas as pd
from quantforge.data.synthetic import make_synthetic_prices
from quantforge.factors.momentum import momentum
from quantforge.portfolio.weights import top_n_equal_weight
from quantforge.backtesting.engine import BacktestEngine
from quantforge.config import BacktestConfig
from quantforge.risk.var import historical_var, historical_cvar


def main() -> None:
    prices = make_synthetic_prices(periods=900, seed=21)
    close = prices.pivot(index="date", columns="symbol", values="close").sort_index()
    scores = momentum(close, lookback=126, skip=21)
    weights = top_n_equal_weight(scores, n=3)
    result = BacktestEngine(BacktestConfig(initial_capital=100_000, cost_bps=8)).run(close, weights)
    print("Performance")
    for metric, value in result.summary().items():
        print(f"  {metric:24s} {value: .4f}")
    print(f"  {'final_equity':24s} ${result.equity_curve.iloc[-1]:,.2f}")
    print(f"  {'historical_var_95':24s} {historical_var(result.net_returns): .4%}")
    print(f"  {'historical_cvar_95':24s} {historical_cvar(result.net_returns): .4%}")
    output = Path("artifacts")
    output.mkdir(exist_ok=True)
    result.equity_curve.rename("equity").to_csv(output / "equity_curve.csv")
    result.net_returns.rename("net_return").to_csv(output / "daily_returns.csv")
    print(f"\nWrote result files to {output.resolve()}")


if __name__ == "__main__":
    main()
