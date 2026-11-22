import numpy as np

sentences = [
    "the cat sits on the mat",
    "the dog sits on the rug",
    "the cat likes milk",
    "the dog likes meat"
]

# Vocabulary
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
window_size = 2

# Generate Skip-Gram training pairs
training_data = []

for sentence in sentences:
    tokens = sentence.split()

    for i, target in enumerate(tokens):
        for j in range(
            max(0, i - window_size),
            min(len(tokens), i + window_size + 1)
        ):
            if i != j:
                training_data.append((
                    word_to_index[target],
                    word_to_index[tokens[j]]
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

    for target, context in training_data:

        # Target embedding
        hidden = W1[target]

        # Predict context word
        output = np.dot(hidden, W2)
        probabilities = softmax(output)

        # Loss
        loss = -np.log(probabilities[context] + 1e-10)
        total_loss += loss

        # Backpropagation
        error = probabilities.copy()
        error[context] -= 1

        dW2 = np.outer(hidden, error)
        dhidden = np.dot(W2, error)

        # Update weights
        W2 -= learning_rate * dW2
        W1[target] -= learning_rate * dhidden

    if (epoch + 1) % 100 == 0:
        print(
            f"Epoch {epoch+1}, Loss: "
            f"{total_loss / len(training_data):.4f}"
        )

# Test
target_word = "sits"
target_index = word_to_index[target_word]

hidden = W1[target_index]
output = np.dot(hidden, W2)
probabilities = softmax(output)

print("\nTarget Word:", target_word)
print("Predicted Context Words:")

top_indices = np.argsort(probabilities)[::-1]

for index in top_indices:
    if index != target_index:
        print(
            index_to_word[index],
            round(probabilities[index], 4)
        )