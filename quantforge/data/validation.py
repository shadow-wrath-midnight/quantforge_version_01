"""Validation for normalized long-form OHLCV data."""
from __future__ import annotations
import pandas as pd
from quantforge.exceptions import DataValidationError

REQUIRED_COLUMNS = {"date", "symbol", "open", "high", "low", "close", "volume"}
PRICE_COLUMNS = ["open", "high", "low", "close"]


def validate_prices(frame: pd.DataFrame, *, require_ohlc_consistency: bool = True) -> pd.DataFrame:
    """Validate and return a defensive, normalized copy of long-form OHLCV data.

    Duplicate `(date, symbol)` rows, non-positive prices, negative volume, malformed dates,
    and impossible OHLC ranges are rejected rather than silently repaired.
    """
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise DataValidationError(f"Missing required columns: {sorted(missing)}")
    data = frame.loc[:, sorted(REQUIRED_COLUMNS)].copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce").dt.tz_localize(None)
    if data["date"].isna().any():
        raise DataValidationError("Column 'date' contains invalid or missing dates.")
    data["symbol"] = data["symbol"].astype("string").str.strip().str.upper()
    if data["symbol"].isna().any() or data["symbol"].eq("").any():
        raise DataValidationError("Symbols must be non-empty.")
    for col in PRICE_COLUMNS + ["volume"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    if data[PRICE_COLUMNS + ["volume"]].isna().any().any():
        raise DataValidationError("Price and volume fields must be numeric and non-null.")
    if (data[PRICE_COLUMNS] <= 0).any().any():
        raise DataValidationError("OHLC prices must be strictly positive.")
    if (data["volume"] < 0).any():
        raise DataValidationError("Volume cannot be negative.")
    if require_ohlc_consistency:
        invalid = (
            (data["high"] < data[["open", "close", "low"]].max(axis=1))
            | (data["low"] > data[["open", "close", "high"]].min(axis=1))
        )
        if invalid.any():
            raise DataValidationError("OHLC values are internally inconsistent.")
    if data.duplicated(["date", "symbol"]).any():
        raise DataValidationError("Duplicate (date, symbol) observations found.")
    return data.sort_values(["date", "symbol"]).reset_index(drop=True)
