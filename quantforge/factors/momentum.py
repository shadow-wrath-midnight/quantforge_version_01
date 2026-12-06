"""Price momentum factor."""
import pandas as pd


def momentum(close: pd.DataFrame, lookback: int = 126, skip: int = 21) -> pd.DataFrame:
    """Trailing compounded price return, excluding the most recent `skip` rows.

    Rows are sessions and columns are assets. A 126/21 setting measures the return from
    t-147 through t-21, avoiding the most recent month.
    """
    if lookback <= 0 or skip < 0:
        raise ValueError("lookback must be positive and skip cannot be negative.")
    if skip >= len(close):
        return close * float("nan")
    delayed = close.shift(skip)
    return delayed / delayed.shift(lookback) - 1.0
