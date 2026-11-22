import torch
import torch.nn as nn

torch.manual_seed(42)

# Input: batch, sequence length, embedding size
X = torch.randn(1, 5, 16)

# Multi-head self-attention
attention = nn.MultiheadAttention(
    embed_dim=16,
    num_heads=4,
    batch_first=True
)

# Query, Key and Value are the same input
output, weights = attention(
    X, X, X,
    need_weights=True
)

print("Input Shape:", X.shape)

print("\nAttention Output Shape:", output.shape)

print("\nAttention Weights:")
print(weights)

print("\nSelf-Attention Output:")
print(output)