"""Core data models for LLM cost estimation."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class ModelPricing:
    """Model pricing in USD per one million tokens."""

    provider: str
    model: str
    input_price: Decimal
    output_price: Decimal

    def __post_init__(self) -> None:
        if not self.provider.strip():
            raise ValueError("Provider cannot be empty.")

        if not self.model.strip():
            raise ValueError("Model cannot be empty.")

        for price in (self.input_price, self.output_price):
            if not isinstance(price, Decimal):
                raise TypeError("Prices must be Decimal values.")

            if not price.is_finite() or price < 0:
                raise ValueError("Prices must be finite and non-negative.")


@dataclass(frozen=True, slots=True)
class TokenUsage:
    """Token consumption for an LLM workload."""

    input_tokens: int
    output_tokens: int

    def __post_init__(self) -> None:
        for tokens in (self.input_tokens, self.output_tokens):
            if isinstance(tokens, bool) or not isinstance(tokens, int):
                raise TypeError("Token counts must be integers.")

            if tokens < 0:
                raise ValueError("Token counts cannot be negative.")

    @property
    def total_tokens(self) -> int:
        """Return combined input and output tokens."""
        return self.input_tokens + self.output_tokens


@dataclass(frozen=True, slots=True)
class CostEstimate:
    """Estimated API cost for a specific model and workload."""

    pricing: ModelPricing
    usage: TokenUsage
    input_cost: Decimal
    output_cost: Decimal

    def __post_init__(self) -> None:
        for cost in (self.input_cost, self.output_cost):
            if not isinstance(cost, Decimal):
                raise TypeError("Costs must be Decimal values.")

            if not cost.is_finite() or cost < 0:
                raise ValueError("Costs must be finite and non-negative.")

    @property
    def total_cost(self) -> Decimal:
        """Return total estimated cost in USD."""
        return self.input_cost + self.output_cost
