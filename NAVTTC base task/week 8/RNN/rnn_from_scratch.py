
import numpy as np

class SimpleRNN:
    def __init__(self, input_size, hidden_size, output_size, learning_rate=0.01):
        np.random.seed(42)

        self.hidden_size = hidden_size
        self.learning_rate = learning_rate

        self.Wxh = np.random.randn(hidden_size, input_size) * 0.1
        self.Whh = np.random.randn(hidden_size, hidden_size) * 0.1
        self.Why = np.random.randn(output_size, hidden_size) * 0.1

        self.bh = np.zeros((hidden_size, 1))
        self.by = np.zeros((output_size, 1))

    def forward(self, inputs):
        self.inputs = inputs
        self.hidden_states = {-1: np.zeros((self.hidden_size, 1))}

        for t, x in enumerate(inputs):
            x = x.reshape(-1, 1)

            h = np.tanh(
                self.Wxh @ x
                + self.Whh @ self.hidden_states[t - 1]
                + self.bh
            )

            self.hidden_states[t] = h

        self.output = self.Why @ self.hidden_states[len(inputs) - 1] + self.by

        return self.output

    def train_step(self, inputs, target):
        prediction = self.forward(inputs)
        target = target.reshape(-1, 1)

        loss = np.mean((prediction - target) ** 2)

        # Output layer gradients
        dy = 2 * (prediction - target) / target.size

        dWhy = dy @ self.hidden_states[len(inputs) - 1].T
        dby = dy

        dh = self.Why.T @ dy

        dWxh = np.zeros_like(self.Wxh)
        dWhh = np.zeros_like(self.Whh)
        dbh = np.zeros_like(self.bh)

        # Backpropagation Through Time
        for t in reversed(range(len(inputs))):
            h = self.hidden_states[t]
            h_prev = self.hidden_states[t - 1]

            dtanh = dh * (1 - h ** 2)

            dWxh += dtanh @ inputs[t].reshape(1, -1)
            dWhh += dtanh @ h_prev.T
            dbh += dtanh

            dh = self.Whh.T @ dtanh

        # Gradient clipping
        gradients = [dWxh, dWhh, dWhy, dbh, dby]

        for grad in gradients:
            np.clip(grad, -1, 1, out=grad)

        # Update weights
        self.Wxh -= self.learning_rate * dWxh
        self.Whh -= self.learning_rate * dWhh
        self.Why -= self.learning_rate * dWhy

        self.bh -= self.learning_rate * dbh
        self.by -= self.learning_rate * dby

        return loss

# Example: Sequence prediction
X = [
    np.array([0.1]),
    np.array([0.2]),
    np.array([0.3])
]

target = np.array([0.4])

model = SimpleRNN(
    input_size=1,
    hidden_size=8,
    output_size=1,
    learning_rate=0.01
)

# Training
epochs = 500

for epoch in range(epochs):
    loss = model.train_step(X, target)

    if (epoch + 1) % 50 == 0:
        print(f"Epoch {epoch + 1}, Loss: {loss:.6f}")

# Testing
prediction = model.forward(X)

print("\nActual Target:", target)
print("Predicted Output:", prediction.flatten())
