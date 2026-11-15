
import torch
import torch.nn as nn
import torch.nn.functional as F


# Reproducible results
torch.manual_seed(42)
torch.set_printoptions(precision=4, sci_mode=False)


# ==========================================
# FUNCTION 1: Layer Normalization
# ==========================================

def layer_norm(x, epsilon=0.1):
    mean = x.mean(dim=1, keepdim=True)
    variance = ((x - mean) ** 2).mean(dim=1, keepdim=True)

    return (x - mean) / torch.sqrt(variance + epsilon)


# ==========================================
# FUNCTION 2: Softmax
# ==========================================

def softmax(x):
    return torch.softmax(x, dim=1)


# ==========================================
# FUNCTION 3: Transformer Encoder Forward Pass
# ==========================================

def encoder_forward():
    # Step 1: Input embeddings + positional encoding
    E = torch.tensor([
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 1.0]
    ])

    P = torch.tensor([
        [0.0, 0.0],
        [0.0, 1.0],
        [1.0, 0.0]
    ])

    X = E + P

    # Step 2: Q, K, V weights
    W_Q = torch.tensor([
        [0.0, 1.0],
        [1.0, 0.0]
    ])

    W_K = torch.tensor([
        [1.0, 0.0],
        [0.0, 1.0]
    ])

    W_V = torch.tensor([
        [1.0, 1.0],
        [0.0, 1.0]
    ])

    # Step 3: Query, Key, Value
    Q = X @ W_Q
    K = X @ W_K
    V = X @ W_V

    # Step 4: Attention scores
    scores = Q @ K.T

    # Step 5: Scale scores
    scaled_scores = scores / (K.shape[1] ** 0.5)

    # Step 6: Softmax
    attention_weights = softmax(scaled_scores)

    # Step 7: Attention output
    H = attention_weights @ V

    # Step 8: First residual connection
    R1 = X + H

    # Step 9: First LayerNorm
    L1 = layer_norm(R1)

    # Step 10: Feed Forward Network
    W1 = torch.eye(2)
    b1 = torch.zeros(2)

    W2 = torch.tensor([
        [1.0, 0.0],
        [0.0, 0.5]
    ])

    b2 = torch.zeros(2)

    Z = L1 @ W1 + b1
    A = F.relu(Z)
    FFN = A @ W2 + b2

    # Step 11: Second residual connection
    R2 = L1 + FFN

    # Step 12: Final LayerNorm
    Y = layer_norm(R2)

    print("\n========== FORWARD PASS ==========")
    print("Input X:\n", X)
    print("\nQuery Q:\n", Q)
    print("\nKey K:\n", K)
    print("\nValue V:\n", V)
    print("\nAttention Scores:\n", scores)
    print("\nScaled Scores:\n", scaled_scores)
    print("\nAttention Weights:\n", attention_weights)
    print("\nAttention Output H:\n", H)
    print("\nFirst LayerNorm L1:\n", L1)
    print("\nFFN Output:\n", FFN)
    print("\nFinal Encoder Output Y:\n", Y)

    return Y


# ==========================================
# FUNCTION 4: MSE Loss + Backward Pass
# ==========================================

def backward_pass():
    # Trainable FFN parameters
    W1 = nn.Parameter(torch.eye(2))
    b1 = nn.Parameter(torch.zeros(2))

    W2 = nn.Parameter(torch.tensor([
        [1.0, 0.0],
        [0.0, 0.5]
    ]))

    b2 = nn.Parameter(torch.zeros(2))

    optimizer = torch.optim.SGD(
        [W1, b1, W2, b2],
        lr=0.01
    )

    # Fixed input from the first LayerNorm in our example
    L1 = torch.tensor([
        [-0.568, 0.568],
        [-0.976, 0.976],
        [-0.549, 0.549]
    ])

    # Forward through FFN and second residual + LayerNorm
    Z = L1 @ W1 + b1
    A = F.relu(Z)
    FFN = A @ W2 + b2

    R2 = L1 + FFN
    Y = layer_norm(R2)

    # Same illustrative target as our manual derivation
    target = torch.zeros_like(Y)

    # Loss = 1/2 * sum((Y - target)^2)
    loss = 0.5 * torch.sum((Y - target) ** 2)

    print("\n========== BACKWARD PASS ==========")
    print("Target:\n", target)
    print("\nLoss before update:", loss.item())

    # Clear old gradients
    optimizer.zero_grad()

    # Calculate all gradients using chain rule
    loss.backward()

    print("\nGradient of W1:\n", W1.grad)
    print("\nGradient of b1:\n", b1.grad)
    print("\nGradient of W2:\n", W2.grad)
    print("\nGradient of b2:\n", b2.grad)

    # Update weights using gradient descent
    optimizer.step()

    print("\nUpdated W1:\n", W1.detach())
    print("\nUpdated b1:\n", b1.detach())
    print("\nUpdated W2:\n", W2.detach())
    print("\nUpdated b2:\n", b2.detach())


# ==========================================
# FUNCTION 5: Toy Classification Accuracy
# ==========================================

def calculate_accuracy(Y):
    # Tiny demonstration classifier.
    # These are illustrative labels, not real dataset labels.
    labels = torch.tensor([0, 1, 0])

    classifier = nn.Linear(2, 2)

    # Example classification logits
    logits = classifier(Y.detach())

    # Classification loss
    classification_loss = F.cross_entropy(logits, labels)

    # Predicted class for each token
    predictions = torch.argmax(logits, dim=1)

    # Accuracy
    correct = (predictions == labels).sum().item()
    accuracy = correct / len(labels) * 100

    print("\n========== TOY CLASSIFICATION ==========")
    print("Toy labels:", labels.tolist())
    print("Predictions:", predictions.tolist())
    print("Classification loss:", classification_loss.item())
    print(f"Accuracy: {correct}/{len(labels)} = {accuracy:.2f}%")
    print("Note: Randomly initialized demonstration classifier.")
    print("This accuracy is not a measure of real model performance.")


# ==========================================
# MAIN FUNCTION
# ==========================================

def main():
    Y = encoder_forward()
    backward_pass()
    calculate_accuracy(Y)


if __name__ == "__main__":
    main()
