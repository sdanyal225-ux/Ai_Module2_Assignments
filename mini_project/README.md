# Module 2 mini-project: Data pipeline and insight report

**Teams of 2** · **About 15 hours each** · **Kickoff:** Sunday 4:00 · **Due:** 21 days after the weekend

Choose a public dataset with a real question, build a pipeline that turns raw files into a clean,
validated, model-ready table, explore it, and present what you found. In Module 3 you'll train your
first models on the feature table you build here.

## Example questions

- What drives taxi tips in New York? (NYC TLC trip records)
- Which countries improved air quality fastest, and what else changed there? (Our World in Data)
- What predicts student performance? (UCI Student Performance)
- How do house prices vary with location and size? (a property listings dataset)
- Your own idea, with your instructor's approval before you leave on Sunday.

## Requirements

| Area | Requirement |
| --- | --- |
| Data | At least 2 source files or tables that must be joined; at least 10,000 rows after joining; a licence that allows use |
| Pipeline | `uv run python run_pipeline.py config.json` runs extract → validate → clean → features → save, with logging |
| Validation | A `validate` step that stops the run with clear messages when input is wrong |
| Cleaning | Every decision in `DECISIONS.md`, with counts (like B3) |
| Output | Clean table and feature table saved as Parquet in `output/` |
| Tests | At least 5 pytest tests on cleaning, validation and feature functions; no internet needed |
| EDA | `notebooks/eda.ipynb` reads the pipeline's **output** (not the raw files): 5+ charts, each with a finding sentence |
| Features | Split before fitting anything; no leaky columns; a short note on each feature in `FEATURES.md` |
| Git | At least 15 commits from both members, merged through pull requests with reviews |
| Docs | README: the question, data sources and licences, how to run, key findings |

## Template

This repository gives you a skeleton to fill in:

```
mini_project/
├── README.md                 # replace this text with your own project README
├── PROPOSAL.md               # fill in on Sunday and show your instructor
├── DECISIONS.md              # cleaning decisions with counts
├── FEATURES.md               # one line per feature: what and why
├── config.json               # paths to raw data and output
├── run_pipeline.py           # entry point (given)
├── src/project/
│   ├── extract.py            # read the raw files
│   ├── validate.py           # list problems; stop if any
│   ├── clean.py              # one function per cleaning step
│   ├── features.py           # feature table + preprocessor
│   └── load.py               # save Parquet
├── tests/
│   └── test_smoke.py         # replace with real tests
├── notebooks/eda.ipynb       # create it: reads output/*.parquet
└── data/raw/                 # your raw files (large files: add to .gitignore and document how to download)
```

## Timeline

| When | Milestone |
| --- | --- |
| Sunday, before 5:00 | Team formed, `PROPOSAL.md` approved, repo created, branch protection on |
| Day 10 | Data loaded, validated and cleaned; first EDA charts |
| Day 17 | Pipeline runs end to end; features ready; tests pass |
| Day 21 | Final code + an 8-minute recorded presentation + peer review issue |
| Days 15-21 | 10-minute online viva per team |

## Rubric (100 points)

| Criterion | Points | Full marks | Low marks |
| --- | --- | --- | --- |
| Pipeline works | 20 | One command runs it from a fresh clone; validation stops bad input with clear messages | Only runs from a notebook, or only on the authors' machine |
| Cleaning and honesty | 15 | Every decision logged with counts; no leakage; split before fitting | Silent drops; leaky features |
| EDA and findings | 20 | 5+ honest charts, each with a finding that has a number and a comparison | Charts without labels; descriptions instead of findings |
| Code quality and tests | 15 | Small tested functions; ruff clean; 5+ meaningful tests | Long notebook cells copied into .py files; no tests |
| Git and collaboration | 10 | Both members commit; PRs with reviews | One big commit |
| Presentation and viva | 20 | Both explain and change their own code confidently | Can't explain the submitted code |

The presentation and viva are graded per person.
