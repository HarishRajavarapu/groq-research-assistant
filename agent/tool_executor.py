
from tools.web_search import web_search
from tools.knowledge_lookup import search_knowledge
from tools.calculator import calculate


# Tool definitions for Groq function calling
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the internet for current information and relevant web pages.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The topic or question to search for."
                    },
                    "max_results": {
                        "type": "integer",
                        "description": "Maximum number of search results.",
                        "default": 5
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_knowledge",
            "description": "Search the local knowledge base for stored information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The question or topic to look up."
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Perform mathematical calculations using a safe expression evaluator.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression to calculate, such as 250 * 4 + 150."
                    }
                },
                "required": ["expression"]
            }
        }
    }
]


def execute_tool(tool_name: str, arguments: dict):
    """Execute the requested tool."""

    if tool_name == "web_search":
        return web_search(
            arguments["query"],
            arguments.get("max_results", 5)
        )

    elif tool_name == "search_knowledge":
        return search_knowledge(arguments["query"])

    elif tool_name == "calculate":
        return calculate(arguments["expression"])

    else:
        return {"error": f"Unknown tool: {tool_name}"}
