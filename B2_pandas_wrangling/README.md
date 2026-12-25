# Assignment B2: Pandas wrangling

**Covers:** Saturday 11:00, Pandas · **Due:** 7 days after the weekend · **Work:** individual

Bazaar Online's manager has twelve questions. Answer each one as a function in `wrangling.py`,
using the shop data in `data/shop/` (the same tables as the lab; see the lab's `data/README.md`).

```bash
uv sync
uv run pytest -v
```

| # | Function | Skills |
| --- | --- | --- |
| 1 | `payment_method_share` | filter, value_counts(normalize) |
| 2 | `average_order_value` | merge, groupby, mean |
| 3 | `aov_by_segment` | two merges, group on two keys |
| 4 | `return_rate_by_category` | groupby with a custom calculation |
| 5 | `repeat_customer_share` | nunique, boolean mean |
| 6 | `top_city_per_category` | best row per group |
| 7 | `first_order_month_counts` | first event per customer, dates |
| 8 | `sale_uplift` | date ranges with `.loc` on a date index |
| 9 | `discounted_line_share` | compare columns from two tables |
| 10 | `products_never_sold` | anti-join |
| 11 | `month_over_month_growth` | `pct_change` |
| 12 | `top_customers` | ranking with tie-breaks |

## Part 2 (graded by hand): a one-page memo

In `MEMO.md`, write 5 sentences to the manager: the three most useful things your numbers show,
each with a number and a comparison (see the Topic 5 handout on writing findings), plus one
question you'd investigate next.

## Grading (100 points)

| Part | Points |
| --- | --- |
| Autograder tests | 70 |
| `MEMO.md` findings | 15 |
| Code quality (no loops over rows, clear names, ruff clean) and at least 6 commits | 15 |
