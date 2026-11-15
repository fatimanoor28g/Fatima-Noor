
from backend.rag.vectorstore import get_vector_store


def search_knowledge(query: str, limit: int = 4):

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query,
        k=min(limit, 4)
    )

    return [
        {
            "content": document.page_content[:2000],
            "source": document.metadata.get("source", "Unknown")
        }
        for document in results
    ]
