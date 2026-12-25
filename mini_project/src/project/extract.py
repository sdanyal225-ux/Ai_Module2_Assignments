"""Extract: read the raw files listed in the config."""

import pandas as pd


def read_all(config: dict) -> pd.DataFrame:
    """Read your raw files from config["raw_dir"], join them, and return one DataFrame."""
    raise NotImplementedError("read and join your raw files here")
