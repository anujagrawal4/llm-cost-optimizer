# Architecture

## Design goals

LLM Cost Optimizer follows a modular design with a small public API,
predictable calculations and minimal installation requirements.

The primary goals are:

- Provider-independent cost calculation
- Explicit monetary precision
- Reproducible pricing scenarios
- Offline execution
- Testable components
- Zero third-party runtime dependencies

## Components

| Module | Responsibility |
|---|---|
| models.py | Immutable pricing, usage and cost objects |
| providers/catalog.py | Provider pricing and effective dates |
| calculator.py | Cost estimation and projections |
| optimizer.py | Model ranking and savings analysis |
| reporting.py | CSV serialization |
| cli.py | Argument parsing and output presentation |

## Request flow

```mermaid
sequenceDiagram
    participant User
    participant CLI
    participant Optimizer
    participant Calculator
    participant Catalog

    User->>CLI: Submit workload
    CLI->>Optimizer: Request comparison
    Optimizer->>Catalog: Discover models
    Catalog-->>Optimizer: Supported identifiers
    loop Each candidate
        Optimizer->>Calculator: Estimate cost
        Calculator->>Catalog: Retrieve pricing
        Catalog-->>Calculator: Model pricing
        Calculator-->>Optimizer: Cost estimate
    end
    Optimizer-->>CLI: Ranked estimates
    CLI-->>User: Formatted report
```

## Architecture decisions

### ADR-001 - Decimal arithmetic

Use Python Decimal values for monetary calculations to avoid binary
floating-point representation errors.

Calculations remain subject to the active Decimal context precision.

### ADR-002 - Immutable data models

Frozen dataclasses protect validated pricing and usage objects from
accidental modification.

### ADR-003 - Offline pricing catalog

Local pricing data enables reproducible calculations without network
access, credentials or provider API expenditure.

The trade-off is the need for regular pricing maintenance.

### ADR-004 - Shared business logic

The CLI delegates calculations to the Python SDK so that terminal
and programmatic usage follow the same business rules.

### ADR-005 - Deterministic optimization

Models are ranked by estimated cost and model identifier.

The current model is retained when switching would produce no savings.

### ADR-006 - Standard library implementation

Runtime functionality is implemented with the Python standard library.
Development and packaging tools remain separate dependencies.

## Extension points

Future versions may introduce:

- External pricing catalog loaders
- Provider-specific pricing strategies
- Model quality constraints
- Regional pricing
- Token counting adapters
- Additional reporting formats

## Operational considerations

No API keys are required.

The current implementation does not transmit workloads to external
services. Calculations are performed locally using numerical token counts.
