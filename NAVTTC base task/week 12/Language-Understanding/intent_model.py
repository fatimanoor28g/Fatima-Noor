
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

training_texts = [
    "hello", "hi there", "good morning", "how are you",
    "I want to book an appointment", "reserve a meeting",
    "make a booking", "schedule an appointment",
    "cancel my booking", "remove my appointment",
    "I want to cancel", "delete my reservation",
    "I need technical help", "I have a problem",
    "please help me", "I need customer support",
    "goodbye", "bye", "see you later",
    "what is artificial intelligence",
    "tell me about Python", "explain machine learning"
]

training_labels = [
    "Greeting", "Greeting", "Greeting", "Greeting",
    "Booking", "Booking", "Booking", "Booking",
    "Cancellation", "Cancellation", "Cancellation", "Cancellation",
    "Support", "Support", "Support", "Support",
    "Farewell", "Farewell", "Farewell",
    "General Query", "General Query", "General Query"
]

vectorizer = TfidfVectorizer(ngram_range=(1, 2))
X = vectorizer.fit_transform(training_texts)

model = LogisticRegression(max_iter=1000)
model.fit(X, training_labels)


def classify_intent(text):
    features = vectorizer.transform([text])
    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]
    confidence = max(probabilities)

    return prediction, confidence


if __name__ == "__main__":
    print("LANGUAGE UNDERSTANDING MODEL")
    print("Type 'exit' to stop.")

    while True:
        text = input("\nEnter your message: ")

        if text.lower().strip() == "exit":
            break

        intent, confidence = classify_intent(text)

        print("Predicted Intent:", intent)
        print("Confidence:", round(confidence * 100, 2), "%")
