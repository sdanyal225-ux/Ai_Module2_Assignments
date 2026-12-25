"""Assignment B5: feature engineering for house prices (data/houses.csv, synthetic listings).

Goal: prepare features to predict `price_pkr` for a new listing, without leakage.

    uv run pytest -v
"""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

TARGET = "price_pkr"  # keep
SEED = 42  # keep


def find_leaky_columns(df: pd.DataFrame) -> list[str]:
    """Return the names of columns that could not be known before the price is set, because they are
    computed from it. In this dataset that is exactly one column: return it in a list.

    (Look at the columns and think. The test checks your answer, and DECISIONS in README asks why.)
    """
    return ["price_per_sqft"] if "price_per_sqft" in df.columns else []


def drop_unusable(df: pd.DataFrame) -> pd.DataFrame:
    """A copy without the leaky column(s) and without listing_id."""
    return df.drop(columns=[*find_leaky_columns(df), "listing_id"], errors="ignore").copy()


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """A COPY with these changes:

    total_rooms       bedrooms + bathrooms
    area_per_bedroom  area_sqft / bedrooms, rounded to 1
    listed_month      month number (1-12) from listed_date; then DROP listed_date
    is_new            "Yes" if age_years < 5, "No" if 5 or more, "Unknown" if age_years is missing
    distance_band     distance_to_center_km cut into "near" (< 5), "mid" (5 to < 15), "far" (>= 15),
                      as text. Hint: pd.cut(..., bins=[0, 5, 15, np.inf], right=False)
    """
    out = df.copy()
    out["total_rooms"] = out["bedrooms"] + out["bathrooms"]
    out["area_per_bedroom"] = (out["area_sqft"] / out["bedrooms"]).round(1)
    out["listed_month"] = pd.to_datetime(out["listed_date"]).dt.month
    out = out.drop(columns=["listed_date"])
    out["is_new"] = np.select(
        [out["age_years"].isna(), out["age_years"] < 5],
        ["Unknown", "Yes"],
        default="No",
    )
    out["distance_band"] = pd.cut(
        out["distance_to_center_km"],
        bins=[0, 5, 15, np.inf],
        labels=["near", "mid", "far"],
        right=False,
    )
    return out


def log_target(y: pd.Series) -> pd.Series:
    """np.log1p(y). Prices are skewed (a few very expensive houses); the log makes them more even."""
    return np.log1p(y)


def split(df: pd.DataFrame):
    """X_train, X_test, y_train, y_test with test_size=0.2 and random_state=SEED.
    X = everything except TARGET; y = log_target(TARGET). (No stratify: the target is a number.)"""
    X = df.drop(columns=[TARGET])
    y = log_target(df[TARGET])
    return train_test_split(X, y, test_size=0.2, random_state=SEED)


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """A ColumnTransformer for X's columns: numeric -> median imputer + StandardScaler ("num");
    everything else -> most-frequent imputer + OneHotEncoder(handle_unknown="ignore",
    sparse_output=False) ("cat"). Find the column types from X itself."""
    numeric_columns = X.select_dtypes(include=np.number).columns.tolist()
    categorical_columns = X.select_dtypes(exclude=np.number).columns.tolist()

    numeric_pipeline = Pipeline(
        [
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        [
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )
    return ColumnTransformer(
        [
            ("num", numeric_pipeline, numeric_columns),
            ("cat", categorical_pipeline, categorical_columns),
        ]
    )


def prepare(df: pd.DataFrame):
    """drop_unusable -> add_features -> split -> build_preprocessor(X_train) -> fit on train only.

    Return (train_array, test_array, y_train, y_test, fitted_preprocessor)."""
    data = add_features(drop_unusable(df))
    X_train, X_test, y_train, y_test = split(data)
    preprocessor = build_preprocessor(X_train)
    train_array = preprocessor.fit_transform(X_train)
    test_array = preprocessor.transform(X_test)
    return train_array, test_array, y_train, y_test, preprocessor


def compare_with_baseline(train_arr, test_arr, y_train, y_test) -> dict:
    """STRETCH: mean absolute error in RUPEES (not log), rounded to the nearest 1,000, for:

    "baseline": predict the training mean of the log price for every house
    "linear":   sklearn LinearRegression fitted on the training arrays
    Convert predictions and y_test back with np.expm1 before measuring the error.
    """
    baseline_log_predictions = np.full(len(y_test), y_train.mean())
    model = LinearRegression()
    model.fit(train_arr, y_train)
    linear_log_predictions = model.predict(test_arr)

    y_true = np.expm1(y_test)
    baseline_mae = mean_absolute_error(y_true, np.expm1(baseline_log_predictions))
    linear_mae = mean_absolute_error(y_true, np.expm1(linear_log_predictions))
    return {
        "baseline": int(np.rint(baseline_mae / 1000) * 1000),
        "linear": int(np.rint(linear_mae / 1000) * 1000),
    }
