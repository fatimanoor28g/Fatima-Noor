
from backend.rag.detective_vectorstore import (
    get_detective_vector_store,
)


def search_evidence(case_id: str, query: str, limit: int = 5):
    if not case_id.strip():
        raise ValueError("Case ID is required.")

    if not query.strip():
        raise ValueError("Search query is required.")

    vector_store = get_detective_vector_store()

    results = vector_store.similarity_search(
        query=query,
        k=limit,
        filter={"case_id": case_id},
    )

    return [
        {
            "content": document.page_content,
            "source": document.metadata.get("source", "Unknown"),
            "case_id": document.metadata.get("case_id"),
        }
        for document in results
    ]
