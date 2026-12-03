"""Automated tests for the processing functions."""

from src.process import filter_records, format_label, summarize

SAMPLE = [
    {"name": "disk", "score": 92},
    {"name": "memory", "score": 41},
    {"name": "network", "score": 78},
]


def test_format_label():
    """Check display label formatting."""
    assert format_label("  disk usage ") == "Disk Usage"


def test_filter_records_keeps_only_high_scores():
    """Keep the records whose score is >= min_score."""
    kept = filter_records(SAMPLE, 70)
    assert [record["name"] for record in kept] == ["disk", "network"]
    assert len(SAMPLE) == 3, "filter_records must not modify the original list"


def test_summarize_describes_the_records():
    """Count, highest and average of the records you kept."""
    summary = summarize(SAMPLE)
    assert summary["count"] == 3
    assert summary["highest"]["name"] == "disk"
    assert summary["average"] == 70.3
    assert summarize([]) == {"count": 0, "highest": None, "average": 0.0}


def test_missing_input_reports_filename(tmp_path, capsys):
    from src.main import main

    missing = tmp_path / "missing.csv"
    assert main(["--input", str(missing)]) == 1
    assert f"Error: input CSV not found: {missing}" in capsys.readouterr().err


def test_empty_input_reports_filename(tmp_path, capsys):
    from src.main import main

    empty = tmp_path / "empty.csv"
    empty.write_text("", encoding="utf-8")
    assert main(["--input", str(empty)]) == 1
    assert f"Error: input CSV is empty or has no columns: {empty}" in capsys.readouterr().err
