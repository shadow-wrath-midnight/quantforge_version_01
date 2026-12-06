"""Research validation and statistical utilities."""
from quantforge.research.validation import walk_forward_splits
from quantforge.research.statistics import information_coefficient, linear_regression

__all__ = ["walk_forward_splits", "information_coefficient", "linear_regression"]
