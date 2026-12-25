"""Assignment B3: clean a messy student survey (data/survey_dirty.csv).

Write each function, then `clean_survey` that chains them, and `validate_survey` that checks the
result. Record every decision in DECISIONS.md (graded by hand).

    uv run pytest -v
"""

import pandas as pd

CITY_ALIASES = {  # keep
    "lhr": "Lahore", "lahore": "Lahore", "khi": "Karachi", "karachi": "Karachi",
    "isb": "Islamabad", "islamabad": "Islamabad", "pindi": "Rawalpindi", "rawalpindi": "Rawalpindi",
    "faisalabad": "Faisalabad", "multan": "Multan", "peshawar": "Peshawar", "quetta": "Quetta",
}
TIMESTAMP_FORMATS = ["%Y-%m-%d %H:%M", "%d/%m/%Y %I:%M %p"]  # keep
MIN_AGE, MAX_AGE = 16, 60  # keep
COLUMNS = ["respondent_id", "timestamp", "email", "age", "city", "monthly_spend", "satisfaction",
           "would_recommend"]  # keep


def parse_timestamp(raw: pd.Series) -> pd.Series:
    """Parse both TIMESTAMP_FORMATS (the second is day-first with AM/PM). Anything else -> NaT."""
    parsed = pd.to_datetime(raw, format=TIMESTAMP_FORMATS[0], errors="coerce")
    fallback = pd.to_datetime(raw, format=TIMESTAMP_FORMATS[1], errors="coerce")
    return parsed.fillna(fallback)


def clean_email(raw: pd.Series) -> pd.Series:
    """Strip spaces and lower-case."""
    return raw.astype("string").str.strip().str.lower()


def clean_age(raw: pd.Series) -> pd.Series:
    """Take the number at the START of the text ("19 years" -> 19, "21.0" -> 21; "twenty" -> missing),
    then set ages outside MIN_AGE..MAX_AGE to missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*(\\d+(?:\\.\\d+)?)")[0], then pd.to_numeric.
    """
    age = pd.to_numeric(
        raw.astype("string").str.extract(r"^\s*(\d+(?:\.\d+)?)")[0],
        errors="coerce",
    )
    age = age.where(age.between(MIN_AGE, MAX_AGE))
    return age.astype("Int64")


def clean_city(raw: pd.Series) -> pd.Series:
    """Strip, lower-case and map through CITY_ALIASES; unknown -> missing."""
    city = raw.astype("string").str.strip().str.lower()
    return city.map(CITY_ALIASES)


def parse_spend(raw: pd.Series) -> pd.Series:
    """Monthly spend in rupees as a float: "Rs 5,000" -> 5000, "28750" -> 28750, "3.5k" -> 3500.

    Remove "Rs", spaces and commas; a trailing "k" means thousands. Anything else -> missing.
    """
    spend = (
        raw.astype("string")
        .str.strip()
        .str.replace("Rs", "", case=False, regex=False)
        .str.replace(r"[\s,]", "", regex=True)
    )
    thousands = spend.str.lower().str.endswith("k", na=False)
    amount = spend.where(~thousands, spend.str[:-1])
    valid = amount.str.fullmatch(r"(?:\d+(?:\.\d*)?|\.\d+)", na=False)
    parsed = pd.to_numeric(amount.where(valid), errors="coerce")
    multiplier = thousands.where(valid, False).map({True: 1000.0, False: 1.0})
    return parsed.mul(multiplier)


def clean_satisfaction(raw: pd.Series) -> pd.Series:
    """A whole number from 1 to 5: accept "4", "4 stars", "1 star". Anything else ("3.5", "7", "good",
    "") -> missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*([1-5])(?:\\s*stars?)?\\s*$")[0]
    """
    satisfaction = raw.astype("string").str.extract(
        r"^\s*([1-5])(?:\s*stars?)?\s*$",
        flags=0,
    )[0]
    return pd.to_numeric(satisfaction, errors="coerce").astype("Int64")


def clean_recommend(raw: pd.Series) -> pd.Series:
    """"Yes"/"yes"/"Y" -> "Yes", "No"/"no"/"N" -> "No", anything else -> missing."""
    recommend = raw.astype("string").str.strip().str.lower()
    return recommend.map({"yes": "Yes", "y": "Yes", "no": "No", "n": "No"})


def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    """Drop exact duplicate rows, then keep only the LATEST response (by timestamp) for each email.

    Run this on data whose timestamp and email columns are already cleaned.
    """
    unique = df.drop_duplicates()
    ordered = unique.sort_values("timestamp", kind="stable", na_position="first")
    return ordered.drop_duplicates(subset="email", keep="last")


def clean_survey(raw: pd.DataFrame) -> pd.DataFrame:
    """Apply every cleaner to its column, then deduplicate. Return the COLUMNS in order, sorted by
    respondent_id, with a fresh 0..n-1 index."""
    cleaned = raw.copy()
    cleaners = {
        "timestamp": parse_timestamp,
        "email": clean_email,
        "age": clean_age,
        "city": clean_city,
        "monthly_spend": parse_spend,
        "satisfaction": clean_satisfaction,
        "would_recommend": clean_recommend,
    }
    for column, cleaner in cleaners.items():
        cleaned[column] = cleaner(cleaned[column])
    cleaned = deduplicate(cleaned)
    return (
        cleaned.loc[:, COLUMNS]
        .sort_values("respondent_id")
        .reset_index(drop=True)
    )


def validate_survey(df: pd.DataFrame) -> list[str]:
    """Return a list of problems ([] if clean). Check, in this order:

    - "missing columns" if any of COLUMNS is absent (and return straight away)
    - "duplicate emails" if any email appears more than once
    - "bad timestamps" if any timestamp is missing
    - "age out of range" if any non-missing age is outside MIN_AGE..MAX_AGE
    - "bad satisfaction" if any non-missing satisfaction is outside 1..5
    - "unknown city" if any non-missing city is not one of CITY_ALIASES' values
    """
    if any(column not in df.columns for column in COLUMNS):
        return ["missing columns"]

    problems = []
    if df["email"].dropna().duplicated().any():
        problems.append("duplicate emails")
    if df["timestamp"].isna().any():
        problems.append("bad timestamps")

    age = pd.to_numeric(df["age"], errors="coerce")
    if (age.notna() & ~age.between(MIN_AGE, MAX_AGE)).any():
        problems.append("age out of range")

    satisfaction = pd.to_numeric(df["satisfaction"], errors="coerce")
    if (satisfaction.notna() & ~satisfaction.between(1, 5)).any():
        problems.append("bad satisfaction")

    valid_cities = set(CITY_ALIASES.values())
    city = df["city"]
    if (city.notna() & ~city.isin(valid_cities)).any():
        problems.append("unknown city")
    return problems
