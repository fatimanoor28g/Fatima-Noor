import os

from dotenv import load_dotenv
from langchain_astradb import AstraDBVectorStore

from backend.rag.embeddings import get_embeddings

load_dotenv()


def get_vector_store():
    endpoint = os.getenv("ASTRA_DB_API_ENDPOINT")
    token = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
    collection_name = os.getenv(
        "ASTRA_DB_COLLECTION",
        "university_knowledge"
    )

    if not endpoint or not token:
        raise ValueError("Astra DB credentials are missing.")

    return AstraDBVectorStore(
        collection_name=collection_name,
        embedding=get_embeddings(),
        api_endpoint=endpoint,
        token=token,
    )
