
import json

from agent.research_agent import ResearchAgent


def main():

    print("=" * 55)
    print("             GROQ RESEARCH ASSISTANT")
    print("=" * 55)

    try:
        agent = ResearchAgent()

        print("\nResearch Assistant is ready!")
        print("Enter a research question.")
        print("Type 'exit' to close the application.")

        while True:

            question = input("\nYour Research Question: ").strip()

            if question.lower() in ["exit", "quit"]:
                print("\nThank you for using Groq Research Assistant.")
                break

            if not question:
                print("Please enter a valid question.")
                continue

            result = agent.research(question)

            print("\n" + "=" * 55)
            print("                 FINAL ANSWER")
            print("=" * 55)

            print(result["answer"])

            print("\n" + "-" * 55)
            print("RESEARCH METRICS")
            print("-" * 55)

            print("Model:", result["model"])
            print("Tool Calls:", result["tool_calls"])

            print(
                "Input Tokens:",
                result["usage"]["input_tokens"]
            )

            print(
                "Output Tokens:",
                result["usage"]["output_tokens"]
            )

            print(
                "Total Tokens:",
                result["usage"]["total_tokens"]
            )

            print("\nTool History:")

            for tool in result["tool_history"]:
                print("-", tool["tool"])

                       # Save latest research result
            with open(
                "reports/latest_research.json",
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    result,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            # Save a separate report for each question
            import datetime
            import re

            timestamp = datetime.datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            safe_question = re.sub(
                r"[^a-zA-Z0-9]+",
                "_",
                question
            ).strip("_")[:40]

            report_filename = (
                f"reports/{timestamp}_{safe_question}.json"
            )

            with open(
                report_filename,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    result,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            print(
                "\nResearch report saved to:",
                report_filename
            )

            print("\nResearch result saved to reports/latest_research.json")


    except Exception as error:
        print("\nApplication Error:", error)


if __name__ == "__main__":
    main()
