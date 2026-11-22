import numpy as np

np.random.seed(42)

sequence = np.array([
    [0.2, 0.5],
    [0.4, 0.7],
    [0.6, 0.9],
    [0.8, 0.3]
])

input_size = 2
hidden_size = 3

# Forward weights
Wf = np.random.randn(input_size, hidden_size) * 0.1
Uf = np.random.randn(hidden_size, hidden_size) * 0.1

# Backward weights
Wb = np.random.randn(input_size, hidden_size) * 0.1
Ub = np.random.randn(hidden_size, hidden_size) * 0.1

bf = np.zeros(hidden_size)
bb = np.zeros(hidden_size)

# Forward pass
forward_states = []
h = np.zeros(hidden_size)

for x in sequence:
    h = np.tanh(x @ Wf + h @ Uf + bf)
    forward_states.append(h.copy())

# Backward pass
backward_states = []
h = np.zeros(hidden_size)

for x in reversed(sequence):
    h = np.tanh(x @ Wb + h @ Ub + bb)
    backward_states.append(h.copy())

backward_states.reverse()

# Combine both directions
outputs = np.concatenate(
    [forward_states, backward_states],
    axis=1
)

print("Input Sequence:")
print(sequence)

print("\nBidirectional RNN Output:")
print(outputs)

print("\nOutput Shape:", outputs.shape)