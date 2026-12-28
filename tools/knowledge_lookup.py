
import json
from pathlib import Path


# Locate the knowledge base file
KNOWLEDGE_FILE = (
    Path(__file__).resolve().parent.parent
    / "knowledge_base"
    / "knowledge.json"
)


def search_knowledge(query: str) -> list:
    """
    Search the local knowledge base for relevant information.
    """

    try:
        # Load knowledge base
        with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
            knowledge = json.load(file)

        # Convert query into searchable words
        query_words = query.lower().split()

        results = []

        # Search each knowledge entry
        for item in knowledge:
            searchable_text = (
                item["topic"] + " "
                + item["title"] + " "
                + item["content"]
            ).lower()

            # Check whether query words match
            matched_words = [
                word for word in query_words
                if word in searchable_text
            ]

            if matched_words:
                results.append({
                    "id": item["id"],
                    "topic": item["topic"],
                    "title": item["title"],
                    "content": item["content"],
                    "relevance": len(matched_words)
                })

        # Sort results by relevance
        results.sort(
            key=lambda item: item["relevance"],
            reverse=True
        )

        return results

    except FileNotFoundError:
        return [{"error": "Knowledge base file not found."}]

    except json.JSONDecodeError:
        return [{"error": "Knowledge base contains invalid JSON."}]

    except Exception as error:
        return [{"error": str(error)}]

if __name__ == "__main__":
    query = "What is an AI Agent?"

    print("Searching knowledge base...")
    print("Query:", query)

    results = search_knowledge(query)

    print("\nSearch Results:")

    for result in results:
        print(result)
