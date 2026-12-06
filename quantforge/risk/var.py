"""Historical Value at Risk and Conditional Value at Risk."""
import pandas as pd


def historical_var(returns: pd.Series, confidence: float = 0.95) -> float:
    """Return positive-loss historical VaR at the requested confidence level."""
    _validate_confidence(confidence)
    clean = returns.dropna()
    if clean.empty:
        raise ValueError("At least one return observation is required.")
    return float(-clean.quantile(1.0 - confidence))


def historical_cvar(returns: pd.Series, confidence: float = 0.95) -> float:
    """Return positive-loss expected shortfall, averaging observations beyond VaR."""
    _validate_confidence(confidence)
    clean = returns.dropna()
    if clean.empty:
        raise ValueError("At least one return observation is required.")
    threshold = clean.quantile(1.0 - confidence)
    tail = clean[clean <= threshold]
    return float(-tail.mean())


def _validate_confidence(confidence: float) -> None:
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must be strictly between zero and one.")
