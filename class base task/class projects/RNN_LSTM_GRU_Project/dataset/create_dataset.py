
from pathlib import Path
import random

SEED = 42
random.seed(SEED)

subjects = [
    "students", "teachers", "researchers", "scientists",
    "engineers", "programmers", "computers", "models",
    "networks", "systems"
]

verbs = [
    "learn", "study", "analyze", "process", "predict",
    "explain", "understand", "use", "improve", "compare"
]

topics = [
    ("language", "patterns"),
    ("neural", "networks"),
    ("machine", "learning"),
    ("useful", "information"),
    ("computer", "science"),
    ("training", "examples"),
    ("digital", "systems"),
    ("data", "patterns"),
    ("prediction", "results"),
    ("research", "methods")
]

phrases = [
    ("daily", "practice", "careful", "reading"),
    ("regular", "training", "clear", "thinking"),
    ("active", "learning", "good", "planning"),
    ("focused", "study", "proper", "testing"),
    ("consistent", "practice", "logical", "reasoning"),
    ("basic", "research", "useful", "analysis"),
    ("careful", "testing", "accurate", "measurement"),
    ("guided", "learning", "independent", "thinking"),
    ("frequent", "practice", "effective", "revision"),
    ("group", "projects", "shared", "discussion")
]

sentences = []

for _ in range(500):
    subject = random.choice(subjects)
    verb = random.choice(verbs)
    topic1, topic2 = random.choice(topics)
    phrase1, noun1, phrase2, noun2 = random.choice(phrases)

    sentence = (
        f"{subject} {verb} {topic1} {topic2} "
        f"through {phrase1} {noun1} and {phrase2} {noun2}"
    )

    sentences.append(sentence)

# Verify the dataset before saving.
assert len(sentences) == 500
assert all(len(sentence.split()) == 10 for sentence in sentences)

all_words = [
    word
    for sentence in sentences
    for word in sentence.lower().split()
]

assert len(all_words) == 5000

output_path = Path(__file__).resolve().parent / "text_data.txt"
output_path.write_text(
    "\n".join(sentences) + "\n",
    encoding="utf-8"
)

print("\nDataset created successfully!")
print("Total sentences:", len(sentences))
print("Total word occurrences:", len(all_words))
print("Unique words:", len(set(all_words)))
print("Words per sentence: 10")
print("Saved to:", output_path)
