"""Enterprise LLM cost optimization demonstration."""

from datetime import date

from llm_cost_optimizer import optimize_cost


def main() -> None:
    """Generate an annual cost optimization report."""
    result = optimize_cost(
        current_model="gemini-3.8-flash",
        input_tokens=2000,
        output_tokens=500,
        requests=100000 * 365,
        as_of=date(2027, 1, 1),
    )

    print("=" * 65)
    print("           LLM COST OPTIMIZER")
    print("       Enterprise Optimization Report")
    print("=" * 65)

    print(f"Current model      : {result.baseline.pricing.model}")
    print("Daily requests     : 100,000")
    print("Annual requests    : 36,500,000")
    print("Pricing snapshot   : 2027-01-01")
    print("-" * 65)

    print("ANNUAL COST RANKINGS")
    print("-" * 65)

    for rank, estimate in enumerate(result.rankings, start=1):
        print(f"{rank}. {estimate.pricing.model:<25}${estimate.total_cost:>15,.2f}")

    print("-" * 65)
    print("COST OPTIMIZATION OPPORTUNITY")
    print("-" * 65)

    print(f"Lowest-cost model  : {result.recommended.pricing.model}")
    print(f"Current annual cost: ${result.baseline.total_cost:,.2f}")
    print(f"Lowest annual cost : ${result.recommended.total_cost:,.2f}")
    print(f"Annual savings     : ${result.savings:,.2f}")
    print(f"Monthly average    : ${result.savings / 12:,.2f}")
    print(f"Cost reduction     : {result.savings_percent:.2f}%")

    print("=" * 65)
    print("Assumes fixed pricing and identical token consumption.")
    print("Validate quality, latency, and compliance before switching.")


if __name__ == "__main__":
    main()
