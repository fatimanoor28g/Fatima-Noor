
from pathlib import Path
import re

PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"
CORPUS_FILE = DATA_DIR / "corpus.txt"

sentences = [
    "Artificial intelligence enables computers to perform tasks that normally require human intelligence.",
    "Machine learning is a branch of artificial intelligence that learns patterns from data.",
    "A dataset contains examples that help a model discover useful relationships.",
    "Data quality matters because incorrect examples can teach a model misleading patterns.",
    "Python is a popular programming language for machine learning and data science.",
    "A program uses instructions and algorithms to solve a particular problem.",
    "A tokenizer divides text into smaller units called tokens.",
    "A token can represent a word, part of a word, or punctuation mark.",
    "A vocabulary maps each token to a unique integer identifier.",
    "Token IDs allow a neural network to process text as numerical input.",
    "An embedding represents a token as a vector of numerical values.",
    "Embedding dimensions determine how many values represent each token.",
    "Positional information helps a model distinguish different token positions.",
    "A language model learns to predict the next token from previous context.",
    "Training examples contain an input sequence and a target token.",
    "The context window limits how many previous tokens the model can use.",
    "A Transformer uses attention to combine information from different positions.",
    "Self attention compares queries and keys to calculate attention scores.",
    "Values provide information that is combined using attention weights.",
    "Multiple attention heads can learn different relationships between tokens.",
    "A decoder uses causal masking to prevent access to future tokens.",
    "A feed forward network processes each position after the attention operation.",
    "Residual connections help information pass through multiple network layers.",
    "Layer normalization helps stabilize the calculations inside a Transformer.",
    "The final model layer produces scores for possible next tokens.",
    "Softmax converts scores into probabilities across the vocabulary.",
    "The training loss measures the difference between predictions and target tokens.",
    "Cross entropy loss is commonly used for next token prediction.",
    "Backpropagation calculates gradients of the loss with respect to model parameters.",
    "An optimizer uses gradients to update parameters during training.",
    "The learning rate controls the size of each parameter update.",
    "An epoch is one complete pass through the training examples.",
    "A batch contains examples processed together during training.",
    "Training loss often decreases when a model learns useful patterns.",
    "Validation data can help measure performance on unseen examples.",
    "Overfitting happens when a model memorizes training examples instead of general patterns.",
    "Text generation begins with a prompt supplied to the trained model.",
    "The model predicts a next token and adds it to the current sequence.",
    "Generation repeats this process until a stopping condition is reached.",
    "A small language model demonstrates important ideas without requiring expensive hardware.",
    "CPU training is useful for learning the basic steps of neural network training.",
    "Clear variable names make programs easier to read and debug.",
    "Functions divide a program into reusable pieces of code.",
    "Testing small parts of a program makes errors easier to locate.",
    "A reproducible experiment uses consistent settings and random seeds.",
    "Model performance depends on the data, architecture, and training procedure.",
    "A prediction is not always correct, so evaluation remains important.",
    "Responsible AI development considers accuracy, fairness, privacy, and safety.",
    "Machine learning tools can support education, research, and many practical applications.",
    "Understanding the pipeline helps students explain how text becomes model predictions."
]

# Build a varied educational corpus up to 5000 words.
words = []
round_number = 0

while len(words) < 5000:
    for sentence in sentences:
        words.extend(sentence.split())
        if len(words) >= 5000:
            break
    round_number += 1

words = words[:5000]
corpus_text = " ".join(words)
CORPUS_FILE.write_text(corpus_text, encoding="utf-8")

print("Corpus saved successfully.")
print("Word count:", len(corpus_text.split()))
print("Unique whitespace-separated words:", len(set(re.findall(r"\b[\w'-]+\b", corpus_text.lower()))))
print("File:", CORPUS_FILE)

