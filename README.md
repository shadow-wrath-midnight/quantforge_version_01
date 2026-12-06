# QuantForge

**A research-grade Python toolkit for systematic portfolio research.**

QuantForge provides a transparent workflow for market-data validation, factor construction,
portfolio formation, realistic daily backtesting, performance attribution, and risk analysis.
It is designed as an extensible engineering project rather than a black-box strategy optimizer.

> **Research software, not investment advice.** Historical simulations are not forecasts.
> The included sample data is synthetic. Real-world results depend on data quality, corporate
> actions, execution assumptions, universe construction, and point-in-time availability.

## Highlights

- Strict OHLCV validation and explicit missing-data handling.
- Momentum, volatility, and value-factor primitives.
- Cross-sectional score normalization and long-only portfolio construction.
- Daily backtesting with next-period execution, turnover, configurable commissions and slippage.
- Annualized return/volatility, Sharpe, Sortino, drawdown, CAGR, and Calmar metrics.
- Historical VaR and CVaR, covariance estimates, and portfolio risk contributions.
- Walk-forward date splits and statistical utilities.
- Deterministic synthetic dataset and end-to-end example.
- Typed configuration, structured exceptions, logging, CLI, and unit tests.

## Quick start

Python 3.10 or newer is required.

```bash
git clone https://github.com/YOUR_USERNAME/quantforge.git
cd quantforge
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

Run the end-to-end demo:

```bash
python examples/run_demo.py
```

Create synthetic OHLCV data:

```bash
quantforge make-data --output data/sample_prices.csv
```

Run a momentum backtest:

```bash
quantforge backtest data/sample_prices.csv --lookback 126 --top-n 5 --cost-bps 10
```

## Project layout

```text
quantforge/
├── quantforge/
│   ├── analytics/       # Return and performance statistics
│   ├── backtesting/     # Portfolio simulator and result objects
│   ├── data/            # Schemas, validation, CSV and synthetic data
│   ├── factors/         # Momentum, volatility, value and scoring
│   ├── portfolio/       # Weight construction and constraints
│   ├── risk/            # VaR, CVaR, covariance and risk contribution
│   ├── research/        # Walk-forward splits and statistical tests
│   ├── config.py
│   ├── cli.py
│   └── exceptions.py
├── examples/
├── tests/
└── docs/
```

## Data contract

CSV input uses one row per asset per session and these columns:

| Column | Meaning |
|---|---|
| `date` | Session date, parseable by pandas |
| `symbol` | Stable instrument identifier |
| `open`, `high`, `low`, `close` | Unadjusted or consistently adjusted prices |
| `volume` | Non-negative traded volume |

Prices must be positive. For production research, use consistently split/dividend-adjusted
prices and point-in-time identifiers. Do not combine adjusted close with unadjusted OHLC
without documenting the consequences. QuantForge does not currently resolve delistings,
ticker changes, dividends, or corporate actions automatically.

## Methodology and timing

The sample momentum strategy calculates signals using closing prices through session *t*,
then applies target weights during session *t+1*. This one-session delay avoids using the
same close both to observe a signal and to claim execution at that close. The simulator
charges estimated costs on changes in target weights. It assumes daily close-to-close asset
returns and does not model intraday fills, market impact, borrow fees, taxes, or partial fills.

The demo uses a simple long-only equal-weight selection among the top-ranked eligible assets.
The strategy is intentionally interpretable; it is not presented as an alpha claim.

### Important research caveats

1. **Look-ahead bias:** signals are lagged before portfolio returns are applied.
2. **Survivorship bias:** the demo universe is synthetic and does not solve historical universe
   membership. Real studies should use point-in-time constituents and include delisted assets.
3. **Corporate actions:** ensure prices and total-return assumptions are internally consistent.
4. **Parameter mining:** evaluate a predeclared parameter set and use untouched out-of-sample data.
5. **Costs:** cost basis points are a simple approximation, not a market-impact model.
6. **Missing observations:** missing asset prices are not silently forward-filled by the engine.

## Architecture

- Public functions validate inputs at module boundaries.
- Core calculations are pure functions where practical.
- `BacktestEngine` owns execution timing and cost application.
- `BacktestResult` is an immutable result container around aligned pandas objects.
- Configuration is explicit and serializable.

See [architecture notes](docs/architecture.md), [methodology](docs/methodology.md),
and [development guide](docs/development.md).

## Extending the project

Good next engineering milestones:

- Point-in-time fundamental data store with publication timestamps.
- Historical universe membership and delisting-return support.
- Event-driven execution simulator with orders, fills, and partial fills.
- Factor neutralization and Fama–MacBeth regressions.
- PostgreSQL repository implementation and data lineage.
- Walk-forward hyperparameter evaluation with multiple-testing controls.

## License

MIT.
