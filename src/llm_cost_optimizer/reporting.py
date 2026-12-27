"""Structured CSV reporting for LLM cost analysis."""

import csv
from io import StringIO


def flatten_report(data: dict[str, object]) -> list[dict[str, object]]:
    """Convert structured report data into flat tabular rows."""
    metadata = {key: value for key, value in data.items() if not isinstance(value, list)}

    for value in data.values():
        if isinstance(value, list):
            return [{**metadata, **item} for item in value]

    return [metadata]


def to_csv(data: dict[str, object]) -> str:
    """Serialize a report into CSV with a header row."""
    rows = flatten_report(data)

    if not rows:
        return ""

    output = StringIO(newline="")

    writer = csv.DictWriter(
        output,
        fieldnames=list(rows[0]),
        lineterminator="\n",
    )

    writer.writeheader()
    writer.writerows(rows)

    return output.getvalue()
