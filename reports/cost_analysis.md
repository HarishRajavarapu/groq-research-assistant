# Cost Analysis Report

## 1. Project Overview

**Project:** Groq Research Assistant  
**API Provider:** Groq  
**Model:** `openai/gpt-oss-20b`

This report describes the token usage and estimated API costs recorded by the research assistant.

## 2. Pricing Configuration

The application uses the following pricing constants in `metrics/cost_tracker.py`.

| Token category | Price per 1 million tokens |
|---|---:|
| Uncached input tokens | $0.17 |
| Cached input tokens | $0.09 |
| Output tokens | $0.36 |

These are the configured pricing assumptions used by the application. They should be checked against the provider's current pricing before treating estimates as actual billed charges.

## 3. Cost Calculation Method

The application calculates costs separately for uncached input, cached input, and output tokens.

**Uncached input cost**

(Uncached Input Tokens / 1,000,000) × $0.17

**Cached input cost**

(Cached Input Tokens / 1,000,000) × $0.09

**Output cost**

(Output Tokens / 1,000,000) × $0.36

**Total estimated cost**

Uncached Input Cost + Cached Input Cost + Output Cost

## 4. Example Calculation

A test calculation used:

- Input tokens: 1,000
- Cached tokens: 256
- Uncached tokens: 744
- Output tokens: 500

| Cost component | Estimated cost |
|---|---:|
| Uncached input | $0.00012648 |
| Cached input | $0.00002304 |
| Output | $0.00018000 |
| **Total** | **$0.00032952** |

## 5. Cost Monitoring Features

The cost tracker supports:

- Per-request cost calculations.
- Separate cached and uncached input costs.
- Output-token cost calculations.
- Cumulative cost summaries.
- Request-level cost history.
- Resetting cost metrics for a new tracking session.

## 6. Implementation Notes

The application records token usage from Groq API responses and calculates estimated costs using the configured pricing constants.

Cost tracking is maintained separately for each research question. Cache monitoring, in contrast, is cumulative across questions within the same application session.

## 7. Limitations

- Costs are estimates based on configured pricing, not verified billing statements.
- Actual charges may differ if provider pricing changes.
- Cache-related cost calculations depend on the cached-token information reported by the API.
- Missing cache metadata can make the precise cached-versus-uncached cost breakdown incomplete.

## 8. Conclusion

The cost-tracking component provides transparent token-based cost estimates and records detailed request-level usage.

This helps evaluate the operational cost of research tasks and provides a foundation for future cost optimization.