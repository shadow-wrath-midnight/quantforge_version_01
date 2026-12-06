"""Fundamental value-factor helpers."""
import pandas as pd


def earnings_yield(earnings: pd.Series, market_cap: pd.Series) -> pd.Series:
    """Compute earnings yield, rejecting invalid market capitalization values."""
    if (market_cap <= 0).any():
        raise ValueError("Market capitalization must be positive.")
    return earnings / market_cap


def book_to_market(book_equity: pd.Series, market_cap: pd.Series) -> pd.Series:
    """Compute book-to-market ratio. Negative book equity is retained as a valid observation."""
    if (market_cap <= 0).any():
        raise ValueError("Market capitalization must be positive.")
    return book_equity / market_cap
