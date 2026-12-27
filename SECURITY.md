# Security Policy

## Supported versions

| Version | Status |
|---|---|
| Latest 0.1.x release | Supported once published |
| Development branch | Best effort |

## Reporting a vulnerability

Please avoid publicly disclosing sensitive vulnerability details.

Use GitHub private vulnerability reporting through the repository
Security tab when available.

If private reporting is unavailable, open a general issue requesting
a private communication channel without including vulnerability details.

## Information to include in a private report

- Affected version
- Operating system
- Python version
- Description of the issue
- Reproduction steps
- Potential impact
- Suggested remediation, if available

Remove all credentials, personal information and confidential data
before submitting a report.

## Security architecture

The current implementation:

- Requires no provider API keys.
- Performs cost calculations locally.
- Uses the Python standard library at runtime.
- Does not intentionally transmit workload information.
- Does not require access to customer prompts or responses.

## Scope

Security reports may include unsafe input handling, packaging issues,
unexpected information disclosure and dependency-related concerns.
