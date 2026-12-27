# LLM Cost Optimizer

[![CI](https://github.com/anujagrawal4/llm-cost-optimizer/actions/workflows/ci.yml/badge.svg)](https://github.com/anujagrawal4/llm-cost-optimizer/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/llm-finops)](https://pypi.org/project/llm-finops/)
[![Python](https://img.shields.io/pypi/pyversions/llm-finops)](https://pypi.org/project/llm-finops/)
[![License](https://img.shields.io/github/license/anujagrawal4/llm-cost-optimizer)](https://github.com/anujagrawal4/llm-cost-optimizer/blob/main/LICENSE)
![Dependencies](https://img.shields.io/badge/runtime_dependencies-zero-brightgreen)

**Estimate, compare and optimize LLM API costs across multiple AI providers.**

LLM Cost Optimizer is a lightweight Python SDK and command-line application
for developers, AI architects and FinOps teams evaluating the financial
impact of large language model workloads.

It runs locally, requires no API keys and has zero third-party runtime
dependencies.

## Why this project exists

Choosing an LLM for an enterprise application involves understanding
how token consumption, request volume and provider pricing affect
operating costs.

A small difference in per-token pricing can translate into substantial
annual expenditure at enterprise scale.

This project helps teams answer questions such as:

- How much will an AI-powered application cost each month?
- Which supported model has the lowest token cost for a workload?
- How much could a model change save?
- How will a scheduled pricing change affect operating costs?
- How can cost estimates be exported into existing reporting tools?

## Features

- Multi-provider API pricing catalog
- Date-aware pricing lookup
- Input and output token cost breakdowns
- Single and bulk request estimation
- Daily, monthly and annual projections
- Cost-based model ranking
- Baseline-aware savings analysis
- Custom model pricing through the Python SDK
- JSON and CSV output
- Decimal-based monetary calculations
- Offline operation
- Zero third-party runtime dependencies

## Enterprise example

Consider an enterprise AI chatbot processing the following workload.

| Parameter | Value |
|---|---:|
| Daily requests | 100,000 |
| Input tokens per request | 2,000 |
| Output tokens per request | 500 |
| Annual requests | 36,500,000 |
| Pricing snapshot | January 1, 2027 |

Using the bundled pricing snapshot:

| Model | Daily cost | 30-day cost | Annual cost |
|---|---:|---:|---:|
| GPT-5.4 mini | $375 | $11,250 | $136,875 |
| Claude Haiku 4.5 | $450 | $13,500 | $164,250 |
| Gemini 3.8 Flash | $675 | $20,250 | $246,375 |

The difference between the highest and lowest estimated annual costs
is **$109,500 (44.44%)**.

This is an illustrative calculation assuming identical token consumption
and constant pricing. Actual savings depend on model quality, tokenization,
latency, retry rates and application requirements.

## Supported providers

| Provider | Model identifier | Pricing source |
|---|---|---|
| OpenAI | `gpt-5.4-mini` | [Official pricing](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |
| Anthropic | `claude-haiku-4-5` | [Official pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| Google | `gemini-3.8-flash` | [Official pricing](https://ai.google.dev/gemini-api/docs/pricing) |

The bundled catalog was last reviewed on December 27, 2026.

Pricing is maintained as an offline snapshot. Future provider changes
require catalog updates unless already represented in the pricing rules.

See [Pricing methodology](https://github.com/anujagrawal4/llm-cost-optimizer/blob/main/docs/PRICING.md).

## Installation

### Install from PyPI

```bash
pip install llm-finops
```

Requires Python 3.11 or later.

### Try without permanent installation

```bash
uvx --from llm-finops llm-cost models
```

### Verify installation

```bash
llm-cost --help
```

| Interface | Name |
|---|---|
| PyPI distribution | `llm-finops` |
| Python import | `llm_cost_optimizer` |
| CLI command | `llm-cost` |

[View package on PyPI](https://pypi.org/project/llm-finops/)

### Install from source with pip

Requires Python 3.11 or later and Git.

```bash
git clone https://github.com/anujagrawal4/llm-cost-optimizer.git
cd llm-cost-optimizer
python -m pip install .
```

### Development installation with uv

```bash
git clone https://github.com/anujagrawal4/llm-cost-optimizer.git
cd llm-cost-optimizer
uv sync --locked
```

When using uv, prefix the CLI examples below with `uv run`.

## Quick start

### Discover supported models

```bash
llm-cost models
```

### Estimate workload costs

```bash
llm-cost estimate --model gpt-5.4-mini --input 2000 --output 500 --requests 100000
```

### Compare models

```bash
llm-cost compare --input 2000 --output 500 --requests 100000 --date 2027-01-01
```

### Identify potential savings

```bash
llm-cost optimize --model gemini-3.8-flash --input 2000 --output 500 --requests 100000 --date 2027-01-01
```

### Generate JSON output

```bash
llm-cost optimize --model gemini-3.8-flash --input 2000 --output 500 --requests 100000 --date 2027-01-01 --json
```

Example response:

```json
{
  "command": "optimize",
  "pricing_date": "2027-01-01",
  "currency": "USD",
  "requests": 100000,
  "input_tokens_per_request": 2000,
  "output_tokens_per_request": 500,
  "current_model": "gemini-3.8-flash",
  "recommended_model": "gpt-5.4-mini",
  "current_cost": "675.00",
  "optimized_cost": "375.00",
  "savings": "300.00",
  "savings_percent": "44.44",
  "should_switch": true
}
```

Monetary values are serialized as strings to preserve decimal precision.

### Export CSV

```bash
llm-cost compare --input 2000 --output 500 --requests 100000 --csv > comparison.csv
```

## Python SDK

### Estimate API costs

```python
from llm_cost_optimizer import estimate_cost

result = estimate_cost(
    model="gpt-5.4-mini",
    input_tokens=2000,
    output_tokens=500,
    requests=100000,
)

print(result.input_cost)
print(result.output_cost)
print(result.total_cost)
```

### Compare providers

```python
from llm_cost_optimizer import compare_models

results = compare_models(
    input_tokens=2000,
    output_tokens=500,
    requests=100000,
)

for result in results:
    print(result.pricing.model, result.total_cost)
```

### Optimize an existing workload

```python
from datetime import date

from llm_cost_optimizer import optimize_cost

result = optimize_cost(
    current_model="gemini-3.8-flash",
    input_tokens=2000,
    output_tokens=500,
    requests=36500000,
    as_of=date(2027, 1, 1),
)

print(result.recommended.pricing.model)
print(result.savings)
print(f"{result.savings_percent:.2f}%")
```

### Project annual expenditure

```python
from llm_cost_optimizer import project_cost

costs = project_cost(
    model="gpt-5.4-mini",
    input_tokens=2000,
    output_tokens=500,
    requests_per_day=100000,
)

print(costs["daily"])
print(costs["monthly"])
print(costs["annual"])
```

### Use custom enterprise pricing

```python
from decimal import Decimal

from llm_cost_optimizer import ModelPricing, TokenUsage, calculate_cost

pricing = ModelPricing(
    provider="custom",
    model="enterprise-model",
    input_price=Decimal("1.25"),
    output_price=Decimal("4.50"),
)

usage = TokenUsage(
    input_tokens=1000000,
    output_tokens=500000,
)

result = calculate_cost(pricing, usage)

print(result.total_cost)
```

## Architecture

```mermaid
flowchart TD
    A[CLI] --> B[Python SDK]
    B --> C[Cost Calculator]
    B --> D[Optimization Engine]
    D --> C
    C --> E[Pricing Catalog]
    C --> F[Immutable Data Models]
    E --> G[OpenAI]
    E --> H[Anthropic]
    E --> I[Google]
    A --> J[Reporting]
    J --> K[Terminal]
    J --> L[JSON]
    J --> M[CSV]
```

The calculation engine operates independently of provider-specific
pricing rules. The CLI reuses the same calculation and optimization
functions exposed through the Python SDK.

See [Architecture documentation](https://github.com/anujagrawal4/llm-cost-optimizer/blob/main/docs/ARCHITECTURE.md).

## Development

Install development dependencies:

```bash
uv sync --locked
```

Run automated tests:

```bash
uv run pytest
```

Run quality checks:

```bash
uv run ruff format --check src tests examples
uv run ruff check src tests examples
uv run mypy src tests examples
```

Build distributable packages:

```bash
uv build
```

Run the included examples:

```bash
uv run python examples/enterprise_chatbot.py
uv run python examples/optimization_report.py
```

## Continuous integration

The GitHub Actions workflow is configured to validate:

- Python 3.11, 3.12, 3.13 and 3.14
- Ubuntu, Windows and macOS
- Code formatting and linting
- Strict static type checking
- Automated tests with a 100% coverage requirement
- Wheel and source distribution builds
- Isolated package installation

## Limitations

- Pricing data is maintained manually.
- Estimates use supplied token counts.
- All monetary estimates are expressed in USD.
- Monthly projections assume 30 days.
- Annual projections assume 365 days.
- Projections use a fixed pricing snapshot.
- Cached tokens, batch discounts and additional tool charges are excluded.
- Model quality and latency are outside the current optimization algorithm.
- Recommendations require independent validation before production adoption.

## Roadmap

- [x] Multi-provider pricing catalog
- [x] Date-aware cost estimation
- [x] Cost comparison and optimization
- [x] Python SDK
- [x] Command-line interface
- [x] JSON and CSV reporting
- [x] Automated tests
- [x] Continuous integration configuration
- [ ] Additional model and provider coverage
- [ ] Cached token pricing
- [ ] Batch API pricing
- [ ] Configurable pricing catalogs
- [ ] Budget-based model selection
- [ ] Quality and latency constraints
- [ ] Tokenizer integration

## Author

**Anuj Agrawal**

Technology Architect

[GitHub](https://github.com/anujagrawal4)

## Disclaimer

This independent project is unaffiliated with the listed AI providers.

All pricing estimates are informational. Verify current provider pricing
and workload-specific requirements before making financial or
architectural decisions.

## Contributing

Contributions are welcome.

Please review the [contribution guidelines](https://github.com/anujagrawal4/llm-cost-optimizer/blob/main/CONTRIBUTING.md)
before submitting a pull request.

## Security

For vulnerability reporting, see the [security policy](https://github.com/anujagrawal4/llm-cost-optimizer/blob/main/SECURITY.md).

## Changelog

See the [changelog](https://github.com/anujagrawal4/llm-cost-optimizer/blob/main/CHANGELOG.md) for release history.

## License

Distributed under the [MIT License](https://github.com/anujagrawal4/llm-cost-optimizer/blob/main/LICENSE).

Copyright (c) 2026 Anuj Agrawal.
