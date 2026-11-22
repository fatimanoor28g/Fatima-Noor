from gensim.models import Word2Vec
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# Load model
model = Word2Vec.load(
    "../Word2Vec/word2vec_cbow.model"
)

words = model.wv.index_to_key

# Get embeddings
vectors = [
    model.wv[word]
    for word in words
]

# Reduce dimensions from 50 to 2
pca = PCA(n_components=2)
result = pca.fit_transform(vectors)

# Plot
plt.figure(figsize=(10, 7))

for i, word in enumerate(words):
    x, y = result[i]
    plt.scatter(x, y)
    plt.annotate(word, (x, y))

plt.title("Word Embeddings Visualization using PCA")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.grid()
plt.show()