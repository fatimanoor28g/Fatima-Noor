
from pathlib import Path
from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders

# 1. File paths
PROJECT_DIR = Path(__file__).parent
DATA_FILE = PROJECT_DIR / "data" / "corpus.txt"
TOKENIZER_FILE = PROJECT_DIR / "tokenizer.json"

# 2. Read the training text
text = DATA_FILE.read_text(encoding="utf-8")

# 3. Create a BPE tokenizer
tokenizer = Tokenizer(models.BPE(unk_token="[UNK]"))
tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel()
tokenizer.decoder = decoders.ByteLevel()

# 4. Train vocabulary with a target size of 500
trainer = trainers.BpeTrainer(
    vocab_size=500,
    min_frequency=1,
    special_tokens=["[UNK]", "[PAD]", "[BOS]", "[EOS]"],
    initial_alphabet=pre_tokenizers.ByteLevel.alphabet()
)

# 5. Train on our corpus
tokenizer.train_from_iterator([text], trainer=trainer)

# 6. Save the tokenizer
tokenizer.save(str(TOKENIZER_FILE))

# 7. Encode the text
encoded = tokenizer.encode(text)

print("Tokenizer trained successfully!")
print("Requested vocabulary size: 500")
print("Actual vocabulary size:", tokenizer.get_vocab_size())
print("Total tokens after tokenization:", len(encoded.ids))
print("First 15 token pieces:", encoded.tokens[:15])
print("First 15 token IDs:", encoded.ids[:15])
print("Tokenizer saved to:", TOKENIZER_FILE)


# 8. Create next-token training examples with context length 10
context_length = 10

input_ids = encoded.ids

print("\nNext-token training examples (context length = 10):")

for i in range(3):
    context = input_ids[i:i + context_length]
    target = input_ids[i + context_length]

    print("Input token IDs:", context)
    print("Target token ID:", target)
    print("Input token pieces:", tokenizer.decode(context))
    print("Target token piece:", tokenizer.id_to_token(target))
    print()
