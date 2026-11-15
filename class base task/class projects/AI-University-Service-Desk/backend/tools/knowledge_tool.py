
from langchain_core.tools import tool

from backend.rag.retriever import search_knowledge


@tool
def search_university_knowledge(query: str) -> str:
    """
    Search the university's uploaded documents.
    Use this tool for questions about library timings,
    university policies, complaints and room booking rules.
    Answer using the retrieved document information only.
    """

    results = search_knowledge(query, limit=4)

    if not results:
        return "No relevant university information was found in the uploaded documents."

    response = []

    for item in results:
        response.append(
            f"Source: {item['source']}\n"
            f"Information: {item['content']}"
        )

    return "\n\n".join(response)
