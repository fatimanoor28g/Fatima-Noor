
import re
from collections import Counter


def extract_key_phrases(text):

    # Text ko lowercase words mein convert karna
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    # Common words jo important keywords nahi hain
    stop_words = {
        "the", "is", "a", "an", "and", "or",
        "in", "on", "at", "to", "of", "for",
        "with", "are", "was", "were", "this",
        "that", "it", "my", "i", "we", "you"
    }

    # Important words filter karna
    keywords = [
        word for word in words
        if word not in stop_words
    ]

    # Frequency count
    phrase_counts = Counter(keywords)

    return phrase_counts.most_common(5)


text = """
Artificial intelligence helps businesses automate tasks.
Machine learning is an important part of artificial intelligence.
Python is widely used for machine learning and data science.
"""

print("Original Text:")
print(text)

print("\nExtracted Key Phrases:")

for phrase, count in extract_key_phrases(text):
    print(f"{phrase}: {count}")
