
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
INDEX_FILE = DATA_DIR / "documents.json"

documents = [
    {
        "id": "doc1",
        "title": "Python Programming",
        "content": "Python is a programming language used in AI and software development."
    },
    {
        "id": "doc2",
        "title": "Machine Learning",
        "content": "Machine learning uses data and algorithms to learn patterns."
    },
    {
        "id": "doc3",
        "title": "Natural Language Processing",
        "content": "NLP helps computers understand and process human language."
    },
    {
        "id": "doc4",
        "title": "Azure AI",
        "content": "Microsoft Azure provides cloud-based artificial intelligence services."
    },
    {
        "id": "doc5",
        "title": "Speech Recognition",
        "content": "Speech recognition converts human speech into written text."
    }
]


def create_index():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(INDEX_FILE, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4, ensure_ascii=False)

    print("Document indexing completed!")
    print("Total Documents:", len(documents))
    print("Index Location:", INDEX_FILE)


if __name__ == "__main__":
    create_index()
