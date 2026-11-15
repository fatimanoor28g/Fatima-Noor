
from pathlib import Path
import copy
import json
import random

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset


# ==================================================
# 1. SETTINGS
# ==================================================

SEED = 42
SEQ_LEN = 5
BATCH_SIZE = 64
EPOCHS = 40
EMBED_DIM = 32
HIDDEN_DIM = 64
LEARNING_RATE = 0.001
PATIENCE = 6

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "dataset" / "text_data.txt"

MODEL_NAMES = ["RNN", "LSTM", "GRU"]

random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("=" * 55)
print("RNN / LSTM / GRU NEXT-WORD PREDICTION")
print("=" * 55)
print("Device:", DEVICE)


# ==================================================
# 2. LOAD DATASET
# ==================================================

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}\n"
        "First run: python .\\dataset\\create_dataset.py"
    )

sentences = [
    line.lower().strip().split()
    for line in DATA_PATH.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

all_words = [
    word
    for sentence in sentences
    for word in sentence
]

print("\nDATASET INFORMATION")
print("Total sentences:", len(sentences))
print("Total word occurrences:", len(all_words))

if len(all_words) != 5000:
    raise ValueError(
        f"Expected 5000 word occurrences, found {len(all_words)}. "
        "Run create_dataset.py again."
    )

if any(len(sentence) <= SEQ_LEN for sentence in sentences):
    raise ValueError(
        "Every sentence must contain more than SEQ_LEN words."
    )


# ==================================================
# 3. SPLIT BY SENTENCE
# ==================================================

# Shuffle sentence order reproducibly before splitting.
# Each complete sentence belongs to only one split.
split_rng = random.Random(SEED)
shuffled_sentences = sentences.copy()
split_rng.shuffle(shuffled_sentences)

n = len(shuffled_sentences)
train_end = int(n * 0.80)
val_end = int(n * 0.90)

train_sentences = shuffled_sentences[:train_end]
val_sentences = shuffled_sentences[train_end:val_end]
test_sentences = shuffled_sentences[val_end:]

print("\nDATA SPLIT")
print("Training sentences:", len(train_sentences))
print("Validation sentences:", len(val_sentences))
print("Test sentences:", len(test_sentences))


# ==================================================
# 4. VOCABULARY
# ==================================================

# Vocabulary is built from training text only.
word_to_id = {"<UNK>": 0}

for word in sorted({
    word
    for sentence in train_sentences
    for word in sentence
}):
    word_to_id[word] = len(word_to_id)

id_to_word = {
    idx: word
    for word, idx in word_to_id.items()
}

VOCAB_SIZE = len(word_to_id)

print("Vocabulary size:", VOCAB_SIZE)
print("Sequence length:", SEQ_LEN)


# ==================================================
# 5. CREATE SEQUENCES WITHOUT CROSSING SENTENCES
# ==================================================

def make_examples(sentence_list):
    X = []
    y = []

    for sentence in sentence_list:
        ids = [
            word_to_id.get(word, word_to_id["<UNK>"])
            for word in sentence
        ]

        # Sliding windows are made inside this sentence only.
        for i in range(len(ids) - SEQ_LEN):
            input_sequence = ids[i:i + SEQ_LEN]
            target_word = ids[i + SEQ_LEN]

            X.append(input_sequence)
            y.append(target_word)

    if len(X) == 0:
        raise ValueError(
            "No examples were created. Check sentence lengths."
        )

    return (
        torch.tensor(X, dtype=torch.long),
        torch.tensor(y, dtype=torch.long),
    )


X_train, y_train = make_examples(train_sentences)
X_val, y_val = make_examples(val_sentences)
X_test, y_test = make_examples(test_sentences)

print("\nSEQUENCE INFORMATION")
print("Training examples:", len(X_train))
print("Validation examples:", len(X_val))
print("Test examples:", len(X_test))

# With 10 words per sentence and SEQ_LEN=5:
# each sentence contributes 5 examples.
assert len(X_train) == len(train_sentences) * 5
assert len(X_val) == len(val_sentences) * 5
assert len(X_test) == len(test_sentences) * 5


# ==================================================
# 6. MODEL DEFINITION
# ==================================================

class NextWordModel(nn.Module):
    def __init__(self, model_type):
        super().__init__()

        self.model_type = model_type

        self.embedding = nn.Embedding(
            num_embeddings=VOCAB_SIZE,
            embedding_dim=EMBED_DIM
        )

        if model_type == "RNN":
            self.recurrent = nn.RNN(
                input_size=EMBED_DIM,
                hidden_size=HIDDEN_DIM,
                batch_first=True
            )

        elif model_type == "LSTM":
            self.recurrent = nn.LSTM(
                input_size=EMBED_DIM,
                hidden_size=HIDDEN_DIM,
                batch_first=True
            )

        elif model_type == "GRU":
            self.recurrent = nn.GRU(
                input_size=EMBED_DIM,
                hidden_size=HIDDEN_DIM,
                batch_first=True
            )

        else:
            raise ValueError(f"Unknown model: {model_type}")

        self.output_layer = nn.Linear(
            HIDDEN_DIM,
            VOCAB_SIZE
        )

    def forward(self, x):
        embedded = self.embedding(x)

        # All three recurrent layers return a sequence output.
        sequence_output, _ = self.recurrent(embedded)

        # Use the output for the last input position.
        last_output = sequence_output[:, -1, :]

        logits = self.output_layer(last_output)

        return logits


# ==================================================
# 7. EVALUATION
# ==================================================

criterion = nn.CrossEntropyLoss()


def evaluate(model, loader):
    model.eval()

    total_loss = 0.0
    correct = 0
    total = 0

    with torch.no_grad():
        for X, y in loader:
            X = X.to(DEVICE)
            y = y.to(DEVICE)

            logits = model(X)
            loss = criterion(logits, y)

            batch_size = y.size(0)

            total_loss += loss.item() * batch_size

            predictions = torch.argmax(logits, dim=1)

            correct += (predictions == y).sum().item()
            total += batch_size

    average_loss = total_loss / total
    accuracy = 100.0 * correct / total

    return average_loss, accuracy


# ==================================================
# 8. TRAIN RNN, LSTM AND GRU
# ==================================================

results = {}

for model_type in MODEL_NAMES:
    print("\n" + "=" * 55)
    print(f"TRAINING {model_type}")
    print("=" * 55)

    # Reset seeds so each model starts reproducibly.
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)

    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(SEED)

    model = NextWordModel(model_type).to(DEVICE)

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=LEARNING_RATE
    )

    # Create a fresh loader with the same shuffle seed for each model.
    train_generator = torch.Generator()
    train_generator.manual_seed(SEED)

    train_loader = DataLoader(
        TensorDataset(X_train, y_train),
        batch_size=BATCH_SIZE,
        shuffle=True,
        generator=train_generator
    )

    val_loader = DataLoader(
        TensorDataset(X_val, y_val),
        batch_size=BATCH_SIZE,
        shuffle=False
    )

    test_loader = DataLoader(
        TensorDataset(X_test, y_test),
        batch_size=BATCH_SIZE,
        shuffle=False
    )

    best_val_loss = float("inf")
    best_epoch = 0
    best_state = None
    patience_count = 0

    for epoch in range(1, EPOCHS + 1):
        model.train()

        total_train_loss = 0.0
        total_train = 0

        for X, y in train_loader:
            X = X.to(DEVICE)
            y = y.to(DEVICE)

            optimizer.zero_grad()

            logits = model(X)
            loss = criterion(logits, y)

            loss.backward()

            torch.nn.utils.clip_grad_norm_(
                model.parameters(),
                max_norm=1.0
            )

            optimizer.step()

            batch_size = y.size(0)
            total_train_loss += loss.item() * batch_size
            total_train += batch_size

        train_loss = total_train_loss / total_train

        val_loss, val_accuracy = evaluate(model, val_loader)

        print(
            f"Epoch {epoch:02d}/{EPOCHS} | "
            f"Train Loss: {train_loss:.4f} | "
            f"Val Loss: {val_loss:.4f} | "
            f"Val Accuracy: {val_accuracy:.2f}%"
        )

        # Early stopping is based on validation loss.
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_epoch = epoch
            best_state = copy.deepcopy(model.state_dict())
            patience_count = 0
        else:
            patience_count += 1

        if patience_count >= PATIENCE:
            print("Early stopping triggered.")
            break

    if best_state is None:
        raise RuntimeError(
            f"No best model state was saved for {model_type}."
        )

    # Restore the checkpoint selected by validation loss.
    model.load_state_dict(best_state)

    # Evaluate test data only after training is complete.
    test_loss, test_accuracy = evaluate(model, test_loader)

    print("\nFINAL TEST RESULTS")
    print("Model:", model_type)
    print("Best epoch:", best_epoch)
    print(f"Test loss: {test_loss:.4f}")
    print(f"Test accuracy: {test_accuracy:.2f}%")


    # ==================================================
    # 9. SAMPLE PREDICTIONS
    # ==================================================

    model.eval()
    samples = []

    with torch.no_grad():
        for i in range(min(10, len(X_test))):
            x = X_test[i:i + 1].to(DEVICE)

            logits = model(x)
            predicted_id = torch.argmax(logits, dim=1).item()
            actual_id = y_test[i].item()

            input_words = [
                id_to_word.get(int(idx), "<UNK>")
                for idx in X_test[i].tolist()
            ]

            actual_word = id_to_word.get(actual_id, "<UNK>")
            predicted_word = id_to_word.get(predicted_id, "<UNK>")

            sample = {
                "input": " ".join(input_words),
                "actual": actual_word,
                "predicted": predicted_word,
                "correct": predicted_id == actual_id
            }

            samples.append(sample)

            print("\nInput:", sample["input"])
            print("Actual:", actual_word)
            print("Predicted:", predicted_word)
            print("Correct:", sample["correct"])


    # ==================================================
    # 10. SAVE MODEL AND RESULTS
    # ==================================================

    model_dir = ROOT / model_type
    model_dir.mkdir(parents=True, exist_ok=True)

    torch.save(
        model.state_dict(),
        model_dir / "model.pt"
    )

    model_result = {
        "model": model_type,
        "sequence_length": SEQ_LEN,
        "total_word_occurrences": len(all_words),
        "total_sentences": len(sentences),
        "vocabulary_size": VOCAB_SIZE,
        "train_examples": len(X_train),
        "validation_examples": len(X_val),
        "test_examples": len(X_test),
        "best_epoch": best_epoch,
        "best_validation_loss": round(best_val_loss, 6),
        "test_loss": round(test_loss, 6),
        "test_accuracy_percent": round(test_accuracy, 2),
        "sample_predictions": samples
    }

    (model_dir / "results.json").write_text(
        json.dumps(model_result, indent=2),
        encoding="utf-8"
    )

    results[model_type] = model_result


