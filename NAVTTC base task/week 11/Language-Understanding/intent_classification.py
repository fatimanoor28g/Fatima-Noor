
import re


def contains_keyword(text, keywords):

    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    return any(keyword in words for keyword in keywords)


def identify_intent(text):

    text = text.lower().strip()

    # Cancellation ko booking se pehle check karna hai
    if contains_keyword(text, ["cancel", "remove"]):
        return "Cancellation"

    elif contains_keyword(text, ["hello", "hi", "hey"]):
        return "Greeting"

    elif contains_keyword(text, ["price", "cost", "fee", "salary"]):
        return "Price Inquiry"

    elif contains_keyword(text, ["book", "reserve", "appointment"]):
        return "Booking"

    elif contains_keyword(text, ["help", "support", "problem", "issue", "technical"]):
        return "Support"

    elif contains_keyword(text, ["bye", "goodbye"]):
        return "Farewell"

    else:
        return "General Query"


sentences = [
    "Hello, how are you?",
    "What is the price?",
    "I want to book an appointment.",
    "Please cancel my booking.",
    "I need technical support.",
    "Tell me about artificial intelligence.",
    "Machine learning is difficult.",
    "Python is a great language.",
    "Goodbye, see you later."
]


for sentence in sentences:

    intent = identify_intent(sentence)

    print("\nUser:", sentence)
    print("Detected Intent:", intent)
