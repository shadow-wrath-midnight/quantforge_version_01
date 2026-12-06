"""File-based market data input/output."""
from pathlib import Path
import pandas as pd
from quantforge.data.validation import validate_prices


def load_prices(path: str | Path) -> pd.DataFrame:
    """Load and validate a CSV file using the QuantForge OHLCV schema."""
    return validate_prices(pd.read_csv(path))


def save_prices(frame: pd.DataFrame, path: str | Path) -> None:
    """Validate and write normalized prices to CSV."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    validate_prices(frame).to_csv(destination, index=False)
