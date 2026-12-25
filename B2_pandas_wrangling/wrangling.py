"""Assignment B2: Pandas wrangling on the Bazaar Online shop data.

Twelve business questions. Each function receives the DataFrames it needs, loaded with
`load_shop` (dates already parsed). Revenue counts DELIVERED orders only; a line's revenue is
quantity * unit_price.

    uv run pytest -v
"""

from pathlib import Path

import pandas as pd


def load_shop(data_dir: Path = Path("data/shop")) -> dict[str, pd.DataFrame]:  # keep
    """Given to you."""
    return {
        "customers": pd.read_csv(data_dir / "customers.csv", parse_dates=["signup_date"]),
        "products": pd.read_csv(data_dir / "products.csv"),
        "orders": pd.read_csv(data_dir / "orders.csv", parse_dates=["order_date"]),
        "order_items": pd.read_csv(data_dir / "order_items.csv"),
    }


def _lines(orders: pd.DataFrame, items: pd.DataFrame) -> pd.DataFrame:  # keep
    """Given to you: every order line joined to its order, with a revenue column (all statuses)."""
    return items.assign(revenue=items["quantity"] * items["unit_price"]).merge(orders, on="order_id")


def payment_method_share(orders: pd.DataFrame) -> pd.Series:
    """% of DELIVERED orders paid with each method, rounded to 1, largest first."""
    delivered = orders.loc[orders["status"].eq("Delivered")]
    return delivered["payment_method"].value_counts(normalize=True).mul(100).round(1).sort_values(
        ascending=False
    )


def average_order_value(orders: pd.DataFrame, items: pd.DataFrame) -> int:
    """Mean total of a delivered order, rounded to the nearest rupee (int)."""
    delivered_lines = _lines(orders, items).loc[lambda lines: lines["status"].eq("Delivered")]
    order_totals = delivered_lines.groupby("order_id")["revenue"].sum()
    return int(order_totals.mean().round())


def aov_by_segment(orders: pd.DataFrame, items: pd.DataFrame, customers: pd.DataFrame) -> pd.Series:
    """Average delivered order value per customer segment, rounded to the nearest rupee, highest first."""
    delivered_lines = _lines(orders, items).loc[lambda lines: lines["status"].eq("Delivered")]
    order_totals = (
        delivered_lines.groupby(["order_id", "customer_id"], as_index=False)["revenue"]
        .sum()
        .merge(customers[["customer_id", "segment"]], on="customer_id")
    )
    return order_totals.groupby("segment")["revenue"].mean().round().sort_values(ascending=False)


def return_rate_by_category(orders: pd.DataFrame, items: pd.DataFrame, products: pd.DataFrame) -> pd.Series:
    """% of order LINES in each category whose order was Returned (out of all lines, any status),
    rounded to 1, highest first."""
    lines = _lines(orders, items).merge(products[["product_id", "category"]], on="product_id")
    return (
        lines.assign(is_returned=lines["status"].eq("Returned"))
        .groupby("category")["is_returned"]
        .mean()
        .mul(100)
        .round(1)
        .sort_values(ascending=False)
    )


def repeat_customer_share(orders: pd.DataFrame) -> float:
    """Among customers with at least one delivered order, the % with two or more, rounded to 1."""
    delivered = orders.loc[orders["status"].eq("Delivered")]
    order_counts = delivered["customer_id"].value_counts()
    return round(order_counts.ge(2).mean() * 100, 1)


def top_city_per_category(orders, items, products, customers) -> pd.DataFrame:
    """For each category, the city with the highest delivered revenue.

    Columns: category, city, revenue. One row per category, sorted by category A-Z, fresh index.
    Hint: groupby both, then sort and drop_duplicates("category"), or idxmax.
    """
    lines = (
        _lines(orders, items)
        .loc[lambda frame: frame["status"].eq("Delivered")]
        .merge(products[["product_id", "category"]], on="product_id")
        .merge(customers[["customer_id", "city"]], on="customer_id")
    )
    category_city_revenue = (
        lines.groupby(["category", "city"], as_index=False)["revenue"]
        .sum()
        .sort_values(["category", "revenue", "city"], ascending=[True, False, True])
        .drop_duplicates("category")
    )
    return category_city_revenue[["category", "city", "revenue"]].reset_index(drop=True)


def first_order_month_counts(orders: pd.DataFrame) -> pd.Series:
    """How many customers placed their FIRST order (any status) in each month ("2025-01"...), in month order."""
    first_order_months = orders.groupby("customer_id")["order_date"].min().dt.to_period("M").astype(str)
    return first_order_months.value_counts(sort=False).sort_index()


def sale_uplift(orders: pd.DataFrame, items: pd.DataFrame) -> float:
    """Average daily delivered revenue during the 11.11 sale (9-13 November 2025, inclusive) divided by
    the average daily delivered revenue in October 2025, rounded to 2."""
    delivered_lines = _lines(orders, items).loc[lambda frame: frame["status"].eq("Delivered")]
    dates = delivered_lines["order_date"]
    sale_revenue = delivered_lines.loc[
        dates.between("2025-11-09", "2025-11-13"), "revenue"
    ].sum()
    october_revenue = delivered_lines.loc[
        dates.ge("2025-10-01") & dates.lt("2025-11-01"), "revenue"
    ].sum()
    return round((sale_revenue / 5) / (october_revenue / 31), 2)


def discounted_line_share(items: pd.DataFrame, products: pd.DataFrame) -> float:
    """% of order lines sold below the product's list price, rounded to 1."""
    lines = items.merge(products[["product_id", "price"]], on="product_id")
    return round(lines["unit_price"].lt(lines["price"]).mean() * 100, 1)


def products_never_sold(items: pd.DataFrame, products: pd.DataFrame) -> list[str]:
    """Names of products that appear in no order line at all, sorted A-Z."""
    never_sold = products.loc[~products["product_id"].isin(items["product_id"]), "name"]
    return never_sold.sort_values().tolist()


def month_over_month_growth(orders: pd.DataFrame, items: pd.DataFrame) -> pd.Series:
    """% change in delivered revenue from each month to the next, rounded to 1, indexed by the later
    month ("2025-02"...). The first month has no previous month, so it is not included."""
    delivered_lines = _lines(orders, items).loc[lambda frame: frame["status"].eq("Delivered")]
    monthly_revenue = (
        delivered_lines.groupby(delivered_lines["order_date"].dt.to_period("M"))["revenue"]
        .sum()
        .sort_index()
    )
    monthly_revenue.index = monthly_revenue.index.astype(str)
    return monthly_revenue.pct_change().mul(100).iloc[1:].round(1)


def top_customers(orders, items, customers, n: int) -> pd.DataFrame:
    """The n customers with the most delivered revenue. Columns: rank (1..n), customer_id, name, city,
    revenue. Ties broken by customer_id. Fresh index."""
    delivered_lines = _lines(orders, items).loc[lambda frame: frame["status"].eq("Delivered")]
    customer_revenue = (
        delivered_lines.groupby("customer_id", as_index=False)["revenue"]
        .sum()
        .merge(customers[["customer_id", "name", "city"]], on="customer_id")
        .sort_values(["revenue", "customer_id"], ascending=[False, True])
        .head(n)
        .reset_index(drop=True)
    )
    customer_revenue.insert(0, "rank", range(1, len(customer_revenue) + 1))
    return customer_revenue[["rank", "customer_id", "name", "city", "revenue"]]
