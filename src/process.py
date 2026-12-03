
"""The one file your team is expected to change first.

This module holds the processing step of the tool:

    input  ->  [ process.py ]  ->  output

Everything around it (reading the input, printing the table, saving the Excel
file) is already written for you in `io_utils.py`. Your job is the two
functions marked TODO below.

Rules of the course template:
  * Fill in the TODO functions. Do not delete the docstrings.
  * You must be able to explain every line you write - including any line an AI
    suggested to you. Record AI use in AI_USAGE.md.
"""

from __future__ import annotations


def format_label(name: str) -> str:
    """Return a display label for a record name."""
    return " ".join(word.capitalize() for word in name.strip().split())


def filter_records(records: list[dict], min_score: int) -> list[dict]:
    """Keep only records whose score is greater than or equal to min_score."""
    return [r for r in records if r["score"] >= min_score]


def summarize(records: list[dict]) -> dict:
    """Describe the filtered records with count, highest, and average."""
    if not records:
        return {"count": 0, "highest": None, "average": 0.0}

    return {
        "count": len(records),
        "highest": max(records, key=lambda r: r["score"]),
        "average": round(sum(r["score"] for r in records) / len(records), 1),
    }
