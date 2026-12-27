"""Command-line interface for LLM Cost Optimizer."""

import argparse
import json
from collections.abc import Sequence
from datetime import date

from llm_cost_optimizer import (
    compare_models,
    estimate_cost,
    get_catalog,
    optimize_cost,
)
from llm_cost_optimizer.reporting import to_csv


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="llm-cost",
        description="Compare, estimate, and optimize LLM API costs.",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    commands = {
        "models": "List supported models and pricing.",
        "estimate": "Estimate API usage costs.",
        "compare": "Compare costs across models.",
        "optimize": "Find potential savings against a baseline.",
    }

    for name, description in commands.items():
        command = subparsers.add_parser(name, help=description)

        command.add_argument(
            "--date",
            type=date.fromisoformat,
            default=date.today(),
            help="Pricing date in YYYY-MM-DD format.",
        )

        output_format = command.add_mutually_exclusive_group()

        output_format.add_argument(
            "--csv",
            action="store_true",
            help="Return spreadsheet-compatible CSV.",
        )

        output_format.add_argument(
            "--json",
            action="store_true",
            help="Return machine-readable JSON.",
        )

        if name != "models":
            command.add_argument(
                "--input",
                type=int,
                required=True,
                help="Input tokens per request.",
            )

            command.add_argument(
                "--output",
                type=int,
                required=True,
                help="Output tokens per request.",
            )

            command.add_argument(
                "--requests",
                type=int,
                default=1,
                help="Number of requests.",
            )

        if name in {"estimate", "optimize"}:
            command.add_argument(
                "--model",
                required=True,
                help="Model identifier.",
            )

    return parser


def run_command(args: argparse.Namespace) -> dict[str, object]:
    """Execute a CLI command and return structured results."""
    data: dict[str, object] = {
        "command": args.command,
        "pricing_date": args.date.isoformat(),
        "currency": "USD",
    }

    if args.command == "models":
        catalog = get_catalog(args.date)

        data["models"] = [
            {
                "provider": pricing.provider,
                "model": pricing.model,
                "input_per_million": str(pricing.input_price),
                "output_per_million": str(pricing.output_price),
            }
            for pricing in catalog.values()
        ]

        return data

    data["requests"] = args.requests
    data["input_tokens_per_request"] = args.input
    data["output_tokens_per_request"] = args.output

    if args.command == "estimate":
        estimate = estimate_cost(
            args.model,
            args.input,
            args.output,
            requests=args.requests,
            as_of=args.date,
        )

        data.update(
            {
                "model": estimate.pricing.model,
                "input_cost": str(estimate.input_cost),
                "output_cost": str(estimate.output_cost),
                "total_cost": str(estimate.total_cost),
            }
        )

    elif args.command == "compare":
        rankings = compare_models(
            args.input,
            args.output,
            requests=args.requests,
            as_of=args.date,
        )

        data["rankings"] = [
            {
                "rank": rank,
                "model": result.pricing.model,
                "total_cost": str(result.total_cost),
            }
            for rank, result in enumerate(rankings, start=1)
        ]

    else:
        optimization = optimize_cost(
            args.model,
            args.input,
            args.output,
            requests=args.requests,
            as_of=args.date,
        )

        data.update(
            {
                "current_model": optimization.baseline.pricing.model,
                "recommended_model": optimization.recommended.pricing.model,
                "current_cost": str(optimization.baseline.total_cost),
                "optimized_cost": str(optimization.recommended.total_cost),
                "savings": str(optimization.savings),
                "savings_percent": f"{optimization.savings_percent:.2f}",
                "should_switch": optimization.should_switch,
            }
        )

    return data


def display_results(data: dict[str, object]) -> None:
    """Display a human-readable cost report."""
    print("=" * 70)
    print("LLM COST OPTIMIZER")
    print("=" * 70)

    for key, value in data.items():
        label = key.replace("_", " ").title()

        if isinstance(value, list):
            print("-" * 70)

            for item in value:
                print(" | ".join(f"{k}: {v}" for k, v in item.items()))
        else:
            print(f"{label:<30} {value}")

    print("=" * 70)


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        data = run_command(args)
    except ValueError as error:
        parser.error(str(error))

    if args.json:
        print(json.dumps(data, indent=2))
    elif args.csv:
        print(to_csv(data), end="")
    else:
        display_results(data)

    return 0
