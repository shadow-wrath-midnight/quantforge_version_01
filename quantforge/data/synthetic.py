"""Deterministic synthetic market data for examples and tests."""
import numpy as np
import pandas as pd


def make_synthetic_prices(
    symbols: list[str] | None = None,
    periods: int = 800,
    seed: int = 7,
    start: str = "2018-01-02",
) -> pd.DataFrame:
    """Create reproducible OHLCV data with heterogeneous drift and volatility.

    Synthetic data is useful for software demonstrations, not for drawing market conclusions.
    """
    if periods < 2:
        raise ValueError("periods must be at least 2")
    symbols = symbols or ["ALFA", "BRAV", "CHAR", "DELT", "ECHO", "FOXT", "GOLF", "HOTL"]
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range(start=start, periods=periods)
    rows: list[dict] = []
    for i, symbol in enumerate(symbols):
        drift = 0.00015 + i * 0.000025
        vol = 0.008 + (i % 4) * 0.002
        returns = rng.normal(drift, vol, periods)
        close = 50.0 * np.cumprod(1.0 + returns)
        overnight = rng.normal(0, vol * 0.25, periods)
        open_price = close / (1 + rng.normal(0, vol * 0.35, periods))
        high = np.maximum(open_price, close) * (1 + np.abs(overnight) * 0.5)
        low = np.minimum(open_price, close) * (1 - np.abs(overnight) * 0.5)
        volume = rng.integers(100_000, 2_000_000, periods)
        for j, date in enumerate(dates):
            rows.append({
                "date": date, "symbol": symbol, "open": open_price[j],
                "high": high[j], "low": low[j], "close": close[j],
                "volume": int(volume[j]),
            })
    return pd.DataFrame(rows)
