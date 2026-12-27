"""Date-aware pricing catalog for supported LLM providers.

All prices represent standard paid API rates in USD per million
tokens. Cached input, batch discounts, and additional tool charges
are excluded.
"""

from datetime import date
from decimal import Decimal

from llm_cost_optimizer.models import ModelPricing

LAST_VERIFIED = date(2026, 12, 27)

PRICING_SOURCES = {
    "openai": "https://developers.openai.com/api/docs/models/gpt-5.4-mini",
    "anthropic": "https://platform.claude.com/docs/en/about-claude/pricing",
    "google": "https://ai.google.dev/gemini-api/docs/pricing",
}


def get_catalog(as_of: date | None = None) -> dict[str, ModelPricing]:
    """Return standard model pricing for the supplied date."""
    effective_date = as_of if as_of is not None else date.today()

    if effective_date < LAST_VERIFIED:
        raise ValueError("Historical pricing before 2026-12-27 is unavailable.")

    if effective_date >= date(2027, 1, 1):
        gemini_input = Decimal("1.50")
        gemini_output = Decimal("7.50")
    else:
        gemini_input = Decimal("0.75")
        gemini_output = Decimal("3.75")

    return {
        "gpt-5.4-mini": ModelPricing(
            provider="openai",
            model="gpt-5.4-mini",
            input_price=Decimal("0.75"),
            output_price=Decimal("4.50"),
        ),
        "claude-haiku-4-5": ModelPricing(
            provider="anthropic",
            model="claude-haiku-4-5",
            input_price=Decimal("1.00"),
            output_price=Decimal("5.00"),
        ),
        "gemini-3.8-flash": ModelPricing(
            provider="google",
            model="gemini-3.8-flash",
            input_price=gemini_input,
            output_price=gemini_output,
        ),
    }


def get_pricing(model: str, as_of: date | None = None) -> ModelPricing:
    """Look up model pricing using a case-insensitive model identifier."""
    catalog = get_catalog(as_of)
    model_id = model.strip().lower()

    if model_id not in catalog:
        supported = ", ".join(sorted(catalog))
        raise ValueError(f"Unsupported model: {model}. Supported models: {supported}")

    return catalog[model_id]


def list_models(as_of: date | None = None) -> list[str]:
    """Return supported model identifiers in alphabetical order."""
    return sorted(get_catalog(as_of))


def list_providers(as_of: date | None = None) -> list[str]:
    """Return supported provider names in alphabetical order."""
    return sorted({entry.provider for entry in get_catalog(as_of).values()})
