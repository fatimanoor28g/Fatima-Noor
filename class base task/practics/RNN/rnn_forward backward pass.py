
import numpy as np

# Step 1: Vocabulary and embeddings
vocabulary = [
    "I", "love", "AI", "and", "machine",
    "learning", "is", "very", "useful", "today"
]

embeddings = {
    "I": [1.0, 0.0],
    "love": [0.0, 1.0],
    "AI": [1.0, 1.0],
    "and": [0.5, 0.0],
    "machine": [0.5, 1.0],
    "learning": [1.0, 0.5],
    "is": [0.0, 0.5],
    "very": [0.2, 0.8],
    "useful": [0.8, 0.2],
    "today": [0.3, 0.7]
}

# Step 2: RNN weights
Wx = np.array([[0.4, 0.2],
               [0.1, 0.5]])

Wh = np.array([[0.3, 0.1],
               [0.2, 0.4]])

b = np.array([0.0, 0.0])

# Step 3: Output weights
Wy = np.array([
    [0.1, 0.2],
    [0.2, 0.1],
    [0.4, 0.5],
    [0.9, 0.8],
    [0.3, 0.2],
    [0.5, 0.4],
    [0.1, 0.3],
    [0.2, 0.4],
    [0.4, 0.3],
    [0.3, 0.5]
])

by = np.zeros(10)


# Function 1: Calculate hidden state
def rnn_step(x, h):
    return np.tanh(Wx @ x + Wh @ h + b)


# Function 2: Calculate Softmax
def softmax(scores):
    exp_scores = np.exp(scores - np.max(scores))
    return exp_scores / np.sum(exp_scores)


# Function 3: Complete forward pass
def forward_pass(words):
    h = np.array([0.0, 0.0])

    for word in words:
        x = np.array(embeddings[word])
        h = rnn_step(x, h)
        print(f"Hidden state after {word}: {h}")

    scores = Wy @ h + by
    probabilities = softmax(scores)

    print("\nOutput Scores and Probabilities:")

    for word, score, prob in zip(
        vocabulary, scores, probabilities
    ):
        print(f"{word}: Score={score:.4f}, "
              f"Probability={prob * 100:.2f}%")

    predicted_word = vocabulary[np.argmax(probabilities)]

    print("\nPredicted next word:", predicted_word)
    print("Actual target word: and")
    print("Correct prediction:",
          predicted_word == "and")


# Run the model
forward_pass(["I", "love", "AI"])