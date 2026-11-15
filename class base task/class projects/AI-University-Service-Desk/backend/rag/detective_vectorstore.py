
import os
from functools import lru_cache

from dotenv import load_dotenv
from langchain_astradb import AstraDBVectorStore

from backend.rag.embeddings import get_embeddings

load_dotenv()


@lru_cache(maxsize=1)
def get_detective_vector_store():

    endpoint = os.getenv("ASTRA_DB_API_ENDPOINT")
    token = os.getenv("ASTRA_DB_APPLICATION_TOKEN")

    collection_name = os.getenv(
        "DETECTIVE_ASTRA_DB_COLLECTION",
        "detective_evidence"
    )

    if not endpoint or not token:
        raise ValueError(
            "ASTRA DB endpoint or application token is missing."
        )

    print("Initializing Detective Astra vector store...")

    vector_store = AstraDBVectorStore(
        collection_name=collection_name,
        embedding=get_embeddings(),
        api_endpoint=endpoint,
        token=token
    )

    print("Detective Astra vector store initialized.")

    return vector_store
