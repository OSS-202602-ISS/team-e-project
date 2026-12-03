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
| 2 | Empty input file | `python -m src.main --input data/empty.csv` | Clear message, no crash | Failed with `pandas.errors.EmptyDataError: No columns to parse from file`. | No |
| 3 | Missing input file | `python -m src.main --input data/nope.csv` | Clear message naming the file | Failed with `FileNotFoundError` for `data/nope.csv`. | No |
| 4 | Threshold keeps nothing | Set `min_score: 999` in `config.yaml`; run `python -m src.main` | Empty table, count 0, no crash | Displayed an empty table; 0 records kept; average 0.0; highest n/a. | Yes |
| 5 | Excel output | `python -m src.main --excel output/results.xlsx` | Excel file is saved | Successfully saved `output/results.xlsx` with 3 records. | Yes |
| 6 | Overdue assignments | `python -m src.main --input data/assignments.csv` | Select overdue assignments | Read 5 records and displayed 3: Chapter 10 Report (13 days), Report (11 days), Lab (3 days). | Yes |

## Automated tests

Command: `python -m pytest`

Result: **3 passed in 0.02s**

## Known limitations

- Empty CSV files cause `pandas.errors.EmptyDataError`.
- Missing input files cause `FileNotFoundError`.
