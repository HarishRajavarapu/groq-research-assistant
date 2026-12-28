# Groq Research Assistant

An AI-powered research assistant built with Python and Groq that performs multi-step research using external web search, an internal knowledge base, and mathematical calculation tools. It generates validated, structured JSON research reports and tracks token usage, estimated API costs, and reported cache performance.

## Features

- **AI-powered research:** Uses Groq's `openai/gpt-oss-20b` model.
- **Tool calling:** Automatically selects and executes relevant tools.
- **Web search:** Retrieves external information using DDGS.
- **Knowledge retrieval:** Searches a locally maintained JSON knowledge base.
- **Safe calculator:** Evaluates mathematical expressions using Python AST.
- **Structured JSON output:** Generates reports validated using Pydantic.
- **Token tracking:** Records input, output, and total token usage.
- **Cost estimation:** Calculates estimated API costs using configurable token prices.
- **Cache monitoring:** Records reported cache hits, misses, unavailable metadata, and cached-token usage.
- **Report generation:** Saves individual research reports as JSON files.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Groq API | AI model inference |
| GPT-OSS-20B | Research and reasoning |
| Groq Python SDK | API integration |
| DDGS | Web search |
| Pydantic | Structured output validation |
| JSON | Knowledge-base and report storage |

## Project Structure

```text
groq-research-assistant/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── agent/
│   ├── __init__.py
│   ├── research_agent.py
│   ├── tool_executor.py
│   ├── prompts.py
│   └── output_schema.py
│
├── tools/
│   ├── __init__.py
│   ├── web_search.py
│   ├── knowledge_lookup.py
│   └── calculator.py
│
├── metrics/
│   ├── token_tracker.py
│   ├── cost_tracker.py
│   └── cache_monitor.py
│
├── knowledge_base/
│   └── knowledge.json
│
├── reports/
│   ├── sample_queries.md
│   ├── cache_performance.md
│   ├── cost_analysis.md
│   └── latest_research.json
│
└── docs/
    └── architecture.md
├── screenshots/
│   ├── 01-ai-agent-research.png
│   ├── 02-web-search.png
│   ├── 03-calculator.png
│   └── 04-performance-metrics.png
```

## Requirements

- Python 3.10 or later
- Groq API key
- Internet connection for API access and web search

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/HarishRajavarapu/groq-research-assistant.git
cd groq-research-assistant
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Add:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own Groq API key.

Never commit your `.env` file or expose your API key publicly.

### 5. Run the application

```powershell
python app.py
```

Enter a research question when prompted.

To close the application, type:

```text
exit
```

## Available Research Tools

| Tool | Description |
|---|---|
| `web_search` | Searches the internet for current information |
| `search_knowledge` | Retrieves relevant information from the local knowledge base |
| `calculate` | Performs mathematical calculations safely |

## Example Research Questions

**Knowledge-base research**

```text
What is an AI Agent? Explain in simple terms.
```

**Web research**

```text
What are the latest developments in AI agents?
```

**Mathematical calculation**

```text
Calculate the total cost if 250 units cost $4 each and an additional $150 is charged.
```

**Combined research**

```text
Explain AI agent adoption and calculate the percentage increase from 200 to 350 organizations.
```

## Structured Output

Research reports follow a validated JSON structure:

```json
{
    "research_summary": "A concise research summary.",
    "key_findings": [
        "Important finding one.",
        "Important finding two."
    ],
    "supporting_information": [
        "Supporting information."
    ],
    "sources": [
        "Retrieved source or knowledge-base reference."
    ],
    "conclusion": "Final research conclusion."
}
```

## Performance Monitoring

The application includes three monitoring components:

- `TokenTracker`: Tracks API token consumption.
- `CostTracker`: Estimates input and output API costs.
- `CacheMonitor`: Tracks cache-related usage information reported by Groq.

Experimental cache results and configured cost assumptions are documented in:

- `reports/cache_performance.md`
- `reports/cost_analysis.md`

Cache measurements are provider-reported observations. Requests without cache metadata are classified as unavailable rather than cache misses. These measurements do not represent Anthropic's native prompt caching.

## 📸 Project Screenshots

### 1. AI Agent Research
![AI Agent Research](screenshots/01-ai-agent-research.png)

### 2. Web Search Tool
![Web Search](screenshots/02-web-search.png)

### 3. Calculator Tool
![Calculator](screenshots/03-calculator.png)

### 4. Performance Metrics
![Performance Metrics](screenshots/04-performance-metrics.png)