# Sample Research Queries and Outputs

## 1. Project Overview

The Groq Research Assistant accepts natural-language research questions, selects relevant tools, and generates structured JSON research reports.

## 2. Sample Queries

### Query 1: Knowledge Base Research

**Question:** What is an AI Agent? Explain in simple terms.

**Tool:** `search_knowledge`

**Purpose:** Retrieve relevant information about AI Agents from the internal knowledge base.

**Expected result:** A structured explanation covering the definition, purpose, and basic working of an AI Agent.

### Query 2: Retrieval-Augmented Generation

**Question:** What is Retrieval-Augmented Generation (RAG)?

**Tool:** `search_knowledge`

**Purpose:** Retrieve stored information about RAG from the internal knowledge base.

**Expected result:** An explanation of how RAG combines information retrieval with language-model generation.

### Query 3: Current Web Research

**Question:** What are the latest developments in AI agents?

**Tool:** `web_search`

**Purpose:** Search the internet for current information and relevant sources.

**Expected result:** A research summary supported by retrieved web results and source URLs.

### Query 4: Mathematical Calculation

**Question:** Calculate the total cost if 250 units cost $4 each and an additional $150 is charged.

**Tool:** `calculate`

**Purpose:** Perform a mathematical calculation using the safe calculator tool.

**Expected calculation:**

250 × 4 + 150 = **1,150**

### Query 5: Combined Research

**Question:** Explain the growth of AI agent adoption and calculate the percentage increase from 200 organizations to 350 organizations.

**Tools:**
- `search_knowledge`
- `web_search`
- `calculate`

**Purpose:** Combine internal knowledge retrieval, external web research, and mathematical computation in one research workflow.

**Expected calculation:**

((350 - 200) / 200) × 100 = **75%**

## 3. Structured Output Format

Research responses are validated against a Pydantic model and generated in JSON format.

The output contains:

1. `research_summary`
2. `key_findings`
3. `supporting_information`
4. `sources`
5. `conclusion`

## 4. Tool Summary

| Tool | Function |
|---|---|
| `web_search` | Retrieves external web information |
| `search_knowledge` | Searches the internal JSON knowledge base |
| `calculate` | Performs safe mathematical calculations |

## 5. Conclusion

These sample queries demonstrate the assistant's ability to perform knowledge retrieval, web research, mathematical calculations, and multi-tool research while producing structured JSON reports.