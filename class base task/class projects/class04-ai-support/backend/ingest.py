
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.vector_store import add_documents


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_documents():
    """Read all TXT files from the data folder."""

    documents = []

    for file_path in DATA_DIR.glob("*.txt"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        if not content.strip():
            continue

        document = Document(
            page_content=content,
            metadata={
                "source": file_path.name
            }
        )

        documents.append(document)

    return documents


def split_documents(documents):
    """Divide documents into smaller text chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    return chunks


def ingest_knowledge_base():
    """Load, split and store documents in Astra DB."""

    print("Reading knowledge documents...")

    documents = load_documents()

    if not documents:
        print("No TXT documents found in the data folder.")
        return

    print(f"Loaded {len(documents)} documents.")

    chunks = split_documents(documents)

    print(f"Created {len(chunks)} text chunks.")

    stored_count = add_documents(chunks)

    print(f"Successfully stored {stored_count} chunks in Astra DB.")


if __name__ == "__main__":
    ingest_knowledge_base()
