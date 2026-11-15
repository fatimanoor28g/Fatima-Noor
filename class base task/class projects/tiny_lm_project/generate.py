
import torch
from pathlib import Path
from tokenizers import Tokenizer
from model import TinyLanguageModel

# 1. Project files ka path
PROJECT_DIR = Path(__file__).parent
TOKENIZER_FILE = PROJECT_DIR / "tokenizer.json"
MODEL_FILE = PROJECT_DIR / "model.pth"

# 2. CPU use karna hai
device = torch.device("cpu")

# 3. Saved tokenizer load karo
tokenizer = Tokenizer.from_file(str(TOKENIZER_FILE))

# 4. Trained model load karo
model = TinyLanguageModel().to(device)
model.load_state_dict(
    torch.load(MODEL_FILE, map_location=device, weights_only=True)
)
model.eval()

# 5. Text generation function
def generate_text(prompt, max_new_tokens=30):
    token_ids = tokenizer.encode(prompt).ids
    input_ids = torch.tensor([token_ids], dtype=torch.long)

    with torch.no_grad():
        for _ in range(max_new_tokens):
            # Context length maximum 10 tokens hai
            context = input_ids[:, -10:]

            logits = model(context)
            next_token_logits = logits[:, -1, :]

            # Sab se zyada score wala next token select karo
            next_token_id = torch.argmax(
                next_token_logits, dim=-1
            ).item()

            # Naya token input mein add karo
            next_token = torch.tensor([[next_token_id]])
            input_ids = torch.cat(
                [input_ids, next_token], dim=1
            )

    generated_ids = input_ids[0].tolist()
    return tokenizer.decode(generated_ids)

# 6. Text generate karo
prompt = "Artificial intelligence"
result = generate_text(prompt)

print("\nInput prompt:", prompt)
print("Generated text:", result)
