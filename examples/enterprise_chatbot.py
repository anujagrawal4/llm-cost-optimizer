"""Enterprise AI chatbot cost projection example."""

from datetime import date

from llm_cost_optimizer import list_models, project_cost


def main() -> None:
    """Compare enterprise chatbot operating costs."""
    snapshot = date(2027, 1, 1)

    print("=" * 75)
    print("LLM COST OPTIMIZER - ENTERPRISE CHATBOT")
    print("=" * 75)
    print("Daily requests : 100,000")
    print("Input tokens   : 2,000 per request")
    print("Output tokens  : 500 per request")
    print(f"Pricing date   : {snapshot}")
    print("Currency       : USD")
    print("-" * 75)

    print(f"{'Model':<24}{'Daily':>14}{'Monthly':>16}{'Annual':>18}")
    print("-" * 75)

    for model in list_models(snapshot):
        costs = project_cost(
            model=model,
            input_tokens=2000,
            output_tokens=500,
            requests_per_day=100000,
            as_of=snapshot,
        )

        print(
            f"{model:<24}"
            f"{costs['daily']:>14,.2f}"
            f"{costs['monthly']:>16,.2f}"
            f"{costs['annual']:>18,.2f}"
        )

    print("=" * 75)
    print("Assumes constant usage and unchanged pricing.")


if __name__ == "__main__":
    main()
