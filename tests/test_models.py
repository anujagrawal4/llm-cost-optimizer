"""Unit tests for core data models."""

from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from llm_cost_optimizer import CostEstimate, ModelPricing, TokenUsage


def test_valid_pricing() -> None:
    pricing = ModelPricing(
        provider="Example",
        model="test-model",
        input_price=Decimal("2.50"),
        output_price=Decimal("10.00"),
    )
    assert pricing.input_price == Decimal("2.50")
    assert pricing.output_price == Decimal("10.00")


def test_empty_provider() -> None:
    with pytest.raises(ValueError, match="Provider"):
        ModelPricing("", "test", Decimal("1"), Decimal("2"))


def test_empty_model() -> None:
    with pytest.raises(ValueError, match="Model"):
        ModelPricing("Example", " ", Decimal("1"), Decimal("2"))


@pytest.mark.parametrize("price", ["-1", "NaN", "Infinity"])
def test_invalid_pricing(price: str) -> None:
    with pytest.raises(ValueError):
        ModelPricing("Example", "test", Decimal(price), Decimal("2"))


def test_float_pricing_rejected() -> None:
    with pytest.raises(TypeError):
        ModelPricing("Example", "test", 1.5, Decimal("2"))  # type: ignore[arg-type]


def test_token_usage() -> None:
    usage = TokenUsage(input_tokens=1000, output_tokens=500)
    assert usage.total_tokens == 1500


def test_zero_tokens() -> None:
    usage = TokenUsage(0, 0)
    assert usage.total_tokens == 0


@pytest.mark.parametrize("inputs,outputs", [(-1, 100), (100, -1)])
def test_negative_tokens(inputs: int, outputs: int) -> None:
    with pytest.raises(ValueError):
        TokenUsage(inputs, outputs)


def test_boolean_tokens_rejected() -> None:
    with pytest.raises(TypeError):
        TokenUsage(True, 100)


def test_float_tokens_rejected() -> None:
    with pytest.raises(TypeError):
        TokenUsage(1.5, 100)  # type: ignore[arg-type]


def test_immutable_usage() -> None:
    usage = TokenUsage(100, 200)
    with pytest.raises(FrozenInstanceError):
        usage.input_tokens = 500  # type: ignore[misc]


def test_total_cost() -> None:
    pricing = ModelPricing("Example", "test", Decimal("2"), Decimal("8"))
    usage = TokenUsage(1000000, 1000000)
    estimate = CostEstimate(pricing, usage, Decimal("2"), Decimal("8"))
    assert estimate.total_cost == Decimal("10")


def test_negative_cost() -> None:
    pricing = ModelPricing("Example", "test", Decimal("2"), Decimal("8"))
    usage = TokenUsage(100, 200)
    with pytest.raises(ValueError):
        CostEstimate(pricing, usage, Decimal("-1"), Decimal("2"))


def test_float_cost_rejected() -> None:
    pricing = ModelPricing("Example", "test", Decimal("2"), Decimal("8"))
    usage = TokenUsage(100, 200)
    with pytest.raises(TypeError):
        CostEstimate(pricing, usage, 1.5, Decimal("2"))  # type: ignore[arg-type]
