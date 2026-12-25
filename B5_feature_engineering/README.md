# Assignment B5: Feature engineering for house prices

**Covers:** Sunday 11:00, feature engineering · **Due:** 14 days after the weekend · **Work:** individual

`data/houses.csv` has 1,500 synthetic property listings from five cities: area, bedrooms,
bathrooms, age, distance to the centre, furnishing, parking, listing date, and the price in PKR.
In Module 3 you'll train models on it. Your job now: an honest, model-ready feature table.

## Part A (autograded, 70 points): `features.py`

| Function | What it practises |
| --- | --- |
| `find_leaky_columns` | spotting a column computed from the answer |
| `drop_unusable`, `add_features` | removing ids and leaks; five new features, including a date feature |
| `log_target`, `split` | transforming a skewed target; splitting a regression problem |
| `build_preprocessor`, `prepare` | ColumnTransformer, fitting on training data only |
| `compare_with_baseline` (stretch) | measuring whether features help, in rupees |

```bash
uv sync
uv run pytest -v
```

## Part B (graded by hand, 20 points): `FEATURES.md`

Answer in a short paragraph each:

1. Which column leaks, and how did you decide? What would happen to a model's test error if you kept it?
2. Why predict `log(price)` instead of `price`? Use the histogram of `price_pkr` to argue.
3. Pick your two favourite engineered features and say why a model might find each useful.
4. (If you did the stretch) How much better than the baseline is the linear model, in rupees and in %?

## Commits (10 points)

At least 6 commits.
