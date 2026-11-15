
import numpy as np


# Activation functions
def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def tanh(x):
    return np.tanh(x)


# LSTM forward pass function
def lstm_forward(x, h_prev, c_prev):

    # Weights
    Wf = np.array([[0.5, 0, 0.5, 0],
                   [0, 0.5, 0, 0.5]])

    Wi = np.array([[0.4, 0, 0.6, 0],
                   [0, 0.4, 0, 0.6]])

    Wg = np.array([[0.3, 0, 0.5, 0],
                   [0, 0.3, 0, 0.5]])

    Wo = np.array([[0.4, 0, 0.7, 0],
                   [0, 0.4, 0, 0.7]])

    # Step 1: Combine hidden state and input
    q = np.concatenate((h_prev, x))

    print("\nCombined vector q:")
    print(q)

    # Step 2: Forget gate
    f = sigmoid(Wf @ q)
    print("\nForget gate f:")
    print(f)

    # Step 3: Input gate
    i = sigmoid(Wi @ q)
    print("\nInput gate i:")
    print(i)

    # Step 4: Candidate information
    g = tanh(Wg @ q)
    print("\nCandidate g:")
    print(g)

    # Step 5: Update cell state
    c = f * c_prev + i * g
    print("\nCell state c:")
    print(c)

    # Step 6: Output gate
    o = sigmoid(Wo @ q)
    print("\nOutput gate o:")
    print(o)

    # Step 7: Calculate hidden state
    h = o * tanh(c)
    print("\nHidden state h:")
    print(h)

    return h, c


# Main function
def main():

    # Initial states
    h = np.array([0.0, 0.0])
    c = np.array([0.0, 0.0])

    # Word embeddings
    x_I = np.array([1.0, 0.0])
    x_love = np.array([0.0, 1.0])

    # Time Step 1: I
    print("========== TIME STEP 1: I ==========")
    h, c = lstm_forward(x_I, h, c)

    # Time Step 2: love
    print("\n========== TIME STEP 2: love ==========")
    h, c = lstm_forward(x_love, h, c)

    # Output layer
    print("\n========== OUTPUT LAYER ==========")

    vocabulary = [
        "I", "love", "AI", "and",
        "learning", "is", "useful"
    ]

    Wy = np.array([
        [0.1, 0.1],
        [0.2, 0.1],
        [1.0, 1.2],
        [0.3, 0.2],
        [0.5, 0.4],
        [0.1, 0.3],
        [0.4, 0.5]
    ])

    # Raw scores
    z = Wy @ h

    print("\nRaw scores:")
    for word, score in zip(vocabulary, z):
        print(f"{word}: {score:.6f}")

    # Softmax
    exp_scores = np.exp(z)
    probabilities = exp_scores / np.sum(exp_scores)

    print("\nSoftmax probabilities:")
    for word, probability in zip(vocabulary, probabilities):
        print(f"{word}: {probability * 100:.2f}%")

    # Prediction
    predicted_index = np.argmax(probabilities)
    predicted_word = vocabulary[predicted_index]

    print("\nNext word prediction:", predicted_word)


if __name__ == "__main__":
    main()
