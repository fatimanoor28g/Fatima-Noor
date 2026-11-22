from gensim.models import Word2Vec

# Load trained model
model = Word2Vec.load(
    "../Word2Vec/word2vec_cbow.model"
)

# Test words
word1 = "cat"
word2 = "dog"

print("Word 1:", word1)
print("Word 2:", word2)

# Similarity
similarity = model.wv.similarity(word1, word2)

print("\nSimilarity Score:", similarity)

# Most similar words
print("\nWords similar to cat:")

for word, score in model.wv.most_similar(
    word1,
    topn=5
):
    print(word, ":", round(score, 4))

# Check vocabulary
print("\nVocabulary size:", len(model.wv))

# Check word vector
print("\nVector size:", model.wv.vector_size)