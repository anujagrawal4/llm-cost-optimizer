# Changelog

All significant changes to this project are documented here.

The project follows Semantic Versioning.

## [Unreleased]

### Planned

- Additional model coverage
- Cached token pricing
- Batch API pricing
- Configurable pricing catalogs
- Budget-aware model selection

## [0.1.4] - 2026-12-27

### Fixed

- Corrected architecture documentation links on PyPI.
- Corrected pricing methodology links on PyPI.

### Added

- Automated README compatibility regression tests.
- Documentation file existence checks.
- Package installation command validation.

No changes to runtime behavior or public interfaces.

## [0.1.3] - 2026-12-27

### Added

- Explicit Python 3.11 through 3.14 compatibility classifiers.
- Author website in PyPI project metadata.
- Developer audience and platform classifiers.

### Changed

- Removed the download statistics badge pending reliable reporting.
- Improved package metadata and documentation presentation.

No changes to runtime behavior or public interfaces.

## [0.1.2] - 2026-12-27

### Fixed

- Fixed broken documentation links on the PyPI project page.
- Replaced relative README links with absolute GitHub URLs for contribution guidelines, security policy, changelog and license.

## [0.1.1] - 2026-12-27

### Added

- Public PyPI distribution as llm-finops.
- GitHub Actions Trusted Publishing using OIDC.
- Isolated package installation validation.
- Public SDK and CLI installation verification.
- PyPI installation instructions and package badges.

### Changed

- Adopted llm-finops as the Python distribution name.
- Preserved the existing Python import and CLI interfaces.
- Configured explicit Python module packaging.

## [0.1.0] - 2026-12-27

### Added

- Immutable pricing and token usage data models.
- Decimal-based cost estimation.
- OpenAI, Anthropic and Google pricing support.
- Date-aware pricing snapshots.
- Scheduled pricing transitions.
- Single and multiple request estimation.
- Daily, monthly and annual cost projections.
- Model comparison and deterministic ranking.
- Baseline-aware cost optimization.
- Absolute and percentage savings calculations.
- Public Python SDK.
- Command-line interface.
- JSON and CSV reporting.
- Enterprise workload examples.
- Automated test suite.
- Strict static type checking.
- Cross-platform CI configuration.
- Wheel and source distribution packaging.
- Architecture and pricing documentation.

### Known limitations

- Pricing updates are manually maintained.
- Cost projections assume constant usage and pricing.
- Token counts are supplied by the caller.
- Model quality and latency are outside the optimization algorithm.
- Cached tokens and batch discounts are excluded.
