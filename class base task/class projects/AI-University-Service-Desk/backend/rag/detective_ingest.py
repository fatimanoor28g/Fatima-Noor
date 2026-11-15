
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.rag.detective_vectorstore import (
    get_detective_vector_store,
)


def ingest_case_evidence(case_id: str, filename: str, content: str):
    if not case_id.strip():
        raise ValueError("Case ID is required.")

    if not filename.lower().endswith(".txt"):
        raise ValueError("Only TXT evidence files are supported.")

    if not content.strip():
        raise ValueError("Evidence file is empty.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
    )

    document = Document(
        page_content=content,
        metadata={
            "case_id": case_id,
            "source": filename,
        },
    )

    chunks = splitter.split_documents([document])

    vector_store = get_detective_vector_store()

    vector_store.add_documents(chunks)

    return {
        "case_id": case_id,
        "filename": filename,
        "chunks_added": len(chunks),
    }
