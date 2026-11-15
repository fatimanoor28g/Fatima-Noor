
# Tiny Classroom Language Model

## Project Overview

This project implements a small decoder-only Transformer language model using PyTorch.

The model is trained on a small educational text corpus related to Artificial Intelligence and Machine Learning. It learns to predict the next token in a sequence and can generate text from a given prompt.

## Project Features

- Byte-Level BPE tokenizer
- Vocabulary size of 500 tokens
- Context length of 10 tokens
- Token and positional embeddings
- 2 Transformer decoder blocks
- Causal multi-head self-attention
- 4 attention heads
- Embedding size of 64
- CPU-based training and text generation

## Project Structure

```text
tiny_lm_project/
├── data/
│   ├── corpus.txt
│   └── corpus_backup.txt
├── tokenizer.py
├── prepare_data.py
├── tokenizer.json
├── model.py
├── train.py
├── generate.py
├── model.pth
├── requirements.txt
└── README.md
```

## Requirements

- Python
- PyTorch
- Tokenizers

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run

### 1. Prepare the Dataset

```bash
python prepare_data.py
```

### 2. Train the Tokenizer

```bash
python tokenizer.py
```

The tokenizer is saved as `tokenizer.json`.

### 3. Test the Model Architecture

```bash
python model.py
```

### 4. Train the Language Model

```bash
python train.py
```

The trained model is saved as `model.pth`.

### 5. Generate Text

```bash
python generate.py
```

The model generates text using the prompt defined in `generate.py`.

## Model Configuration

| Parameter | Value |
|---|---:|
| Vocabulary Size | 500 |
| Context Length | 10 |
| Embedding Size | 64 |
| Attention Heads | 4 |
| Decoder Layers | 2 |
| Training Device | CPU |
| Epochs | 10 |
| Batch Size | 32 |
| Learning Rate | 0.001 |
| Optimizer | AdamW |
| Loss Function | CrossEntropyLoss |

## Training Results

The model was trained for 10 epochs.

- Initial training loss: 2.6875
- Final training loss: 0.2560

The training loss decreased during training, showing that the model learned patterns from the training corpus.

## Limitations

This is a small educational language model. Its training corpus is limited and repetitive, so generated text may be incomplete, repetitive, or less accurate.

The project demonstrates the basic workflow of tokenization, embeddings, causal self-attention, training, and text generation. It is not intended to be a production-level language model.
