"""Tests for the multi-provider pricing catalog."""

from datetime import date
from decimal import Decimal

import pytest

from llm_cost_optimizer.providers import (
    LAST_VERIFIED,
    PRICING_SOURCES,
    get_catalog,
    get_pricing,
    list_models,
    list_providers,
)

REFERENCE_DATE = date(2026, 12, 27)


def test_openai_pricing() -> None:
    pricing = get_pricing("gpt-5.4-mini", REFERENCE_DATE)
    assert pricing.provider == "openai"
    assert pricing.input_price == Decimal("0.75")
    assert pricing.output_price == Decimal("4.50")


def test_anthropic_pricing() -> None:
    pricing = get_pricing("claude-haiku-4-5", REFERENCE_DATE)
    assert pricing.provider == "anthropic"
    assert pricing.input_price == Decimal("1.00")
    assert pricing.output_price == Decimal("5.00")


def test_google_promotional_pricing() -> None:
    pricing = get_pricing("gemini-3.8-flash", date(2026, 12, 31))
    assert pricing.input_price == Decimal("0.75")
    assert pricing.output_price == Decimal("3.75")


def test_google_updated_pricing() -> None:
    pricing = get_pricing("gemini-3.8-flash", date(2027, 1, 1))
    assert pricing.input_price == Decimal("1.50")
    assert pricing.output_price == Decimal("7.50")


def test_case_insensitive_lookup() -> None:
    pricing = get_pricing("GPT-5.4-MINI", REFERENCE_DATE)
    assert pricing.provider == "openai"


def test_whitespace_handling() -> None:
    pricing = get_pricing("  gpt-5.4-mini  ", REFERENCE_DATE)
    assert pricing.model == "gpt-5.4-mini"


def test_unknown_model() -> None:
    with pytest.raises(ValueError, match="Unsupported model"):
        get_pricing("unknown-model", REFERENCE_DATE)


def test_empty_model() -> None:
    with pytest.raises(ValueError, match="Unsupported model"):
        get_pricing("", REFERENCE_DATE)


def test_unsupported_historical_date() -> None:
    with pytest.raises(ValueError, match="Historical pricing"):
        get_catalog(date(2025, 1, 1))


def test_model_discovery() -> None:
    models = list_models(REFERENCE_DATE)
    assert models == [
        "claude-haiku-4-5",
        "gemini-3.8-flash",
        "gpt-5.4-mini",
    ]


def test_provider_discovery() -> None:
    assert list_providers(REFERENCE_DATE) == ["anthropic", "google", "openai"]


def test_pricing_sources() -> None:
    for provider in list_providers(REFERENCE_DATE):
        assert PRICING_SOURCES[provider].startswith("https://")


def test_verification_date() -> None:
    assert LAST_VERIFIED == REFERENCE_DATE


def test_catalog_isolation() -> None:
    catalog = get_catalog(REFERENCE_DATE)
    catalog.clear()
    assert len(get_catalog(REFERENCE_DATE)) == 3


def test_default_date() -> None:
    assert get_catalog() == get_catalog(date.today())
