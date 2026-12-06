"""Small statistical research helpers."""
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm


def information_coefficient(scores: pd.Series, forward_returns: pd.Series, method: str = "spearman") -> float:
    """Cross-sectional rank or Pearson correlation between scores and forward returns."""
    aligned = pd.concat([scores, forward_returns], axis=1).dropna()
    if len(aligned) < 3:
        return float("nan")
    if method == "spearman":
        return float(stats.spearmanr(aligned.iloc[:, 0], aligned.iloc[:, 1]).statistic)
    if method == "pearson":
        return float(stats.pearsonr(aligned.iloc[:, 0], aligned.iloc[:, 1]).statistic)
    raise ValueError("method must be 'spearman' or 'pearson'.")


def linear_regression(y: pd.Series, x: pd.DataFrame, *, add_constant: bool = True):
    """Fit OLS after aligning observations and dropping incomplete rows."""
    data = pd.concat([y.rename("target"), x], axis=1).dropna()
    if len(data) <= x.shape[1] + int(add_constant):
        raise ValueError("Insufficient complete observations for regression.")
    design = sm.add_constant(data.drop(columns="target"), has_constant="add") if add_constant else data.drop(columns="target")
    return sm.OLS(data["target"], design).fit()
