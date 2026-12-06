"""Cross-sectional factor normalization and combination."""
import pandas as pd


def zscore_by_date(frame: pd.DataFrame, *, winsorize: float | None = 3.0) -> pd.DataFrame:
    """Normalize each date cross-sectionally, optionally clipping extreme z-scores."""
    if winsorize is not None and winsorize <= 0:
        raise ValueError("winsorize must be positive or None.")
    mean = frame.mean(axis=1)
    std = frame.std(axis=1, ddof=1).replace(0, float("nan"))
    scores = frame.sub(mean, axis=0).div(std, axis=0)
    return scores.clip(-winsorize, winsorize) if winsorize is not None else scores


def combine_factors(
    factors: dict[str, pd.DataFrame],
    weights: dict[str, float] | None = None,
) -> pd.DataFrame:
    """Combine aligned factor matrices after date-wise z-score normalization."""
    if not factors:
        raise ValueError("At least one factor is required.")
    names = list(factors)
    weights = weights or {name: 1.0 for name in names}
    if set(weights) != set(names):
        raise ValueError("Factor weights must be provided for every factor and no others.")
    if sum(abs(v) for v in weights.values()) == 0:
        raise ValueError("At least one factor weight must be non-zero.")
    normalized = [zscore_by_date(factors[n]) * weights[n] for n in names]
    numerator = sum(x.fillna(0.0) for x in normalized)
    denominator = sum(x.notna().astype(float) * abs(weights[n]) for n, x in zip(names, normalized))
    return numerator.div(denominator.replace(0, float("nan")))
