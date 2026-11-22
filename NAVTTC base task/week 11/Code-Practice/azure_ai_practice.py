def detect_intent(text):

    text = text.lower()

    if "hello" in text or "hi" in text:
        return "Greeting"

    elif "price" in text:
        return "Price Inquiry"

    elif "help" in text:
        return "Support"

    elif "book" in text:
        return "Booking"

    return "General Query"


def analyze_sentiment(text):

    text = text.lower()

    positive_words = ["good", "great", "excellent", "happy", "enjoyed"]
    negative_words = ["bad", "poor", "confusing", "sad", "difficult"]

    positive = sum(word in text for word in positive_words)
    negative = sum(word in text for word in negative_words)

    if positive > negative:
        return "Positive"

    elif negative > positive:
        return "Negative"

    return "Neutral"


knowledge_base = {
    "python": "Python is a programming language.",
    "machine learning": "Machine learning learns patterns from data.",
    "computer vision": "Computer vision analyzes images."
}


def answer_question(question):

    question = question.lower()

    for keyword, answer in knowledge_base.items():

        if keyword in question:
            return answer

    return "No answer found."


# Test application
user_messages = [
    "Hello, I need help.",
    "Python is a great language.",
    "Machine learning is difficult.",
    "Tell me about computer vision."
]

for message in user_messages:

    print("\nUser Message:", message)

    print("Intent:", detect_intent(message))

    print("Sentiment:", analyze_sentiment(message))

    print("Answer:", answer_question(message))