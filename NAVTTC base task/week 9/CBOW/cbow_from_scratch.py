import numpy as np

# Training data
sentences = [
    "the cat sits on the mat",
    "the dog sits on the rug",
    "the cat likes milk",
    "the dog likes meat"
]

# Create vocabulary
words = " ".join(sentences).split()
vocabulary = sorted(set(words))

word_to_index = {
    word: i for i, word in enumerate(vocabulary)
}

index_to_word = {
    i: word for word, i in word_to_index.items()
}

vocab_size = len(vocabulary)
embedding_size = 10

# Generate CBOW training data
window_size = 2
training_data = []

for sentence in sentences:
    tokens = sentence.split()

    for i in range(window_size, len(tokens) - window_size):
        context = (
            tokens[i-window_size:i]
            + tokens[i+1:i+window_size+1]
        )

        target = tokens[i]

        training_data.append((
            [word_to_index[w] for w in context],
            word_to_index[target]
        ))

# Initialize weights
np.random.seed(42)

W1 = np.random.randn(vocab_size, embedding_size) * 0.01
W2 = np.random.randn(embedding_size, vocab_size) * 0.01

learning_rate = 0.05
epochs = 500

def softmax(x):
    exp_x = np.exp(x - np.max(x))
    return exp_x / np.sum(exp_x)

# Training
for epoch in range(epochs):
    total_loss = 0

    for context, target in training_data:

        # Average context embeddings
        hidden = np.mean(W1[context], axis=0)

        # Prediction
        output = np.dot(hidden, W2)
        probabilities = softmax(output)

        # Cross entropy loss
        loss = -np.log(probabilities[target] + 1e-10)
        total_loss += loss

        # Backpropagation
        error = probabilities.copy()
        error[target] -= 1

        dW2 = np.outer(hidden, error)
        dhidden = np.dot(W2, error)

        # Update weights
        W2 -= learning_rate * dW2

        for index in context:
            W1[index] -= learning_rate * dhidden / len(context)

    if (epoch + 1) % 100 == 0:
        print(
            f"Epoch {epoch+1}, Loss: "
            f"{total_loss / len(training_data):.4f}"
        )

# Test prediction
test_context = ["the", "cat", "on", "the"]

context_indices = [
    word_to_index[word] for word in test_context
]

hidden = np.mean(W1[context_indices], axis=0)
output = np.dot(hidden, W2)
probabilities = softmax(output)

predicted_index = np.argmax(probabilities)

print("\nContext:", test_context)
print("Predicted Word:", index_to_word[predicted_index])