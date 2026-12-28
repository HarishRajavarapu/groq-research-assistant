# Groq Research Assistant – System Architecture

## 1. Overview

The Groq Research Assistant is a tool-using AI research application built with Python and the Groq API.

It accepts natural-language research questions, selects relevant tools, gathers information, and produces structured JSON research reports.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| AI inference provider | Groq |
| Language model | openai/gpt-oss-20b |
| API SDK | Groq Python SDK |
| Web search | DDGS |
| Data validation | Pydantic |
| Knowledge storage | JSON |
| Token monitoring | Custom Python module |
| Cost monitoring | Custom Python module |
| Cache monitoring | Custom Python module |

## 3. Architecture Components

### Application Layer

`app.py`

- Starts the application.
- Accepts user research questions.
- Displays generated research reports.
- Displays usage metrics.
- Saves individual JSON research reports.

### Agent Layer

`agent/research_agent.py`

- Manages the research workflow.
- Sends prompts to the Groq API.
- Handles model-generated tool calls.
- Executes the research loop.
- Generates the final structured JSON response.

`agent/prompts.py`

- Defines the system instructions.
- Explains available tools and research rules.
- Specifies the expected response format.

`agent/tool_executor.py`

- Defines available tool schemas.
- Maps tool names to Python functions.
- Executes the requested tools.

`agent/output_schema.py`

- Defines the Pydantic research-output schema.
- Validates the generated JSON response.

### Tools Layer

`tools/web_search.py`

Retrieves external information through web search.

`tools/knowledge_lookup.py`

Searches the internal JSON knowledge base.

`tools/calculator.py`

Evaluates mathematical expressions using a restricted AST-based evaluator.

### Metrics Layer

`metrics/token_tracker.py`

Tracks input tokens, output tokens, and total token usage.

`metrics/cost_tracker.py`

Estimates API costs using configured token-pricing values.

`metrics/cache_monitor.py`

Tracks reported cached tokens, cache hits, cache misses, and unavailable cache metadata.

### Storage Layer

`knowledge_base/knowledge.json`

Stores internal research information.

`reports/`

Stores research reports and performance documentation.

## 4. Research Workflow

1. The user enters a research question.
2. The application passes the question to the Research Agent.
3. The agent sends the system prompt, user question, and available tool definitions to Groq.
4. The model selects an appropriate tool.
5. The tool executor invokes the corresponding Python function.
6. Tool results are returned to the model.
7. The agent continues until it has sufficient research information or reaches its configured limit.
8. A second API request generates structured JSON using the research context.
9. Pydantic validates the JSON response.
10. The application records token, cost, and cache metrics.
11. The research result is saved as a JSON report.

## 5. Architecture Diagram

```mermaid
flowchart TD
    A[User Research Question] --> B[Application - app.py]
    B --> C[Research Agent]
    C --> D[Groq API - GPT OSS 20B]
    D --> E{Tool Required?}

    E -->|Yes| F[Tool Executor]
    F --> G[Web Search]
    F --> H[Knowledge Lookup]
    F --> I[Calculator]

    G --> J[Tool Results]
    H --> J
    I --> J

    J --> C
    E -->|No| K[Research Context]

    K --> L[Structured JSON Generation]
    L --> M[Pydantic Validation]
    M --> N[Final Research Report]

    N --> O[JSON Report Storage]

    C --> P[Token Tracker]
    C --> Q[Cost Tracker]
    C --> R[Cache Monitor]
```

## 6. Structured Research Output

The final response follows a predefined Pydantic schema containing:

- Research summary
- Key findings
- Supporting information
- Sources
- Conclusion

This makes the generated research output consistent and suitable for further processing.

## 7. Safety and Reliability

- Mathematical expressions are evaluated using a restricted AST-based calculator.
- Tool execution is limited by a maximum tool-call configuration.
- Research instructions prohibit invented search results and sources.
- Generated JSON is validated using Pydantic.
- API credentials are stored in an environment file rather than hardcoded in source files.

## 8. Provider-Specific Implementation Notes

This implementation uses the Groq Chat Completions API and Groq-reported cache metadata.

It does not use Anthropic's Messages API, native `cache_control` prompt-caching controls, or Anthropic extended-thinking budget parameters.

## 9. Conclusion

The architecture separates application logic, AI-agent orchestration, tool execution, structured output validation, and performance monitoring.

This modular design supports future improvements such as additional tools, persistent research history, improved retrieval, and a graphical user interface.