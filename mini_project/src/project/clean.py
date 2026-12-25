"""Clean: one small function per problem, chained in clean_all. Log each decision in DECISIONS.md."""

import pandas as pd


def clean_all(df: pd.DataFrame) -> pd.DataFrame:
    raise NotImplementedError("chain your cleaning functions here")
