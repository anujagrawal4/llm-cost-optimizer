"""Tests for the LLM cost calculation engine."""

from datetime import date
from decimal import Decimal

import pytest

from llm_cost_optimizer import (
    ModelPricing,
    TokenUsage,
    calculate_cost,
    estimate_cost,
    project_cost,
)

REFERENCE_DATE = date(2026, 12, 27)
MODEL = "gpt-5.4-mini"


def test_single_request() -> None:
    result = estimate_cost(MODEL, 1000, 500, as_of=REFERENCE_DATE)
    assert result.input_cost == Decimal("0.00075")
    assert result.output_cost == Decimal("0.00225")
    assert result.total_cost == Decimal("0.003")


def test_million_tokens() -> None:
    result = estimate_cost(MODEL, 1000000, 1000000, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("5.25")


def test_zero_usage() -> None:
    result = estimate_cost(MODEL, 0, 0, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("0")


def test_input_only() -> None:
    result = estimate_cost(MODEL, 1000000, 0, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("0.75")


def test_output_only() -> None:
    result = estimate_cost(MODEL, 0, 1000000, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("4.50")


def test_multiple_requests() -> None:
    result = estimate_cost(MODEL, 1000, 500, requests=10000, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("30")
    assert result.usage.total_tokens == 15000000


def test_custom_pricing() -> None:
    pricing = ModelPricing("custom", "enterprise-model", Decimal("2"), Decimal("6"))
    result = calculate_cost(pricing, TokenUsage(1000000, 1000000))
    assert result.total_cost == Decimal("8")


def test_free_model() -> None:
    pricing = ModelPricing("custom", "free-model", Decimal("0"), Decimal("0"))
    result = calculate_cost(pricing, TokenUsage(1000, 500))
    assert result.total_cost == Decimal("0")


@pytest.mark.parametrize("requests", [0, -1])
def test_invalid_requests(requests: int) -> None:
    with pytest.raises(ValueError):
        estimate_cost(MODEL, 100, 50, requests=requests)


def test_boolean_requests() -> None:
    with pytest.raises(TypeError):
        estimate_cost(MODEL, 100, 50, requests=True)


def test_negative_tokens() -> None:
    with pytest.raises(ValueError):
        estimate_cost(MODEL, -100, 50, as_of=REFERENCE_DATE)


def test_unknown_model() -> None:
    with pytest.raises(ValueError, match="Unsupported model"):
        estimate_cost("unknown", 100, 50, as_of=REFERENCE_DATE)


def test_cost_projection() -> None:
    result = project_cost(MODEL, 1000, 500, requests_per_day=10000, as_of=REFERENCE_DATE)
    assert result["daily"] == Decimal("30")
    assert result["monthly"] == Decimal("900")
    assert result["annual"] == Decimal("10950")


def test_anthropic_cost() -> None:
    result = estimate_cost("claude-haiku-4-5", 1000000, 1000000, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("6")


def test_google_price_transition() -> None:
    old = estimate_cost("gemini-3.8-flash", 1000000, 1000000, as_of=date(2026, 12, 31))
    new = estimate_cost("gemini-3.8-flash", 1000000, 1000000, as_of=date(2027, 1, 1))
    assert old.total_cost == Decimal("4.50")
    assert new.total_cost == Decimal("9.00")


def test_single_token_precision() -> None:
    result = estimate_cost(MODEL, 1, 1, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("0.00000525")


def test_large_workload() -> None:
    result = estimate_cost(MODEL, 1000000, 1000000, requests=1000000, as_of=REFERENCE_DATE)
    assert result.total_cost == Decimal("5250000")
