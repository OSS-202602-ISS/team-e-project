# Execution Results / Manual Test Table

## How to run

```bash
python -m src.main
python -m pytest
```

## Manual test table

| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main` | Display overdue assignments | Read 5 records; displayed 3 assignments. Average: 9.0 days. Highest: Chapter 10 Report. | Yes |
| 2 | Empty input file | `python -m src.main --input data/empty.csv` | Clear message, no crash | Initially failed with `pandas.errors.EmptyDataError`. After fix: `Error: input CSV is empty or has no columns: data/empty.csv`; exit status 1, no traceback. | Yes (retest) |
| 3 | Missing input file | `python -m src.main --input data/nope.csv` | Clear message naming the file | Initially failed with `FileNotFoundError`. After fix: `Error: input CSV not found: data/nope.csv`; exit status 1, no traceback. | Yes (retest) |
| 4 | Threshold keeps nothing | Set `min_score: 999` in `config.yaml`; run `python -m src.main` | Empty table, count 0, no crash | Displayed an empty table; 0 records kept; average 0.0; highest n/a. | Yes |
| 5 | Excel output | `python -m src.main --excel output/results.xlsx` | Excel file is saved | Successfully saved `output/results.xlsx` with 3 records; workbook opened with openpyxl and contents verified. | Yes |
| 6 | Overdue assignments | `python -m src.main --input data/assignments.csv` | Select overdue assignments | Read 5 records and displayed 3: Chapter 10 Report (13 days), Report (11 days), Lab (3 days). | Yes |

## Automated tests

Command: `python -m pytest`

Original result on main: **3 passed in 0.02s**.

After adding two regression tests: **5 passed in 0.09s** in the isolated review environment.

## Retest notes

All six cases were exercised in an isolated copy using Python 3.13.5, pandas 2.2.3, python-dotenv 1.2.2 and pytest 9.0.2. The threshold case used a separate YAML file with min_score: 999 to preserve the normal configuration. The two original failures were retained above for transparency. The environment differs from the pinned course environment; rerun pytest and the manual cases on the team PC before approving this PR.

## Known limitations

- Missing and empty input CSV files now produce clear errors and exit with status 1.
- Overdue scores are manually calculated rather than derived from the current date.
- Input data must use valid column names and numeric scores.
