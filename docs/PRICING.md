# Pricing Methodology

## Pricing snapshot

Last reviewed: December 27, 2026

All rates are expressed in USD per one million tokens.

| Model | Input | Output | Effective period in catalog |
|---|---:|---:|---|
| GPT-5.4 mini | 0.75 | 4.50 | December 27, 2026 onward |
| Claude Haiku 4.5 | 1.00 | 5.00 | December 27, 2026 onward |
| Gemini 3.8 Flash | 0.75 | 3.75 | December 27-31, 2026 |
| Gemini 3.8 Flash | 1.50 | 7.50 | January 1, 2027 onward |

Future dates use the latest applicable bundled pricing.
They do not guarantee future provider rates.

Historical dates before December 27, 2026 are unsupported.

## Official sources

- [OpenAI](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
- [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)
- [Google](https://ai.google.dev/gemini-api/docs/pricing)

## Calculation formulas

### Input cost

Input tokens multiplied by the input price, divided by 1,000,000.

### Output cost

Output tokens multiplied by the output price, divided by 1,000,000.

### Total cost

Input cost plus output cost.

### Multiple requests

Token consumption per request multiplied by the number of requests.

### Savings

Baseline cost minus the lowest available cost, including the baseline.

### Savings percentage

Savings divided by baseline cost, multiplied by 100.

A zero-cost baseline produces zero percentage savings.

## Projection assumptions

| Period | Calculation |
|---|---|
| Daily | Estimated cost for daily request volume |
| Monthly | Daily cost multiplied by 30 |
| Annual | Daily cost multiplied by 365 |

A projection uses a single pricing snapshot throughout the period.

## Exclusions

- Cached token pricing
- Batch processing discounts
- Tool invocation fees
- Search and grounding charges
- Storage charges
- Regional adjustments
- Taxes
- Enterprise contract discounts
- Automatic tokenization
- Retry and failure overhead
- Unannounced future price changes

## Pricing maintenance

When updating provider pricing:

1. Verify rates against official provider documentation.
2. Record the verification date.
3. Preserve applicable historical pricing rules.
4. Add tests for effective-date boundaries.
5. Update affected examples and documentation.
6. Execute the complete test suite.
