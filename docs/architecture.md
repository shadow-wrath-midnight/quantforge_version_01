# Architecture

QuantForge follows a layered design:

1. **Data boundary** (`quantforge.data`) validates external observations before research code uses them.
2. **Research primitives** (`factors`, `analytics`, `risk`) implement small, testable mathematical functions.
3. **Portfolio construction** transforms cross-sectional scores into constrained target weights.
4. **Simulation** (`backtesting`) defines when weights become active and applies costs.
5. **Interfaces** (`cli.py`, examples) orchestrate components without duplicating calculations.

## Design decisions

- Long-form price data is the canonical storage shape: `(date, symbol, fields...)`.
- Wide close-price matrices are used for time-series calculations.
- Signal weights are shifted by one row before returns are earned.
- The simulator uses a common session calendar and rejects ambiguous duplicate observations.
- Missing returns are treated as unavailable, not as zero. Portfolio weights are renormalized over
  assets with valid returns for each session; this behavior is explicit and documented.
- Functions return pandas objects with labels retained to reduce alignment mistakes.

## Extension boundaries

Data providers should implement the same normalized schema as `load_prices`. A future provider
can be added without changing factor or backtest logic. Execution models should be injected into
the engine rather than hidden in strategy code.
