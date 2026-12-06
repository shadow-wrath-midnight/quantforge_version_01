"""Long-only portfolio weight construction."""
import pandas as pd


def top_n_equal_weight(scores: pd.DataFrame, n: int, *, min_score: float | None = None) -> pd.DataFrame:
    """Select the highest-scoring `n` assets per date and assign equal weights."""
    if n <= 0:
        raise ValueError("n must be positive.")
    weights = pd.DataFrame(0.0, index=scores.index, columns=scores.columns)
    for date, row in scores.iterrows():
        eligible = row.dropna()
        if min_score is not None:
            eligible = eligible[eligible >= min_score]
        selected = eligible.nlargest(n).index
        if len(selected):
            weights.loc[date, selected] = 1.0 / len(selected)
    return weights
