
import hashlib

from backend.rag.loader import load_documents
from backend.rag.vectorstore import get_vector_store


def ingest_documents():
    documents = load_documents()

    if not documents:
        print("No documents found in sample_data.")
        return

    print(f"Found {len(documents)} documents.")

    vector_store = get_vector_store()

    document_ids = []

    for document in documents:
        identity = (
            document.metadata.get("source", "")
            + "|"
            + str(document.metadata.get("page", ""))
            + "|"
            + document.page_content
        )

        document_id = hashlib.sha256(
            identity.encode("utf-8")
        ).hexdigest()

        document_ids.append(document_id)

    vector_store.add_documents(
        documents,
        ids=document_ids
    )

    print(
        f"Successfully processed {len(documents)} documents "
        "in Astra DB."
    )


if __name__ == "__main__":
    ingest_documents()
