
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

knowledge_base = [
    {
        "question": "What is Python?",
        "answer": "Python is a high-level programming language."
    },
    {
        "question": "What is artificial intelligence?",
        "answer": "Artificial Intelligence enables machines to perform intelligent tasks."
    },
    {
        "question": "What is machine learning?",
        "answer": "Machine Learning allows computers to learn patterns from data."
    },
    {
        "question": "What is Azure AI?",
        "answer": "Azure AI provides Microsoft cloud services for building AI applications."
    },
    {
        "question": "What is NLP?",
        "answer": "Natural Language Processing helps computers understand human language."
    },
    {
        "question": "What is speech recognition?",
        "answer": "Speech recognition converts spoken language into text."
    }
]

questions = [item["question"] for item in knowledge_base]

vectorizer = TfidfVectorizer(ngram_range=(1, 2))
question_vectors = vectorizer.fit_transform(questions)


def answer_question(user_question):
    query_vector = vectorizer.transform([user_question])

    scores = cosine_similarity(
        query_vector,
        question_vectors
    )[0]

    best_index = scores.argmax()
    best_score = scores[best_index]

    if best_score < 0.12:
        return "Sorry, I could not find a relevant answer."

    return knowledge_base[best_index]["answer"]


if __name__ == "__main__":
    print("QUESTION ANSWERING SYSTEM")
    print("Type 'exit' to stop.")

    while True:
        question = input("\nAsk a question: ")

        if question.lower().strip() == "exit":
            break

        print("Answer:", answer_question(question))
