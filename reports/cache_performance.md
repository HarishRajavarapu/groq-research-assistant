# Cache Performance Report

## 1. Project Overview

**Project:** Groq Research Assistant  
**Provider:** Groq API  
**Model:** `openai/gpt-oss-20b`

This report evaluates prompt-cache usage observed during research-assistant experiments.

The application records:
- Total API requests
- Cache hits and misses
- Requests with unavailable cache metadata
- Total input tokens
- Cached input tokens
- Token-based cache hit rate

## 2. Experimental Results

Two research questions were executed during the same application session:

1. What is an AI Agent? Explain in simple terms.
2. What is Retrieval-Augmented Generation (RAG)?

The cache monitor recorded the following cumulative results.

| Metric | Observed value |
|---|---:|
| Total API requests | 6 |
| Cache hits | 2 |
| Cache misses | 0 |
| Unavailable cache records | 4 |
| Total input tokens | 4,437 |
| Total cached tokens | 512 |
| Cache hit rate | 11.54% |

## 3. Request-Level Results

| Request | Input tokens | Cached tokens | Status |
|---|---:|---:|---|
| 1 | 495 | 256 | HIT |
| 2 | 764 | Unavailable | UNAVAILABLE |
| 3 | 896 | Unavailable | UNAVAILABLE |
| 4 | 494 | 256 | HIT |
| 5 | 613 | Unavailable | UNAVAILABLE |
| 6 | 1,175 | Unavailable | UNAVAILABLE |

## 4. Cache Hit Rate Calculation

The application calculates the token-based cache hit rate using:

Cache Hit Rate = (Total Cached Tokens / Total Input Tokens) × 100

= (512 / 4437) × 100

= **11.54%**

This is a token-based metric, not a request-based metric.

## 5. Observations

- Two API requests reported 256 cached tokens each.
- Four requests did not provide cache metadata.
- Requests with unavailable metadata were classified separately rather than incorrectly counted as cache misses.
- Cache information was collected across multiple research questions in one application session.
- The measured cache hit rate was 11.54%.

## 6. Limitations

The Groq API did not provide cache metadata for every request in this experiment.

Therefore:
- The actual cache status of four requests could not be determined.
- The measured cache hit rate does not demonstrate the assignment's target of greater than 70%.
- Results may vary depending on model behavior, prompt similarity, and provider-side caching.

This implementation uses Groq's reported cache-usage metadata. It does not implement Anthropic's native `cache_control` mechanism.

## 7. Conclusion

The Groq Research Assistant successfully records cache-related usage information, distinguishes confirmed cache hits from unavailable metadata, and calculates a token-based cache hit rate.

The experiment confirms that cache monitoring is operational, while also identifying limitations in the availability of provider-reported cache information.