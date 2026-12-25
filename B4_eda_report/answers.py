"""Assignment B4, Part A: the numbers behind your EDA report.

data/air_quality.csv: daily PM2.5 (µg/m³) and temperature (°C) for four cities, 2024-2025.
Some pm25 values are missing (sensor gaps): ignore them, don't count them as zero.

    uv run pytest -v
"""

import pandas as pd


def load_air(path: str = "data/air_quality.csv") -> pd.DataFrame:  # keep
    """Given to you: the data with a real datetime `date` column."""
    return pd.read_csv(path, parse_dates=["date"])


def city_averages(air: pd.DataFrame, year: int) -> pd.Series:
    """Average PM2.5 per city in the given year, rounded to 1, highest first."""
    year_air = air.loc[air["date"].dt.year == year]
    averages = year_air.groupby("city")["pm25"].mean().round(1)
    return averages.sort_values(ascending=False)


def worst_calendar_month(air: pd.DataFrame) -> str:
    """The calendar month name ("January"...) with the highest average PM2.5 across all cities and
    both years. Hint: group by air["date"].dt.month_name()."""
    monthly = air.groupby(air["date"].dt.month_name())["pm25"].mean()
    return monthly.idxmax()


def days_above(air: pd.DataFrame, threshold: float = 100.0) -> pd.Series:
    """For each city, the % of days WITH a reading whose PM2.5 is above threshold, rounded to 1,
    highest first."""
    with_readings = air.dropna(subset=["pm25"])
    percentages = (
        with_readings.groupby("city")["pm25"]
        .agg(lambda readings: (readings > threshold).mean() * 100)
        .round(1)
    )
    return percentages.sort_values(ascending=False)


def temperature_correlation(air: pd.DataFrame) -> pd.Series:
    """For each city, the Pearson correlation between temperature_c and pm25, rounded to 2,
    in city name order."""
    correlations = (
        air.groupby("city")
        .apply(
            lambda city_air: city_air["temperature_c"].corr(city_air["pm25"]),
            include_groups=False,
        )
        .round(2)
        .sort_index()
    )
    return correlations


def year_over_year_change(air: pd.DataFrame, city: str, month: int) -> float:
    """% change in a city's average PM2.5 for one calendar month, from 2024 to 2025, rounded to 1.

    (avg_2025 - avg_2024) / avg_2024 * 100
    """
    city_month = air.loc[
        (air["city"] == city) & (air["date"].dt.month == month)
    ]
    averages = city_month.groupby(city_month["date"].dt.year)["pm25"].mean()
    return round((averages.loc[2025] - averages.loc[2024]) / averages.loc[2024] * 100, 1)
