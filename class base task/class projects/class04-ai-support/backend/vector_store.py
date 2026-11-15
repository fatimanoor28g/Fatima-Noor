
import os

from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_astradb import AstraDBVectorStore

load_dotenv()

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL,
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)


def get_vector_store():
    """Connect to Astra DB vector store."""

    endpoint = os.getenv("ASTRA_DB_API_ENDPOINT")
    token = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
    collection_name = os.getenv(
        "ASTRA_DB_COLLECTION",
        "knowledge_base"
    )

    if not endpoint or not token:
        raise ValueError(
            "Astra DB credentials are missing from the .env file."
        )

    vector_store = AstraDBVectorStore(
        embedding=embeddings,
        collection_name=collection_name,
        api_endpoint=endpoint,
        token=token
    )

    return vector_store


def add_documents(documents):
    """Store document chunks in Astra DB."""

    vector_store = get_vector_store()
    vector_store.add_documents(documents)

    return len(documents)


def search_knowledge_base(query: str, k: int = 4) -> str:
    """Retrieve relevant knowledge chunks."""

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k
    )

    if not results:
        return ""

    formatted_results = []

    for index, document in enumerate(results, start=1):
        formatted_results.append(
            f"Source {index}:\n{document.page_content}"
        )

    return "\n\n".join(formatted_results)

