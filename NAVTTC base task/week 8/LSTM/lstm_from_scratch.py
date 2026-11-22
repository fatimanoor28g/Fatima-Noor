
import numpy as np

np.random.seed(42)


# Activation Functions

def sigmoid(x):
    x = np.clip(x, -500, 500)
    return 1 / (1 + np.exp(-x))


def tanh(x):
    return np.tanh(x)


# LSTM From Scratch

class LSTM:

    def __init__(self, input_size, hidden_size, output_size):

        self.input_size = input_size
        self.hidden_size = hidden_size

        # Forget Gate
        self.Wf = np.random.randn(
            hidden_size, input_size + hidden_size
        ) * 0.1
        self.bf = np.zeros((hidden_size, 1))

        # Input Gate
        self.Wi = np.random.randn(
            hidden_size, input_size + hidden_size
        ) * 0.1
        self.bi = np.zeros((hidden_size, 1))

        # Candidate Cell State
        self.Wc = np.random.randn(
            hidden_size, input_size + hidden_size
        ) * 0.1
        self.bc = np.zeros((hidden_size, 1))

        # Output Gate
        self.Wo = np.random.randn(
            hidden_size, input_size + hidden_size
        ) * 0.1
        self.bo = np.zeros((hidden_size, 1))

        # Final Output
        self.Wy = np.random.randn(
            output_size, hidden_size
        ) * 0.1
        self.by = np.zeros((output_size, 1))

    def forward(self, inputs):

        h = np.zeros((self.hidden_size, 1))
        c = np.zeros((self.hidden_size, 1))

        self.cache = []

        for x in inputs:

            x = x.reshape(self.input_size, 1)

            combined = np.vstack((h, x))

            # Forget Gate
            f = sigmoid(np.dot(self.Wf, combined) + self.bf)

            # Input Gate
            i = sigmoid(np.dot(self.Wi, combined) + self.bi)

            # Candidate Cell State
            c_candidate = tanh(
                np.dot(self.Wc, combined) + self.bc
            )

            # Update Cell State
            c = f * c + i * c_candidate

            # Output Gate
            o = sigmoid(np.dot(self.Wo, combined) + self.bo)

            # Hidden State
            h = o * tanh(c)

            self.cache.append({
                "forget_gate": f,
                "input_gate": i,
                "candidate": c_candidate,
                "cell_state": c.copy(),
                "output_gate": o,
                "hidden_state": h.copy()
            })

        # Final Prediction
        y = np.dot(self.Wy, h) + self.by

        return y


# =====================================
# TEST LSTM
# =====================================

model = LSTM(
    input_size=1,
    hidden_size=8,
    output_size=1
)

sequence = [
    np.array([0.1]),
    np.array([0.2]),
    np.array([0.3]),
    np.array([0.4])
]

prediction = model.forward(sequence)

print("LSTM FROM SCRATCH")
print("-------------------------")

print("Input Sequence:", [0.1, 0.2, 0.3, 0.4])

print("\nForget Gate:")
print(model.cache[-1]["forget_gate"].flatten())

print("\nInput Gate:")
print(model.cache[-1]["input_gate"].flatten())

print("\nCell State:")
print(model.cache[-1]["cell_state"].flatten())

print("\nOutput Gate:")
print(model.cache[-1]["output_gate"].flatten())

print("\nFinal Prediction:")
print(prediction.flatten())

print("\nLSTM From Scratch Completed!")
