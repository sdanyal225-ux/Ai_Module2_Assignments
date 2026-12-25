"""Validate: return a list of problems; an empty list means the data can go on."""

import pandas as pd


def check(df: pd.DataFrame) -> list[str]:
    """Check required columns, duplicates on your key, value ranges and missing values."""
    raise NotImplementedError("write your checks here")
