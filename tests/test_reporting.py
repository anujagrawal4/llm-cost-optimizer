"""Automated tests for CSV reporting and CLI integration."""

import csv
from io import StringIO

import pytest

from llm_cost_optimizer.cli import main
from llm_cost_optimizer.reporting import flatten_report, to_csv

DATE = ["--date", "2027-01-01"]
USAGE = ["--input", "2000", "--output", "500"]
REQUESTS = ["--requests", "100000"]
GPT = ["--model", "gpt-5.4-mini"]
GEMINI = ["--model", "gemini-3.8-flash"]


def test_flat_report() -> None:
    data: dict[str, object] = {"model": "example", "cost": "1.25"}
    assert flatten_report(data) == [data]


def test_nested_report() -> None:
    data: dict[str, object] = {
        "currency": "USD",
        "rankings": [
            {"model": "a", "cost": "1"},
            {"model": "b", "cost": "2"},
        ],
    }
    rows = flatten_report(data)
    assert len(rows) == 2
    assert rows[0]["currency"] == "USD"
    assert rows[1]["model"] == "b"


def test_empty_rankings() -> None:
    assert to_csv({"rankings": []}) == ""


def test_csv_headers() -> None:
    result = to_csv({"model": "example", "cost": "1.25"})
    assert result.splitlines()[0] == "model,cost"


def test_csv_values() -> None:
    result = to_csv({"model": "example", "cost": "1.25"})
    assert result.splitlines()[1] == "example,1.25"


def test_csv_escaping() -> None:
    result = to_csv({"model": "Example, Inc.", "cost": "1.25"})
    rows = list(csv.DictReader(StringIO(result)))
    assert rows[0]["model"] == "Example, Inc."


def test_csv_decimal_precision() -> None:
    result = to_csv({"cost": "0.000000125"})
    assert "0.000000125" in result


def test_models_csv(capsys: pytest.CaptureFixture[str]) -> None:
    main(["models", *DATE, "--csv"])
    rows = list(csv.DictReader(StringIO(capsys.readouterr().out)))
    assert len(rows) == 3
    assert rows[0]["currency"] == "USD"


def test_estimate_csv(capsys: pytest.CaptureFixture[str]) -> None:
    main(["estimate", *GPT, *USAGE, *REQUESTS, *DATE, "--csv"])
    rows = list(csv.DictReader(StringIO(capsys.readouterr().out)))
    assert len(rows) == 1
    assert rows[0]["total_cost"] == "375.00"


def test_compare_csv(capsys: pytest.CaptureFixture[str]) -> None:
    main(["compare", *USAGE, *REQUESTS, *DATE, "--csv"])
    rows = list(csv.DictReader(StringIO(capsys.readouterr().out)))
    assert len(rows) == 3
    assert rows[0]["rank"] == "1"
    assert rows[0]["model"] == "gpt-5.4-mini"


def test_optimize_csv(capsys: pytest.CaptureFixture[str]) -> None:
    main(["optimize", *GEMINI, *USAGE, *REQUESTS, *DATE, "--csv"])
    rows = list(csv.DictReader(StringIO(capsys.readouterr().out)))
    assert rows[0]["savings"] == "300.00"
    assert rows[0]["savings_percent"] == "44.44"


def test_csv_json_mutually_exclusive() -> None:
    with pytest.raises(SystemExit) as error:
        main(["models", "--csv", "--json"])
    assert error.value.code == 2


def test_csv_preserves_metadata() -> None:
    data: dict[str, object] = {
        "pricing_date": "2027-01-01",
        "currency": "USD",
        "rankings": [{"model": "example"}],
    }
    rows = flatten_report(data)
    assert rows[0]["pricing_date"] == "2027-01-01"
    assert rows[0]["currency"] == "USD"


def test_csv_boolean_output() -> None:
    result = to_csv({"should_switch": True})
    assert "True" in result
