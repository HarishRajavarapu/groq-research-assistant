
class TokenTracker:
    def __init__(self):
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_requests = 0
        self.request_history = []

    def record_usage(self, usage):
        """Record token usage from a Groq API response."""

        if usage is None:
            return

        input_tokens = usage.prompt_tokens or 0
        output_tokens = usage.completion_tokens or 0

        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        self.total_requests += 1

        self.request_history.append({
            "request": self.total_requests,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens
        })

    def get_summary(self):
        """Return aggregate token usage."""

        return {
            "total_requests": self.total_requests,
            "input_tokens": self.total_input_tokens,
            "output_tokens": self.total_output_tokens,
            "total_tokens": (
                self.total_input_tokens
                + self.total_output_tokens
            ),
            "request_history": self.request_history
        }

    def reset(self):
        """Reset all token counters."""

        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_requests = 0
        self.request_history = []
