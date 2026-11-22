import numpy as np
from collections import Counter

text = "the cat sits on the mat the cat likes milk"

words = text.split()

# Create vocabulary
vocabulary = sorted(set(words))

word_to_index = {
    word: index
    for index, word in enumerate(vocabulary)
}

print("Vocabulary:", vocabulary)
print("\nWord to Index:", word_to_index)

# Word frequencies
word_counts = Counter(words)

print("\nWord Frequencies:")
for word, count in word_counts.items():
    print(word, ":", count)

# Generate sample embedding vectors
embedding_size = 5

np.random.seed(42)

embeddings = np.random.rand(
    len(vocabulary),
    embedding_size
)

print("\nWord Embeddings:")

for word, index in word_to_index.items():
    print(word, ":", embeddings[index])