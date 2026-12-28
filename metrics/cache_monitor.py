
class CacheMonitor:

    def __init__(self):
        self.total_requests = 0
        self.cache_hits = 0
        self.cache_misses = 0
        self.unknown_requests = 0

        self.total_input_tokens = 0
        self.total_cached_tokens = 0

        self.request_history = []

    def record_usage(self, usage):

        if usage is None:
            return

        input_tokens = usage.prompt_tokens or 0

        prompt_details = getattr(
            usage,
            "prompt_tokens_details",
            None
        )

        self.total_requests += 1
        self.total_input_tokens += input_tokens

        if prompt_details is None:

            self.unknown_requests += 1

            self.request_history.append({
                "request": self.total_requests,
                "input_tokens": input_tokens,
                "cached_tokens": None,
                "uncached_tokens": None,
                "cache_status": "UNAVAILABLE"
            })

            return

        cached_tokens = (
            getattr(prompt_details, "cached_tokens", 0) or 0
        )

        cached_tokens = min(
            max(cached_tokens, 0),
            input_tokens
        )

        self.total_cached_tokens += cached_tokens

        if cached_tokens > 0:
            self.cache_hits += 1
            cache_status = "HIT"

        else:
            self.cache_misses += 1
            cache_status = "MISS"

        self.request_history.append({
            "request": self.total_requests,
            "input_tokens": input_tokens,
            "cached_tokens": cached_tokens,
            "uncached_tokens": input_tokens - cached_tokens,
            "cache_status": cache_status
        })

    def get_summary(self):

        if self.total_input_tokens > 0:
            cache_hit_rate = (
                self.total_cached_tokens
                / self.total_input_tokens
            ) * 100

        else:
            cache_hit_rate = 0.0

        return {
            "total_requests": self.total_requests,
            "cache_hits": self.cache_hits,
            "cache_misses": self.cache_misses,
            "unknown_requests": self.unknown_requests,
            "total_input_tokens": self.total_input_tokens,
            "total_cached_tokens": self.total_cached_tokens,
            "cache_hit_rate": round(cache_hit_rate, 2),
            "request_history": self.request_history
        }

    def reset(self):

        self.total_requests = 0
        self.cache_hits = 0
        self.cache_misses = 0
        self.unknown_requests = 0

        self.total_input_tokens = 0
        self.total_cached_tokens = 0

        self.request_history = []
