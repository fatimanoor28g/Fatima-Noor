
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "data" / "documents.json"


def search_documents(query):
    if not INDEX_FILE.exists():
        print("Index not found. Run document_indexer.py first.")
        return

    with open(INDEX_FILE, "r", encoding="utf-8") as file:
        documents = json.load(file)

    document_texts = [
        doc["title"] + " " + doc["content"]
        for doc in documents
    ]

    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    document_vectors = vectorizer.fit_transform(document_texts)

    query_vector = vectorizer.transform([query])

    scores = cosine_similarity(
        query_vector,
        document_vectors
    )[0]

    results = sorted(
        zip(documents, scores),
        key=lambda item: item[1],
        reverse=True
    )

    print("\nKNOWLEDGE MINING SEARCH RESULTS")

    found = False

    for document, score in results:
        if score > 0:
            found = True
            print("\nDocument:", document["id"])
            print("Title:", document["title"])
            print("Similarity:", round(float(score), 3))
            print("Content:", document["content"])

    if not found:
        print("No relevant documents found.")


if __name__ == "__main__":
    while True:
        query = input("\nSearch documents (or exit): ")

        if query.lower().strip() == "exit":
            break

        search_documents(query)
