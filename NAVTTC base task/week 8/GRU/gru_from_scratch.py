
import numpy as np

np.random.seed(42)


def sigmoid(x):
    x = np.clip(x, -500, 500)
    return 1 / (1 + np.exp(-x))


def tanh(x):
    return np.tanh(x)


class GRU:

    def __init__(self, input_size, hidden_size, output_size):

        self.input_size = input_size
        self.hidden_size = hidden_size

        combined_size = input_size + hidden_size

        # Update Gate
        self.Wz = np.random.randn(hidden_size, combined_size) * 0.1
        self.bz = np.zeros((hidden_size, 1))

        # Reset Gate
        self.Wr = np.random.randn(hidden_size, combined_size) * 0.1
        self.br = np.zeros((hidden_size, 1))

        # Candidate Hidden State
        self.Wh = np.random.randn(hidden_size, combined_size) * 0.1
        self.bh = np.zeros((hidden_size, 1))

        # Output Layer
        self.Wy = np.random.randn(output_size, hidden_size) * 0.1
        self.by = np.zeros((output_size, 1))

        self.cache = []

    def forward(self, inputs):

        h = np.zeros((self.hidden_size, 1))
        self.cache = []

        for x in inputs:

            x = x.reshape(self.input_size, 1)

            combined = np.vstack((h, x))

            # Update Gate
            z = sigmoid(np.dot(self.Wz, combined) + self.bz)

            # Reset Gate
            r = sigmoid(np.dot(self.Wr, combined) + self.br)

            # Candidate Hidden State
            reset_combined = np.vstack((r * h, x))

            h_candidate = tanh(
                np.dot(self.Wh, reset_combined) + self.bh
            )

            # New Hidden State
            h = (1 - z) * h + z * h_candidate

            self.cache.append({
                "update_gate": z,
                "reset_gate": r,
                "candidate": h_candidate,
                "hidden_state": h.copy()
            })

        return np.dot(self.Wy, h) + self.by


# Test GRU

model = GRU(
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

print("GRU FROM SCRATCH")
print("-------------------------")

print("Input Sequence:", [0.1, 0.2, 0.3, 0.4])

print("\nUpdate Gate:")
print(model.cache[-1]["update_gate"].flatten())

print("\nReset Gate:")
print(model.cache[-1]["reset_gate"].flatten())

print("\nCandidate Hidden State:")
print(model.cache[-1]["candidate"].flatten())

print("\nFinal Hidden State:")
print(model.cache[-1]["hidden_state"].flatten())

print("\nFinal Prediction:")
print(prediction.flatten())

print("\nGRU From Scratch Completed!")
