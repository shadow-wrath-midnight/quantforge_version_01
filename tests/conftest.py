import pandas as pd
import pytest
from quantforge.data.synthetic import make_synthetic_prices


@pytest.fixture
def sample_prices():
    return make_synthetic_prices(symbols=["AAA", "BBB", "CCC"], periods=80, seed=11)


@pytest.fixture
def close_matrix(sample_prices):
    return sample_prices.pivot(index="date", columns="symbol", values="close").sort_index()
