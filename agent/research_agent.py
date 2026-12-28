
import json

from groq import Groq

from config import (
    GROQ_API_KEY,
    MODEL_NAME,
    MAX_TOOL_CALLS,
    MAX_TOKENS,
    TEMPERATURE
)

from agent.prompts import SYSTEM_PROMPT
from agent.tool_executor import TOOLS, execute_tool
from agent.output_schema import ResearchOutput

from metrics.token_tracker import TokenTracker
from metrics.cost_tracker import CostTracker
from metrics.cache_monitor import CacheMonitor


class ResearchAgent:

    def __init__(self):

        if not GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY not found. Check your .env file."
            )

        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = MODEL_NAME

        # Persistent cache monitoring across questions
        self.cache_monitor = CacheMonitor()

    def record_metrics(
        self,
        usage,
        token_tracker,
        cost_tracker,
        cache_monitor
    ):

        if usage is None:
            return

        # Record token usage
        token_tracker.record_usage(usage)

        # Extract cached token information
        prompt_details = getattr(
            usage,
            "prompt_tokens_details",
            None
        )

        cached_tokens = 0

        if prompt_details is not None:
            cached_tokens = (
                getattr(prompt_details, "cached_tokens", 0) or 0
            )

        # Calculate and record API cost
        cost_tracker.record_cost(
            usage.prompt_tokens or 0,
            usage.completion_tokens or 0,
            cached_tokens=cached_tokens
        )

        # Record cache performance
        cache_monitor.record_usage(usage)

        print("Cache Usage Details:", prompt_details)

    def research(self, question: str) -> dict:

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ]

        # Per-question metrics
        token_tracker = TokenTracker()
        cost_tracker = CostTracker()

        # Shared session cache monitor
        cache_monitor = self.cache_monitor

        tool_calls_count = 0
        tool_history = []

        print("\nResearch Agent Started")
        print("=" * 50)

        # ==========================================
        # PHASE 1: RESEARCH USING AVAILABLE TOOLS
        # ==========================================

        research_draft = ""

        for iteration in range(MAX_TOOL_CALLS):

            print(f"\nAgent Iteration: {iteration + 1}")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOLS,
                tool_choice=(
                    "required" if iteration == 0 else "auto"
                ),
                max_completion_tokens=MAX_TOKENS,
                temperature=TEMPERATURE
            )

            self.record_metrics(
                response.usage,
                token_tracker,
                cost_tracker,
                cache_monitor
            )

            assistant_message = response.choices[0].message

            messages.append(
                assistant_message.model_dump(exclude_none=True)
            )

            # Execute requested tools
            if assistant_message.tool_calls:

                for tool_call in assistant_message.tool_calls:

                    if tool_calls_count >= MAX_TOOL_CALLS:
                        break

                    tool_name = tool_call.function.name

                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    print(f"\nTool Called: {tool_name}")
                    print("Arguments:", arguments)

                    tool_result = execute_tool(
                        tool_name,
                        arguments
                    )

                    tool_calls_count += 1

                    tool_history.append({
                        "tool": tool_name,
                        "arguments": arguments,
                        "result": tool_result
                    })

                    print("Tool execution completed.")

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(
                            tool_result,
                            ensure_ascii=False
                        )
                    })

                if tool_calls_count >= MAX_TOOL_CALLS:
                    research_draft = (
                        "Research stopped after reaching "
                        "the maximum tool-call limit. "
                        "Use only the available tool results."
                    )
                    break

                continue

            research_draft = assistant_message.content or ""
            break

        else:
            research_draft = (
                "The research iteration limit was reached. "
                "Use only the available research results."
            )

        # ==========================================
        # PHASE 2: STRUCTURED JSON REPORT
        # ==========================================

        print("\nGenerating structured research report...")

        research_context = {
            "question": question,
            "research_draft": research_draft,
            "tool_results": tool_history
        }

        # Generate JSON schema
        output_schema = ResearchOutput.model_json_schema()

        output_schema["additionalProperties"] = False

        structured_response = self.client.chat.completions.create(
            model=self.model,

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional research report generator. "
                        "Use the supplied research material to create an "
                        "accurate report. Do not invent facts or sources. "
                        "If no web source was used, return an empty "
                        "sources list. Follow the required JSON schema."
                    )
                },
                {
                    "role": "user",
                    "content": json.dumps(
                        research_context,
                        ensure_ascii=False
                    )
                }
            ],

            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "research_output",
                    "strict": True,
                    "schema": output_schema
                }
            },

            max_completion_tokens=MAX_TOKENS,
            temperature=TEMPERATURE
        )

        # Record structured-response metrics
        self.record_metrics(
            structured_response.usage,
            token_tracker,
            cost_tracker,
            cache_monitor
        )

        # Extract generated JSON
        final_answer = (
            structured_response.choices[0].message.content or "{}"
        )

        # Validate generated JSON
        structured_data = ResearchOutput.model_validate_json(
            final_answer
        )

        final_answer = structured_data.model_dump_json(
            indent=4
        )

        print("\nResearch Completed")
        print("=" * 50)

        return {
            "question": question,
            "answer": final_answer,
            "structured_output": structured_data.model_dump(),
            "model": self.model,

            # Per-question metrics
            "usage": token_tracker.get_summary(),
            "cost": cost_tracker.get_summary(),

            # Cumulative session cache metrics
            "cache": self.cache_monitor.get_summary(),

            "tool_calls": tool_calls_count,
            "tool_history": tool_history
        }
