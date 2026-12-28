
from ddgs import DDGS


def web_search(query: str, max_results: int = 5) -> list:
    """
    Search the internet and return structured web results.
    """

    if not query or not query.strip():
        return [{"error": "Search query cannot be empty."}]

    try:
        print(f"Searching the web for: {query}")

        with DDGS() as search_engine:
            results = search_engine.text(
                query.strip(),
                region="wt-wt",
                safesearch="moderate",
                max_results=max_results,
                backend="auto"
            )

        formatted_results = []

        for result in results:
            formatted_results.append({
                "title": result.get("title", ""),
                "url": result.get("href", ""),
                "snippet": result.get("body", "")
            })

        if not formatted_results:
            return [{"message": "No search results found."}]

        return formatted_results

    except Exception as error:
        return [{
            "error": f"Web search failed: {str(error)}"
        }]


if __name__ == "__main__":
    query = "Latest developments in AI agents"

    results = web_search(query, max_results=5)

    print("\nWeb Search Results:\n")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Title:", result.get("title", ""))
        print("URL:", result.get("url", ""))
        print("Snippet:", result.get("snippet", ""))
