import pandas as pd
import pytest
from quantforge.research.validation import walk_forward_splits
from quantforge.research.statistics import information_coefficient


def test_walk_forward_splits_are_chronological():
    index = pd.date_range("2020-01-01", periods=20)
    splits = walk_forward_splits(index, train_size=10, test_size=4)
    assert len(splits) == 2
    assert splits[0][0][-1] < splits[0][1][0]


def test_walk_forward_rejects_unsorted_index():
    index = pd.Index([3, 1, 2])
    with pytest.raises(ValueError):
        walk_forward_splits(index, train_size=1, test_size=1)


def test_information_coefficient_positive():
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    assert information_coefficient(x, y) > 0.99
