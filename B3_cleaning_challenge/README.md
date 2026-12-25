# Assignment B3: Cleaning challenge

**Covers:** Saturday 2:00, data cleaning · **Due:** 7 days after the weekend · **Work:** individual

The student society ran a survey with a free-text form, and the results in `data/survey_dirty.csv`
are a mess: two timestamp formats, ages like "twenty" and "19 years", city nicknames, spend written
as "Rs 5,000", "28750" or "3.5k", satisfaction like "4 stars" or "good", yes/no in six spellings,
upper-case emails, exact duplicate rows, and people who submitted the form twice.

## Part A (autograded, 70 points): `clean_survey.py`

Write one function per problem, then `clean_survey` to chain them and `validate_survey` to check
the result. The docstrings give the exact rules: for duplicate submissions, keep each email's
**latest** answer.

```bash
uv sync
uv run pytest -v
```

Explore first in a notebook: `raw.head(30)`, `raw.info()`, `raw[col].value_counts()` for each column.

## Part B (graded by hand, 20 points): `DECISIONS.md`

Fill in the template: for each column, what was wrong, what you did, **how many rows were
affected**, and why that choice. Then answer the three questions at the end.

## Commits and code quality (10 points)

At least 6 commits; small functions; no loops over rows; `uv run ruff check .` clean.
