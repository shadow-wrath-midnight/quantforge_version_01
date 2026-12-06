import numpy as np
import pandas as pd
import pytest
from quantforge.factors.momentum import momentum
from quantforge.factors.volatility import realized_volatility
from quantforge.factors.scoring import zscore_by_date
from quantforge.portfolio.weights import top_n_equal_weight


def test_momentum_known_result():
    close = pd.DataFrame({"A": [100, 110, 121, 133.1, 146.41]})
    result = momentum(close, lookback=2, skip=1)
    assert np.isclose(result.iloc[3, 0], 0.21)


def test_volatility_requires_two_periods():
    with pytest.raises(ValueError):
        realized_volatility(pd.DataFrame({"A": [0.1, 0.2]}), window=1)


def test_cross_sectional_zscores_have_zero_mean():
    frame = pd.DataFrame([[1.0, 2.0, 3.0]], columns=list("ABC"))
    result = zscore_by_date(frame, winsorize=None)
    assert np.isclose(result.iloc[0].mean(), 0.0)


def test_top_n_weights_sum_to_one():
    scores = pd.DataFrame([[1, 3, 2], [float("nan")] * 3], columns=list("ABC"))
    weights = top_n_equal_weight(scores, 2)
    assert np.isclose(weights.iloc[0].sum(), 1.0)
    assert (weights.iloc[0] >= 0).all()
    assert weights.iloc[1].sum() == 0
