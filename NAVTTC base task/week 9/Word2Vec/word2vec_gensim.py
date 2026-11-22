from gensim.models import Word2Vec

# Training sentences
sentences = [
    ["the", "cat", "sits", "on", "the", "mat"],
    ["the", "dog", "sits", "on", "the", "rug"],
    ["the", "cat", "likes", "milk"],
    ["the", "dog", "likes", "meat"],
    ["cats", "and", "dogs", "are", "animals"],
    ["animals", "need", "food", "and", "water"]
]

# Train Word2Vec model
model = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=2,
    min_count=1,
    workers=1,
    sg=1,
    epochs=200,
    seed=42
)

# Display vocabulary
print("Vocabulary:")
print(model.wv.index_to_key)

# Display embedding
print("\nEmbedding of cat:")
print(model.wv["cat"])

# Find similar words
print("\nWords similar to cat:")

for word, score in model.wv.most_similar("cat", topn=3):
    print(word, score)

# Calculate similarity
print("\nSimilarity between cat and dog:")
print(model.wv.similarity("cat", "dog"))

# Save model
model.save("word2vec_model.model")

print("\nModel saved successfully!")