"""Command-line interface."""
from pathlib import Path
import typer
from rich.console import Console
from rich.table import Table
import pandas as pd
from quantforge.data.synthetic import make_synthetic_prices
from quantforge.data.io import load_prices, save_prices
from quantforge.factors.momentum import momentum
from quantforge.portfolio.weights import top_n_equal_weight
from quantforge.backtesting.engine import BacktestEngine
from quantforge.config import BacktestConfig

app = typer.Typer(help="QuantForge quantitative research toolkit.")
console = Console()


@app.command("make-data")
def make_data(
    output: Path = typer.Option(Path("data/sample_prices.csv"), "--output", "-o"),
    periods: int = typer.Option(800, min=2),
    seed: int = typer.Option(7),
) -> None:
    """Generate deterministic synthetic OHLCV observations."""
    frame = make_synthetic_prices(periods=periods, seed=seed)
    save_prices(frame, output)
    console.print(f"[green]Wrote {len(frame):,} observations to {output}[/green]")


@app.command()
def backtest(
    data: Path,
    lookback: int = typer.Option(126, min=2),
    top_n: int = typer.Option(5, min=1),
    cost_bps: float = typer.Option(10.0, min=0),
) -> None:
    """Run a simple long-only momentum backtest from an OHLCV CSV."""
    frame = load_prices(data)
    close = frame.pivot(index="date", columns="symbol", values="close").sort_index()
    scores = momentum(close, lookback=lookback, skip=21)
    weights = top_n_equal_weight(scores, n=top_n)
    result = BacktestEngine(BacktestConfig(cost_bps=cost_bps)).run(close, weights)
    table = Table(title="QuantForge backtest summary")
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    for key, value in result.summary().items():
        table.add_row(key, f"{value:.4f}" if pd.notna(value) else "n/a")
    console.print(table)
    console.print(f"Final equity: ${result.equity_curve.iloc[-1]:,.2f}")


if __name__ == "__main__":
    app()
