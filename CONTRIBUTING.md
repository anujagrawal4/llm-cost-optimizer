# Contributing to LLM Cost Optimizer

Thank you for considering a contribution.

The project welcomes improvements that make LLM cost estimation more
accurate, transparent, accessible and maintainable.

## Ways to contribute

- Report calculation errors.
- Correct outdated provider pricing.
- Add support for additional models.
- Improve documentation and examples.
- Expand automated test coverage.
- Suggest useful cost optimization features.
- Improve cross-platform compatibility.

## Development setup

Fork the repository and clone your fork.

```bash
git clone https://github.com/YOUR_USERNAME/llm-cost-optimizer.git
cd llm-cost-optimizer
uv sync --locked
```

Create a dedicated branch.

```bash
git switch -c feature/your-feature
```

## Development standards

- Support Python 3.11 and later.
- Use type annotations for public functions.
- Use Decimal for monetary values.
- Keep provider-specific pricing separate from calculations.
- Maintain backward compatibility where practical.
- Avoid unnecessary runtime dependencies.
- Include tests for new functionality.
- Update relevant documentation.

## Validation

Run the following commands before submitting a pull request.

```bash
uv run ruff format src tests examples
uv run ruff check src tests examples
uv run mypy src tests examples
uv run pytest --cov-fail-under=100
uv build
```

## Adding a model

1. Verify pricing against the official provider documentation.
2. Record the model identifier and provider.
3. Confirm the pricing unit and applicable pricing tier.
4. Update the pricing catalog.
5. Add tests covering the new model.
6. Update the pricing documentation.
7. Review existing ranking and comparison expectations.

## Updating pricing

Include the following information in the pull request:

- Official pricing source
- Previous pricing
- Updated pricing
- Effective date
- Verification date
- Applicable restrictions or discounts

Preserve historical pricing scenarios where supported.

## Commit conventions

Recommended commit prefixes:

| Prefix | Purpose |
|---|---|
| feat | New functionality |
| fix | Bug correction |
| docs | Documentation |
| test | Automated tests |
| refactor | Internal improvements |
| ci | Continuous integration |
| chore | Project maintenance |

## Pull requests

Keep pull requests focused and provide enough context for reviewers
to reproduce and validate the change.

Do not include credentials, customer information, proprietary code
or confidential enterprise workloads.
