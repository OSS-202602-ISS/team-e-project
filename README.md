# Student Assignment Deadline Tracker

A Python-based command-line tool that helps students organize assignments, identify overdue tasks, and review assignment statistics.

**Team E | Open Source Software | Fall 2026**

**Track: A + B (optional input-error handling and regression tests)**

## 1. Project Overview

The Student Assignment Deadline Tracker reads assignment records from a CSV file, filters overdue assignments using a configurable threshold, and displays the results in a formatted terminal table.

The tool also provides summary statistics and supports Excel export.

## 2. Team Members

| GitHub Username | Responsibility |
|---|---|
| torjoymorshad | Project Manager, Input and Integration |
| Islam-sajjadul | Processing and Testing |
| hasan6319 | Output and Peer Review |
| AminAl69 | Documentation |

## 3. Features

- Read assignment records from a CSV file.
- Filter assignments using a configurable overdue score.
- Display overdue assignments in a formatted terminal table.
- Calculate the total, average and highest overdue score.
- Export filtered results to an Excel file.
- Support automated testing with pytest.

## 4. Input, Process and Output

| Stage | Description |
|---|---|
| Input | Reads data/assignments.csv and config.yaml |
| Process | Filters records with scores greater than or equal to min_score and calculates summary statistics |
| Output | Displays a terminal table and optionally exports results to Excel |

## 5. Installation

### Windows (Command Prompt)

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 6. How to Run

Run the program using the default assignment data:

```bash
python -m src.main
```

Run with a specified input and configuration file:

```bash
python -m src.main --input data/assignments.csv --config config.yaml
```

Export the results to Excel:

```bash
python -m src.main --excel output/results.xlsx
```

## 7. Configuration

The config.yaml file controls the table title and minimum overdue score.

```yaml
title: "Overdue Assignments"
min_score: 1
```

Assignments with a score of at least 1 are included in the output.

## 8. Sample Input

The assignment CSV contains the following columns:

| Column | Description |
|---|---|
| name | Assignment name |
| score | Manually calculated overdue days |
| course_name | Course name |
| deadline | Assignment deadline |
| status | Completion status |

## 9. Example Output

The following output was verified by running the program on the main branch:

```text
        Overdue Assignments
┏━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃ Assignment        ┃ Days overdue ┃
┡━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│ Chapter 10 Report │           13 │
│ Report            │           11 │
│ Lab               │            3 │
└───────────────────┴──────────────┘
3 record(s) kept - average 9.0, highest Chapter 10 Report
```

## 10. Processing Functions

The processing module is implemented in src/process.py.

- filter_records(): Selects records that meet the minimum score.
- summarize(): Calculates the record count, highest record and average score.
- format_label(): Formats record names for display.

## 11. Testing

Run the automated tests:

```bash
python -m pytest -v
```

Verified results:

```text
test_format_label PASSED
test_filter_records_keeps_only_high_scores PASSED
test_summarize_describes_the_records PASSED

3 passed
```

Excel export was also verified using openpyxl. The exported workbook contained all three expected overdue assignments.

The optional input-error handling extension adds two regression tests. The three original tests and both new tests passed in an isolated review environment (5 passed). See the test report for environment details and retest instructions.

Additional manual test results are recorded in [docs/manual-test-table.md](docs/manual-test-table.md).

## 12. Known Limitations

- Overdue scores are manually calculated and stored in the CSV file.
- The program does not automatically calculate overdue days from the current date.
- Completion status must be reflected correctly in the assigned score.
- Empty or missing input CSV files produce a clear error message with the filename and exit with status 1.
- Input CSV files must contain valid name and numeric score columns.
- The tool uses a command-line interface rather than a graphical interface.

## 13. Repository Structure

```text
data/
    assignments.csv
src/
    main.py
    io_utils.py
    process.py
tests/
    test_process.py
docs/
    project-plan.md
    manual-test-table.md
config.yaml
requirements.txt
README.md
LICENSE
THIRD_PARTY.md
AI_USAGE.md
CONTRIBUTING.md
.gitignore
```

## 14. Open Source Libraries

The project uses open-source Python libraries. Dependency versions are recorded in requirements.txt, and license information is available in [THIRD_PARTY.md](THIRD_PARTY.md).

## 15. Contribution Guidelines

All team members work through feature branches and pull requests.

- Do not push directly to main.
- Obtain at least one teammate approval before merging.
- Test changes before submitting a pull request.
- Document AI assistance in AI_USAGE.md.
- Do not commit passwords, API keys or personal information.

See [CONTRIBUTING.md](CONTRIBUTING.md) for additional information.

## 16. License

This project is licensed under the MIT License.

See [LICENSE](LICENSE) for details.

## 17. AI Usage

AI assistance used during development and documentation is recorded in [AI_USAGE.md](AI_USAGE.md).

All team members are responsible for understanding and verifying their contributions.

## 18. Submission Checklist

- [x] Working source code
- [x] README with execution instructions and example output
- [x] LICENSE
- [x] Pinned requirements.txt
- [x] THIRD_PARTY.md
- [x] AI_USAGE.md
- [x] Project plan
- [x] Completed manual test table
- [x] At least three issues and three pull requests
- [x] Individual feature pull requests
- [x] Peer review
- [x] Automated tests passed

---

Developed by Team E for the Open Source Software course at Tongmyong University, Fall 2026.
