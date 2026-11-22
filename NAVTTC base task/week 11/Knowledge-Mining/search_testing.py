
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "data" / "document_index.json"


def search_documents(query):

    if not INDEX_FILE.exists():
        print("Index file not found. Run document_indexing.py first.")
        return []

    with open(INDEX_FILE, "r", encoding="utf-8") as file:
        documents = json.load(file)

    query_words = set(query.lower().split())

    results = []

    for doc_id, document in documents.items():

        content = (
            document["title"] + " " + document["content"]
        ).lower()

        score = sum(
            1 for word in query_words
            if word in content
        )

        if score > 0:
            results.append({
                "id": doc_id,
                "title": document["title"],
                "score": score,
                "content": document["content"]
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results


query = "AI programming language"

print("Search Query:", query)
print("\nSearch Results:\n")

for result in search_documents(query):

    print("Document:", result["id"])
    print("Title:", result["title"])
    print("Match Score:", result["score"])
    print("Content:", result["content"])
    print()
