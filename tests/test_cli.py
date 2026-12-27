"""Tests for the command-line interface."""

import json
from decimal import Decimal

import pytest

from llm_cost_optimizer.cli import main

DATE = ["--date", "2027-01-01"]
USAGE = ["--input", "2000", "--output", "500"]
GPT = ["--model", "gpt-5.4-mini"]
GEMINI = ["--model", "gemini-3.8-flash"]


def test_models_command(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["models", *DATE]) == 0
    output = capsys.readouterr().out
    assert "gpt-5.4-mini" in output
    assert "gemini-3.8-flash" in output


def test_models_json(capsys: pytest.CaptureFixture[str]) -> None:
    main(["models", *DATE, "--json"])
    data = json.loads(capsys.readouterr().out)
    assert len(data["models"]) == 3


def test_estimate_command(capsys: pytest.CaptureFixture[str]) -> None:
    main(["estimate", *GPT, *USAGE, *DATE])
    output = capsys.readouterr().out
    assert "Total Cost" in output


def test_estimate_json(capsys: pytest.CaptureFixture[str]) -> None:
    main(["estimate", *GPT, *USAGE, *DATE, "--json"])
    data = json.loads(capsys.readouterr().out)
    assert Decimal(data["total_cost"]) == Decimal("0.00375")


def test_compare_command(capsys: pytest.CaptureFixture[str]) -> None:
    main(["compare", *USAGE, *DATE])
    output = capsys.readouterr().out
    assert "gpt-5.4-mini" in output


def test_compare_rankings(capsys: pytest.CaptureFixture[str]) -> None:
    main(["compare", *USAGE, *DATE, "--json"])
    data = json.loads(capsys.readouterr().out)
    assert data["rankings"][0]["model"] == "gpt-5.4-mini"


def test_optimize_command(capsys: pytest.CaptureFixture[str]) -> None:
    main(["optimize", *GEMINI, *USAGE, *DATE])
    output = capsys.readouterr().out
    assert "Savings Percent" in output


def test_optimize_json(capsys: pytest.CaptureFixture[str]) -> None:
    main(["optimize", *GEMINI, *USAGE, *DATE, "--json"])
    data = json.loads(capsys.readouterr().out)
    assert data["savings_percent"] == "44.44"
    assert data["should_switch"] is True


def test_multiple_requests(capsys: pytest.CaptureFixture[str]) -> None:
    main(
        [
            "estimate",
            *GPT,
            *USAGE,
            *DATE,
            "--requests",
            "100000",
            "--json",
        ]
    )
    data = json.loads(capsys.readouterr().out)
    assert Decimal(data["total_cost"]) == Decimal("375")


def test_invalid_model() -> None:
    with pytest.raises(SystemExit) as error:
        main(["estimate", "--model", "invalid", *USAGE, *DATE])
    assert error.value.code == 2


def test_negative_tokens() -> None:
    with pytest.raises(SystemExit) as error:
        main(["compare", "--input", "-1", "--output", "10", *DATE])
    assert error.value.code == 2


def test_missing_arguments() -> None:
    with pytest.raises(SystemExit) as error:
        main(["estimate"])
    assert error.value.code == 2


def test_invalid_date() -> None:
    with pytest.raises(SystemExit) as error:
        main(["models", "--date", "invalid-date"])
    assert error.value.code == 2


def test_help_command() -> None:
    with pytest.raises(SystemExit) as error:
        main(["--help"])
    assert error.value.code == 0


def test_zero_cost(capsys: pytest.CaptureFixture[str]) -> None:
    main(
        [
            "estimate",
            *GPT,
            "--input",
            "0",
            "--output",
            "0",
            *DATE,
            "--json",
        ]
    )
    data = json.loads(capsys.readouterr().out)
    assert Decimal(data["total_cost"]) == Decimal("0")
