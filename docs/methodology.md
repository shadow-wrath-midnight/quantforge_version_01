# Methodology

## Returns

Simple close-to-close return is `P[t] / P[t-1] - 1`. The first observation is undefined.
Annualized volatility uses sample standard deviation multiplied by `sqrt(periods_per_year)`.
Sharpe uses arithmetic mean excess return divided by sample standard deviation, annualized by
`sqrt(periods_per_year)`.

## Momentum

The default momentum factor is the trailing compounded price return over a lookback window,
excluding the most recent `skip` sessions. It is a price-momentum proxy, not a total-return
factor unless input prices include distributions.

## Portfolio formation

Eligible assets are ranked by score on each formation date. The top `n` receive equal weights.
Weights are long-only, sum to one when at least one eligible asset exists, and otherwise sum to
zero. No leverage or shorting is used by the reference implementation.

## Backtest accounting

Target weights are shifted one session. Portfolio gross return is the weighted sum of asset
returns. One-way turnover is `sum(abs(w[t] - w[t-1]))`; estimated cost is turnover multiplied
by `cost_bps / 10_000`. Net return is gross return less cost.

This convention is intentionally simple. It approximates proportional trading costs and does not
simulate intraday order execution, spread dynamics, nonlinear market impact, or cash interest.