# ==================================================
# 11. FINAL COMPARISON
# ==================================================

print("\n" + "=" * 60)
print("FINAL MODEL COMPARISON")
print("=" * 60)

print(f"{'Model':<10} {'Test Loss':>12} {'Accuracy':>12}")

for model_type in MODEL_NAMES:
    result = results[model_type]

    print(
        f"{model_type:<10} "
        f"{result['test_loss']:>12.4f} "
        f"{result['test_accuracy_percent']:>11.2f}%"
    )


# Pairwise differences
comparison = {}

print("\nPAIRWISE DIFFERENCES")

for i in range(len(MODEL_NAMES)):
    for j in range(i + 1, len(MODEL_NAMES)):
        model_a = MODEL_NAMES[i]
        model_b = MODEL_NAMES[j]

        loss_difference = (
            results[model_a]["test_loss"]
            - results[model_b]["test_loss"]
        )

        accuracy_difference = (
            results[model_a]["test_accuracy_percent"]
            - results[model_b]["test_accuracy_percent"]
        )

        key = f"{model_a} vs {model_b}"

        comparison[key] = {
            "loss_difference": round(loss_difference, 6),
            "accuracy_difference_percentage_points": round(
                accuracy_difference, 2
            )
        }

        print(
            f"{key}: "
            f"loss difference = {loss_difference:+.4f}, "
            f"accuracy difference = "
            f"{accuracy_difference:+.2f} percentage points"
        )


# ==================================================
# 12. SAVE COMPARISON JSON
# ==================================================

comparison_dir = ROOT / "comparison"
comparison_dir.mkdir(parents=True, exist_ok=True)

comparison_data = {
    "settings": {
        "seed": SEED,
        "sequence_length": SEQ_LEN,
        "total_word_occurrences": len(all_words),
        "total_sentences": len(sentences),
        "train_validation_test_split": "80% / 10% / 10% by sentence",
        "batch_size": BATCH_SIZE,
        "epochs_max": EPOCHS,
        "embedding_dimension": EMBED_DIM,
        "hidden_dimension": HIDDEN_DIM,
        "learning_rate": LEARNING_RATE
    },
    "models": results,
    "pairwise_differences": comparison
}

(comparison_dir / "comparison.json").write_text(
    json.dumps(comparison_data, indent=2),
    encoding="utf-8"
)

print("\nTraining completed.")
print("Saved model weights in: RNN/, LSTM/, GRU/")
print("Saved comparison in: comparison/comparison.json")
print("Each model's results are saved in its own folder.")
