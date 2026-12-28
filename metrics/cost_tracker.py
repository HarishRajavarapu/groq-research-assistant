
class CostTracker:

    # Groq pricing for openai/gpt-oss-20b
    # USD per 1 million tokens

    INPUT_PRICE_PER_MILLION = 0.17
    CACHED_INPUT_PRICE_PER_MILLION = 0.09
    OUTPUT_PRICE_PER_MILLION = 0.36

    def __init__(self):

        self.total_input_cost = 0.0
        self.total_output_cost = 0.0
        self.total_cached_input_cost = 0.0

        self.request_history = []

    def calculate_cost(
        self,
        input_tokens,
        output_tokens,
        cached_tokens=0
    ):

        cached_tokens = min(
            max(cached_tokens, 0),
            input_tokens
        )

        uncached_tokens = input_tokens - cached_tokens

        uncached_input_cost = (
            uncached_tokens / 1_000_000
        ) * self.INPUT_PRICE_PER_MILLION

        cached_input_cost = (
            cached_tokens / 1_000_000
        ) * self.CACHED_INPUT_PRICE_PER_MILLION

        input_cost = (
            uncached_input_cost + cached_input_cost
        )

        output_cost = (
            output_tokens / 1_000_000
        ) * self.OUTPUT_PRICE_PER_MILLION

        total_cost = input_cost + output_cost

        return {
            "input_tokens": input_tokens,
            "cached_tokens": cached_tokens,
            "uncached_tokens": uncached_tokens,
            "uncached_input_cost": round(uncached_input_cost, 10),
            "cached_input_cost": round(cached_input_cost, 10),
            "input_cost": round(input_cost, 10),
            "output_cost": round(output_cost, 10),
            "total_cost": round(total_cost, 10)
        }

    def record_cost(
        self,
        input_tokens,
        output_tokens,
        cached_tokens=0
    ):

        costs = self.calculate_cost(
            input_tokens,
            output_tokens,
            cached_tokens
        )

        self.total_input_cost += costs["input_cost"]
        self.total_output_cost += costs["output_cost"]
        self.total_cached_input_cost += costs["cached_input_cost"]

        self.request_history.append({
            "request": len(self.request_history) + 1,
            **costs
        })

        return costs

    def get_summary(self):

        return {
            "total_input_cost": round(
                self.total_input_cost, 10
            ),
            "total_cached_input_cost": round(
                self.total_cached_input_cost, 10
            ),
            "total_output_cost": round(
                self.total_output_cost, 10
            ),
            "total_cost": round(
                self.total_input_cost + self.total_output_cost,
                10
            ),
            "request_history": self.request_history
        }

    def reset(self):

        self.total_input_cost = 0.0
        self.total_output_cost = 0.0
        self.total_cached_input_cost = 0.0

        self.request_history = []
