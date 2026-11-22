import numpy as np

np.random.seed(42)

# Three hidden states
hidden_states = np.array([
    [0.2, 0.5, 0.1],
    [0.8, 0.3, 0.7],
    [0.4, 0.9, 0.2],
    [0.1, 0.2, 0.6]
])

# Attention scores
scores = np.sum(hidden_states, axis=1)

# Softmax
def softmax(x):
    exp_x = np.exp(x - np.max(x))
    return exp_x / np.sum(exp_x)

attention_weights = softmax(scores)

# Weighted context vector
context_vector = np.sum(
    hidden_states * attention_weights[:, None],
    axis=0
)

print("Hidden States:")
print(hidden_states)

print("\nAttention Scores:")
print(scores)

print("\nAttention Weights:")
print(attention_weights)

print("\nContext Vector:")
print(context_vector)