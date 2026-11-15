
import torch
from model import TinyLanguageModel, VOCAB_SIZE
from pathlib import Path
from tokenizers import Tokenizer
from torch.utils.data import Dataset, DataLoader
from torch.optim import AdamW


# =====================================
# 1. SETTINGS
# =====================================

PROJECT_DIR = Path(__file__).parent
DATA_FILE = PROJECT_DIR / "data" / "corpus.txt"
TOKENIZER_FILE = PROJECT_DIR / "tokenizer.json"

CONTEXT_LENGTH = 10

# CPU par training
device = torch.device("cpu")

# =====================================
# 2. LOAD TOKENIZER AND CORPUS
# =====================================

tokenizer = Tokenizer.from_file(str(TOKENIZER_FILE))

text = DATA_FILE.read_text(encoding="utf-8")

encoded = tokenizer.encode(text)
token_ids = encoded.ids

# Token IDs ko PyTorch tensor mein convert karo
data = torch.tensor(token_ids, dtype=torch.long)

print("Device:", device)
print("Total tokens:", len(token_ids))
print("Data tensor shape:", data.shape)
print("First 15 token IDs:", token_ids[:15])


# =====================================
# 3. CREATE NEXT-TOKEN EXAMPLES
# =====================================

inputs = data[:-CONTEXT_LENGTH]
targets = data[CONTEXT_LENGTH:]

print("\nTotal possible training examples:", len(inputs))

# Pehli training example check karo
x = data[:CONTEXT_LENGTH]
y = data[CONTEXT_LENGTH]

print("First input IDs:", x.tolist())
print("First target ID:", y.item())
print("Input length:", len(x))


# =====================================
# 4. CREATE SLIDING-WINDOW DATASET
# =====================================

from torch.utils.data import Dataset, DataLoader

class NextTokenDataset(Dataset):
    def __init__(self, token_ids, context_length):
        self.token_ids = token_ids
        self.context_length = context_length

    def __len__(self):
        return len(self.token_ids) - self.context_length

    def __getitem__(self, index):
        x = self.token_ids[
            index:index + self.context_length
        ]

        y = self.token_ids[
            index + 1:index + self.context_length + 1
        ]

        return x, y



# Split data: 90% training, 10% testing
split_index = int(len(data) * 0.90)

train_data = data[:split_index]
test_data = data[split_index:]

# Create separate datasets
dataset = NextTokenDataset(train_data, CONTEXT_LENGTH)
test_dataset = NextTokenDataset(test_data, CONTEXT_LENGTH)

# Create data loaders
BATCH_SIZE = 32

dataloader = DataLoader(
    dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

test_dataloader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)

print("\nTraining dataset size:", len(dataset))
print("Testing dataset size:", len(test_dataset))

batch_x, batch_y = next(iter(dataloader))

print("Batch input shape:", batch_x.shape)
print("Batch target shape:", batch_y.shape)
print("First sequence input:", batch_x[0].tolist())
print("First sequence target:", batch_y[0].tolist())


# =====================================
# 5. TRAINING SETTINGS
# =====================================

from torch.optim import AdamW

EPOCHS = 10
LEARNING_RATE = 0.001

model = TinyLanguageModel().to(device)

optimizer = AdamW(
    model.parameters(),
    lr=LEARNING_RATE
)

loss_function = torch.nn.CrossEntropyLoss()

print("\nModel created successfully!")
print("Epochs:", EPOCHS)
print("Learning rate:", LEARNING_RATE)
print("Loss function: CrossEntropyLoss")
print("Optimizer: AdamW")


# =====================================
# 6. TRAIN THE MODEL
# =====================================

model.train()

for epoch in range(EPOCHS):
    total_loss = 0.0

    for batch_x, batch_y in dataloader:
        batch_x = batch_x.to(device)
        batch_y = batch_y.to(device)

        # 1. Purane gradients clear karo
        optimizer.zero_grad()

        # 2. Model se predictions lo
        logits = model(batch_x)

        # 3. Predictions aur correct targets ka loss
        loss = loss_function(
            logits.reshape(-1, VOCAB_SIZE),
            batch_y.reshape(-1)
        )

        # 4. Backpropagation: gradients calculate karo
        loss.backward()

        # 5. Parameters update karo
        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(dataloader)

    print(
        f"Epoch {epoch + 1}/{EPOCHS}, "
        f"Loss: {average_loss:.4f}"
    )

# Trained model save karo
torch.save(model.state_dict(), PROJECT_DIR / "model.pth")

print("\nTraining complete!")
print("Model saved to:", PROJECT_DIR / "model.pth")


# =====================================
# 7. EVALUATE TEST ACCURACY
# =====================================

model.eval()

correct = 0
total = 0
test_loss_total = 0.0

with torch.no_grad():
    for batch_x, batch_y in test_dataloader:
        batch_x = batch_x.to(device)
        batch_y = batch_y.to(device)

        logits = model(batch_x)

        loss = loss_function(
            logits.reshape(-1, VOCAB_SIZE),
            batch_y.reshape(-1)
        )

        predictions = logits.argmax(dim=-1)

        correct += (predictions == batch_y).sum().item()
        total += batch_y.numel()
        test_loss_total += loss.item()

accuracy = 100 * correct / total
average_test_loss = test_loss_total / len(test_dataloader)

print("\nTest Results")
print("Correct predictions:", correct, "out of", total)
print(f"Test Accuracy: {accuracy:.2f}%")
print(f"Test Loss: {average_test_loss:.4f}")

