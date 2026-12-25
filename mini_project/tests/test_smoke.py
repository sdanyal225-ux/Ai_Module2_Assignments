"""Replace these with real tests of your cleaning, validation and feature functions."""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from project import load  # noqa: E402


def test_save_round_trip(tmp_path):
    path = load.save(pd.DataFrame({"a": [1, 2]}), tmp_path / "x.parquet")
    assert pd.read_parquet(path)["a"].tolist() == [1, 2]
