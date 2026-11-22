
import re


def detect_language(text):

    text = text.lower()

    urdu_pattern = re.compile(r"[\u0600-\u06FF]")

    if urdu_pattern.search(text):
        return "Urdu"

    elif any(word in text.split() for word in [
        "hello", "the", "is", "are", "what",
        "how", "python", "language"
    ]):
        return "English"

    else:
        return "Language could not be identified"


sentences = [
    "Hello, how are you?",
    "Python is a programming language.",
    "Artificial intelligence is interesting.",
    "السلام علیکم، آپ کیسے ہیں؟",
    "پاکستان ایک خوبصورت ملک ہے۔"
]

for sentence in sentences:

    language = detect_language(sentence)

    print("\nText:", sentence)
    print("Detected Language:", language)
