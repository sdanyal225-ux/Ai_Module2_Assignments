# Assignment B4: EDA report on air quality

**Covers:** Saturday 3:45 and Sunday 9:15, EDA · **Due:** 14 days after the weekend · **Work:** individual

`data/air_quality.csv` holds daily PM2.5 (fine particles, µg/m³) and temperature for Lahore,
Karachi, Islamabad and Peshawar in 2024-2025 (synthetic data). Your job: a short, honest report
that a city official could read in five minutes.

## Part A (autograded, 40 points): `answers.py`

Five functions that compute the numbers behind the report. `uv run pytest -v` checks them, and
also checks that your notebook has a **Finding:** line for every question and no TODOs left.

## Part B (graded by hand, 50 points): `eda_report.ipynb`

For each of the 5 questions in the notebook:

1. run the number cell (it calls your `answers.py`),
2. draw **one** clear chart that answers the question,
3. write **one finding** sentence: a number, a comparison, plain words.

Finish with three limitations. Before you submit: **Restart and Run All**.

| Criterion | Points |
| --- | --- |
| Each chart answers its question, with title, labels with units, and an honest axis | 20 |
| Each finding has a number and a comparison, and claims no more than the data shows | 20 |
| Limitations are specific (not "more data would be good") | 5 |
| The notebook runs top to bottom after Restart and Run All | 5 |

## Commits (10 points)

At least 6 commits.

```bash
uv sync
uv run pytest -v
uv run jupyter notebook eda_report.ipynb     # or open it in VS Code
```
