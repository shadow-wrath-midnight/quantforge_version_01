"""Time-ordered validation utilities."""
import pandas as pd


def walk_forward_splits(
    index: pd.Index,
    *,
    train_size: int,
    test_size: int,
    step_size: int | None = None,
) -> list[tuple[pd.Index, pd.Index]]:
    """Create expanding-window train/test splits without shuffling observations."""
    if train_size <= 0 or test_size <= 0:
        raise ValueError("train_size and test_size must be positive.")
    step = step_size or test_size
    if step <= 0:
        raise ValueError("step_size must be positive.")
    if not index.is_monotonic_increasing or index.has_duplicates:
        raise ValueError("index must be sorted and unique.")
    splits = []
    train_end = train_size
    while train_end + test_size <= len(index):
        splits.append((index[:train_end], index[train_end:train_end + test_size]))
        train_end += step
    return splits
