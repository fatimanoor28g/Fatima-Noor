import numpy as np

# Sample word embeddings
word_embeddings = {
    "king": np.array([0.8, 0.6, 0.2]),
    "queen": np.array([0.7, 0.8, 0.3]),
    "man": np.array([0.9, 0.4, 0.1]),
    "woman": np.array([0.6, 0.7, 0.2]),
    "apple": np.array([0.1, 0.2, 0.9])
}

# Display embeddings
for word, vector in word_embeddings.items():
    print(f"{word}: {vector}")


# Calculate cosine similarity
def cosine_similarity(word1, word2):
    vector1 = word_embeddings[word1]
    vector2 = word_embeddings[word2]

    similarity = np.dot(vector1, vector2) / (
        np.linalg.norm(vector1) * np.linalg.norm(vector2)
    )

    return similarity


print("\nWord Similarity:")

print(
    "King and Queen:",
    cosine_similarity("king", "queen")
)

print(
    "King and Apple:",
    cosine_similarity("king", "apple")
)