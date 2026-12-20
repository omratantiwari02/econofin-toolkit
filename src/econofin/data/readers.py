"""Small CSV and record helpers using only the Python standard library."""

import csv
from pathlib import Path
from typing import Any

from econofin.core.exceptions import InvalidInputError


def read_csv(path: str | Path, *, encoding: str = "utf-8-sig") -> list[dict[str, str]]:
    """Read a CSV file into a list of dictionaries; values remain strings."""
    file_path = Path(path)
    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {file_path}")
    with file_path.open("r", encoding=encoding, newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise InvalidInputError("CSV file must contain a header row.")
        return [dict(row) for row in reader]


def validate_records(records: list[dict[str, Any]], required_columns: list[str]) -> None:
    """Validate that records contain all required column names."""
    if not isinstance(records, list) or not records:
        raise InvalidInputError("records must be a non-empty list of dictionaries.")
    if not all(isinstance(row, dict) for row in records):
        raise InvalidInputError("Every record must be a dictionary.")
    if not required_columns:
        raise InvalidInputError("required_columns cannot be empty.")
    missing = [column for column in required_columns if any(column not in row for row in records)]
    if missing:
        raise InvalidInputError(f"Required columns are missing: {', '.join(missing)}")


def missing_value_report(records: list[dict[str, Any]]) -> dict[str, int]:
    """Count None or empty-string values by column without modifying the input."""
    if not isinstance(records, list) or not records:
        raise InvalidInputError("records must be a non-empty list of dictionaries.")
    columns = set().union(*(row.keys() for row in records if isinstance(row, dict)))
    if not columns:
        raise InvalidInputError("records must contain dictionaries with column names.")
    return {
        column: sum(row.get(column) is None or row.get(column) == "" for row in records)
        for column in sorted(columns)
    }


def describe_numeric_columns(records: list[dict[str, Any]], columns: list[str]) -> dict[str, dict[str, float | int]]:
    """Return count, mean, min, and max for selected numeric columns."""
    validate_records(records, columns)
    summary: dict[str, dict[str, float | int]] = {}
    for column in columns:
        values = []
        for row in records:
            raw = row[column]
            if raw is None or raw == "":
                continue
            try:
                values.append(float(raw))
            except (TypeError, ValueError) as exc:
                raise InvalidInputError(f"Column {column!r} contains a non-numeric value: {raw!r}") from exc
        if not values:
            summary[column] = {"count": 0, "mean": float("nan"), "min": float("nan"), "max": float("nan")}
        else:
            summary[column] = {
                "count": len(values), "mean": sum(values) / len(values),
                "min": min(values), "max": max(values),
            }
    return summary
