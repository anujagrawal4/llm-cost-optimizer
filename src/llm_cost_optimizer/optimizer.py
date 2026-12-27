"""Cost comparison and optimization across LLM providers."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from llm_cost_optimizer.calculator import estimate_cost
from llm_cost_optimizer.models import CostEstimate
from llm_cost_optimizer.providers import list_models


@dataclass(frozen=True, slots=True)
class OptimizationResult:
    """Cost optimization recommendation against a baseline model."""

    baseline: CostEstimate
    recommended: CostEstimate
    rankings: tuple[CostEstimate, ...]

    @property
    def savings(self) -> Decimal:
        """Return absolute savings in USD."""
        return self.baseline.total_cost - self.recommended.total_cost

    @property
    def savings_percent(self) -> Decimal:
        """Return percentage savings relative to the baseline."""
        if self.baseline.total_cost == 0:
            return Decimal("0")

        return self.savings / self.baseline.total_cost * 100

    @property
    def should_switch(self) -> bool:
        """Return whether switching reduces estimated token costs."""
        return self.savings > 0


def compare_models(
    input_tokens: int,
    output_tokens: int,
    *,
    requests: int = 1,
    models: list[str] | None = None,
    as_of: date | None = None,
) -> list[CostEstimate]:
    """Rank selected models from lowest to highest estimated cost."""
    snapshot = as_of if as_of is not None else date.today()

    selected = list_models(snapshot) if models is None else models

    if not selected:
        raise ValueError("At least one model is required.")

    unique_models = {model.strip().lower() for model in selected}

    estimates = [
        estimate_cost(
            model=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            requests=requests,
            as_of=snapshot,
        )
        for model in sorted(unique_models)
    ]

    return sorted(
        estimates,
        key=lambda estimate: (
            estimate.total_cost,
            estimate.pricing.model,
        ),
    )


def optimize_cost(
    current_model: str,
    input_tokens: int,
    output_tokens: int,
    *,
    requests: int = 1,
    models: list[str] | None = None,
    as_of: date | None = None,
) -> OptimizationResult:
    """Find the lowest estimated cost while retaining the baseline option."""
    snapshot = as_of if as_of is not None else date.today()

    baseline = estimate_cost(
        model=current_model,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        requests=requests,
        as_of=snapshot,
    )

    if models is not None and not models:
        raise ValueError("At least one model is required.")

    candidates = None if models is None else [*models, current_model]

    rankings = compare_models(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        requests=requests,
        models=candidates,
        as_of=snapshot,
    )

    cheapest = rankings[0]

    recommended = cheapest if cheapest.total_cost < baseline.total_cost else baseline

    return OptimizationResult(
        baseline=baseline,
        recommended=recommended,
        rankings=tuple(rankings),
    )
