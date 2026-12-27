"""Provider-independent LLM cost calculation engine."""

from datetime import date
from decimal import Decimal

from llm_cost_optimizer.models import CostEstimate, ModelPricing, TokenUsage
from llm_cost_optimizer.providers import get_pricing

MILLION = Decimal("1000000")


def calculate_cost(
    pricing: ModelPricing,
    usage: TokenUsage,
) -> CostEstimate:
    """Calculate input and output costs in USD without rounding."""
    input_cost = Decimal(usage.input_tokens) * pricing.input_price / MILLION
    output_cost = Decimal(usage.output_tokens) * pricing.output_price / MILLION

    return CostEstimate(
        pricing=pricing,
        usage=usage,
        input_cost=input_cost,
        output_cost=output_cost,
    )


def estimate_cost(
    model: str,
    input_tokens: int,
    output_tokens: int,
    *,
    requests: int = 1,
    as_of: date | None = None,
) -> CostEstimate:
    """Estimate cost for one or more identical requests."""
    if isinstance(requests, bool) or not isinstance(requests, int):
        raise TypeError("Requests must be an integer.")

    if requests < 1:
        raise ValueError("Requests must be at least one.")

    pricing = get_pricing(model, as_of)
    usage = TokenUsage(input_tokens, output_tokens)

    aggregate_usage = TokenUsage(
        input_tokens=usage.input_tokens * requests,
        output_tokens=usage.output_tokens * requests,
    )

    return calculate_cost(pricing, aggregate_usage)


def project_cost(
    model: str,
    input_tokens: int,
    output_tokens: int,
    *,
    requests_per_day: int,
    as_of: date | None = None,
) -> dict[str, Decimal]:
    """Project spending at a fixed pricing snapshot and constant usage.

    Monthly projections assume 30 days.
    Annual projections assume 365 days.
    """
    daily = estimate_cost(
        model=model,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        requests=requests_per_day,
        as_of=as_of,
    )

    return {
        "daily": daily.total_cost,
        "monthly": daily.total_cost * 30,
        "annual": daily.total_cost * 365,
    }
