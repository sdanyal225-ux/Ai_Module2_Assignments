# Cleaning decisions

Fill in every row. "Rows affected" must be a number you computed, not a guess.

| Column | What was wrong | What I did | Rows affected | Why |
| --- | --- | --- | --- | --- |
| (whole table) | exact duplicate rows | | | |
| email | | | | |
| (whole table) | the same person answered twice | | | |
| timestamp | | | | |
| age | | | | |
| city | | | | |
| monthly_spend | | | | |
| satisfaction | | | | |
| would_recommend | | | | |

## Questions

1. Why did you clean `email` and `timestamp` **before** removing repeat submissions?
2. You set some ages to missing instead of dropping those rows. What would dropping them have cost?
3. One respondent wrote satisfaction "3.5". Is treating it as missing the only reasonable choice?
   Name another option and its downside.
