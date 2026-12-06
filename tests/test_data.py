import pandas as pd
import pytest
from quantforge.data.validation import validate_prices
from quantforge.exceptions import DataValidationError


def test_validation_sorts_and_normalizes_symbols(sample_prices):
    frame = sample_prices.iloc[::-1].copy()
    frame["symbol"] = frame["symbol"].str.lower()
    result = validate_prices(frame)
    assert result["date"].is_monotonic_increasing
    assert set(result["symbol"]) == {"AAA", "BBB", "CCC"}


def test_duplicate_observations_rejected(sample_prices):
    frame = pd.concat([sample_prices, sample_prices.iloc[[0]]], ignore_index=True)
    with pytest.raises(DataValidationError, match="Duplicate"):
        validate_prices(frame)


def test_nonpositive_prices_rejected(sample_prices):
    frame = sample_prices.copy()
    frame.loc[0, "close"] = 0
    with pytest.raises(DataValidationError, match="positive"):
        validate_prices(frame)


def test_missing_columns_rejected():
    with pytest.raises(DataValidationError, match="Missing"):
        validate_prices(pd.DataFrame({"date": ["2024-01-01"]}))
