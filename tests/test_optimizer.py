"""Automated tests for cost comparison and optimization."""

from datetime import date
from decimal import Decimal

import pytest

from llm_cost_optimizer import compare_models, optimize_cost

JAN = date(2027, 1, 1)
DEC = date(2026, 12, 27)

GPT = "gpt-5.4-mini"
CLAUDE = "claude-haiku-4-5"
GEMINI = "gemini-3.8-flash"


def test_compare_all_models() -> None:
    results = compare_models(2000, 500, as_of=JAN)
    assert len(results) == 3


def test_cheapest_model_january() -> None:
    results = compare_models(2000, 500, as_of=JAN)
    assert results[0].pricing.model == GPT


def test_cheapest_model_december() -> None:
    results = compare_models(2000, 500, as_of=DEC)
    assert results[0].pricing.model == GEMINI


def test_sorted_costs() -> None:
    results = compare_models(2000, 500, as_of=JAN)
    costs = [result.total_cost for result in results]
    assert costs == sorted(costs)


def test_model_filtering() -> None:
    results = compare_models(2000, 500, models=[CLAUDE, GEMINI], as_of=JAN)
    assert len(results) == 2
    assert results[0].pricing.model == CLAUDE


def test_duplicate_models() -> None:
    results = compare_models(2000, 500, models=[GPT, GPT.upper(), GPT], as_of=JAN)
    assert len(results) == 1


def test_empty_model_list() -> None:
    with pytest.raises(ValueError, match="At least one"):
        compare_models(2000, 500, models=[], as_of=JAN)


def test_invalid_model() -> None:
    with pytest.raises(ValueError, match="Unsupported model"):
        compare_models(2000, 500, models=["invalid"], as_of=JAN)


def test_optimization_recommendation() -> None:
    result = optimize_cost(GEMINI, 2000, 500, as_of=JAN)
    assert result.recommended.pricing.model == GPT
    assert result.should_switch is True


def test_absolute_savings() -> None:
    result = optimize_cost(GEMINI, 2000, 500, requests=100000, as_of=JAN)
    assert result.savings == Decimal("300")


def test_percentage_savings() -> None:
    result = optimize_cost(GEMINI, 2000, 500, requests=100000, as_of=JAN)
    assert round(result.savings_percent, 2) == Decimal("44.44")


def test_already_optimal() -> None:
    result = optimize_cost(GPT, 2000, 500, as_of=JAN)
    assert result.should_switch is False
    assert result.savings == Decimal("0")
    assert result.recommended.pricing.model == GPT


def test_zero_baseline() -> None:
    result = optimize_cost(GEMINI, 0, 0, as_of=JAN)
    assert result.savings_percent == Decimal("0")
    assert result.should_switch is False


def test_tie_retains_baseline() -> None:
    result = optimize_cost(GEMINI, 0, 0, as_of=JAN)
    assert result.recommended.pricing.model == GEMINI


def test_filtered_optimization() -> None:
    result = optimize_cost(GEMINI, 2000, 500, models=[CLAUDE], as_of=JAN)
    assert result.recommended.pricing.model == CLAUDE


def test_expensive_alternative_retains_baseline() -> None:
    result = optimize_cost(GPT, 2000, 500, models=[GEMINI], as_of=JAN)
    assert result.recommended.pricing.model == GPT
    assert result.savings == Decimal("0")


def test_empty_optimization_candidates() -> None:
    with pytest.raises(ValueError, match="At least one"):
        optimize_cost(GPT, 100, 50, models=[], as_of=JAN)


def test_invalid_baseline() -> None:
    with pytest.raises(ValueError, match="Unsupported model"):
        optimize_cost("invalid", 100, 50, as_of=JAN)


def test_annual_savings() -> None:
    result = optimize_cost(GEMINI, 2000, 500, requests=36500000, as_of=JAN)
    assert result.savings == Decimal("109500")


def test_default_comparison_date() -> None:
    assert compare_models(100, 50) == compare_models(100, 50, as_of=date.today())


def test_default_optimization_date() -> None:
    assert optimize_cost(GPT, 100, 50) == optimize_cost(GPT, 100, 50, as_of=date.today())
