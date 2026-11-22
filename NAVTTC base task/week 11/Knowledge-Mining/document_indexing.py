
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
INDEX_FILE = DATA_DIR / "document_index.json"

documents = [
    {
        "id": "doc1",
        "title": "Python for AI",
        "content": "Python is a programming language used in artificial intelligence."
    },
    {
        "id": "doc2",
        "title": "Machine Learning",
        "content": "Machine learning allows computers to learn patterns from data."
    },
    {
        "id": "doc3",
        "title": "Computer Vision",
        "content": "Computer vision enables computers to understand images."
    },
    {
        "id": "doc4",
        "title": "Natural Language Processing",
        "content": "NLP helps computers understand and process human language."
    }
]


def create_index(documents):

    index = {}

    for document in documents:
        index[document["id"]] = {
            "title": document["title"],
            "content": document["content"]
        }

    return index


def save_index(index):

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(INDEX_FILE, "w", encoding="utf-8") as file:
        json.dump(index, file, indent=4)

    print("Document index saved successfully.")
    print("Location:", INDEX_FILE)


if __name__ == "__main__":

    search_index = create_index(documents)

    save_index(search_index)

    print("\nIndexed Documents:")

    for doc_id, document in search_index.items():
        print(doc_id, "-", document["title"])
