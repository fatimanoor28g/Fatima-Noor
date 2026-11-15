
import torch
import torch.nn as nn
import torch.nn.functional as F

# =====================================
# 1. MODEL SETTINGS
# =====================================

VOCAB_SIZE = 500
CONTEXT_LENGTH = 10
EMBEDDING_SIZE = 64
ATTENTION_HEADS = 4
DECODER_LAYERS = 2

print("Vocabulary size:", VOCAB_SIZE)
print("Context length:", CONTEXT_LENGTH)
print("Embedding size:", EMBEDDING_SIZE)
print("Attention heads:", ATTENTION_HEADS)
print("Decoder layers:", DECODER_LAYERS)


# =====================================
# 2. TOKEN AND POSITION EMBEDDINGS
# =====================================

class TokenAndPositionEmbedding(nn.Module):
    def __init__(self):
        super().__init__()

        self.token_embedding = nn.Embedding(
            VOCAB_SIZE, EMBEDDING_SIZE
        )

        self.position_embedding = nn.Embedding(
            CONTEXT_LENGTH, EMBEDDING_SIZE
        )

    def forward(self, input_ids):
        batch_size, sequence_length = input_ids.shape

        positions = torch.arange(
            sequence_length, device=input_ids.device
        )

        token_vectors = self.token_embedding(input_ids)
        position_vectors = self.position_embedding(positions)

        return token_vectors + position_vectors


# =====================================
# 3. CAUSAL SELF-ATTENTION
# =====================================

class CausalSelfAttention(nn.Module):
    def __init__(self):
        super().__init__()

        self.attention = nn.MultiheadAttention(
            embed_dim=EMBEDDING_SIZE,
            num_heads=ATTENTION_HEADS,
            batch_first=True
        )

    def forward(self, x):
        sequence_length = x.size(1)

        # Future tokens ko dekhne se rokne ke liye mask
        mask = torch.triu(
            torch.ones(
                sequence_length,
                sequence_length,
                device=x.device,
                dtype=torch.bool
            ),
            diagonal=1
        )

        output, attention_weights = self.attention(
            x, x, x,
            attn_mask=mask,
            need_weights=False
        )

        return output

# =====================================
# 4. FEED-FORWARD NETWORK
# =====================================

class FeedForward(nn.Module):
    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(EMBEDDING_SIZE, EMBEDDING_SIZE * 4),
            nn.ReLU(),
            nn.Linear(EMBEDDING_SIZE * 4, EMBEDDING_SIZE)
        )

    def forward(self, x):
        return self.network(x)


# =====================================
# 5. TRANSFORMER DECODER BLOCK
# =====================================

class DecoderBlock(nn.Module):
    def __init__(self):
        super().__init__()

        self.attention = CausalSelfAttention()
        self.feed_forward = FeedForward()

        self.norm1 = nn.LayerNorm(EMBEDDING_SIZE)
        self.norm2 = nn.LayerNorm(EMBEDDING_SIZE)

    def forward(self, x):
        # Self-attention + residual connection
        x = self.norm1(x + self.attention(x))

        # Feed-forward + residual connection
        x = self.norm2(x + self.feed_forward(x))

        return x


# =====================================
# 6. COMPLETE TINY LANGUAGE MODEL
# =====================================

class TinyLanguageModel(nn.Module):
    def __init__(self):
        super().__init__()

        self.embedding = TokenAndPositionEmbedding()

        self.decoder_blocks = nn.Sequential(
            DecoderBlock(),
            DecoderBlock()
        )

        self.final_norm = nn.LayerNorm(EMBEDDING_SIZE)
        self.output_layer = nn.Linear(
            EMBEDDING_SIZE, VOCAB_SIZE
        )

    def forward(self, input_ids):
        x = self.embedding(input_ids)
        x = self.decoder_blocks(x)
        x = self.final_norm(x)
        logits = self.output_layer(x)

        return logits


# =====================================
# 7. TEST THE MODEL
# =====================================

if __name__ == "__main__":
    model = TinyLanguageModel()

    # 1 example, containing 10 token IDs
    sample_input = torch.randint(
        0, VOCAB_SIZE, (1, CONTEXT_LENGTH)
    )

    output = model(sample_input)

    print("Input shape:", sample_input.shape)
    print("Output shape:", output.shape)
    print("Model parameters:", sum(
        p.numel() for p in model.parameters()
    ))
