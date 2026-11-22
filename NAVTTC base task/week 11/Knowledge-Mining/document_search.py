documents = {
    "doc1": "Python is a programming language used in AI.",
    "doc2": "Machine learning learns patterns from data.",
    "doc3": "Computer vision analyzes images and videos.",
    "doc4": "Natural language processing works with text.",
    "doc5": "Deep learning uses neural networks."
}


def search_documents(query):

    query_words = set(query.lower().split())

    results = []

    for doc_id, content in documents.items():

        content_words = set(content.lower().split())

        score = len(query_words.intersection(content_words))

        if score > 0:
            results.append((score, doc_id, content))

    results.sort(reverse=True)

    return results


query = "AI programming language"

print("Search Query:", query)
print("\nSearch Results:")

for score, doc_id, content in search_documents(query):

    print("\nDocument:", doc_id)
    print("Match Score:", score)
    print("Content:", content)