from gensim.models import Word2Vec

sentences = [
    ["the", "cat", "sits", "on", "the", "mat"],
    ["the", "dog", "sits", "on", "the", "rug"],
    ["the", "cat", "likes", "milk"],
    ["the", "dog", "likes", "meat"],
    ["cats", "and", "dogs", "are", "animals"],
    ["animals", "need", "food", "and", "water"],
    ["cats", "need", "food"],
    ["dogs", "need", "water"]
]

# CBOW model
model = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=2,
    min_count=1,
    workers=1,
    sg=0,
    epochs=300,
    seed=42
)

print("Vocabulary:")
print(model.wv.index_to_key)

print("\nEmbedding of dog:")
print(model.wv["dog"])

print("\nWords similar to dog:")

for word, score in model.wv.most_similar("dog", topn=3):
    print(word, score)

print("\nSimilarity between cat and dog:")
print(model.wv.similarity("cat", "dog"))

model.save("word2vec_cbow.model")

print("\nCBOW model saved successfully!")