import numpy as np
import pandas as pd
import pytest
from quantforge.backtesting.engine import BacktestEngine
from quantforge.config import BacktestConfig
from quantforge.exceptions import BacktestError


def test_weights_are_lagged(close_matrix):
    weights = pd.DataFrame(0.0, index=close_matrix.index, columns=close_matrix.columns)
    weights.iloc[0, 0] = 1.0
    result = BacktestEngine(BacktestConfig(cost_bps=0)).run(close_matrix, weights)
    assert result.weights.iloc[0].sum() == 0
    assert result.weights.iloc[1, 0] == 1.0


def test_costs_reduce_returns(close_matrix):
    weights = pd.DataFrame(0.0, index=close_matrix.index, columns=close_matrix.columns)
    weights.iloc[0:, 0] = 1.0
    free = BacktestEngine(BacktestConfig(cost_bps=0)).run(close_matrix, weights)
    charged = BacktestEngine(BacktestConfig(cost_bps=20)).run(close_matrix, weights)
    assert charged.net_returns.iloc[1] < free.net_returns.iloc[1]


def test_weight_overexposure_rejected(close_matrix):
    weights = pd.DataFrame(1.0, index=close_matrix.index, columns=close_matrix.columns)
    with pytest.raises(BacktestError, match="100%"):
        BacktestEngine().run(close_matrix, weights)


def test_alignment_mismatch_rejected(close_matrix):
    weights = pd.DataFrame(0.0, index=close_matrix.index[:-1], columns=close_matrix.columns)
    with pytest.raises(BacktestError, match="identical"):
        BacktestEngine().run(close_matrix, weights)
