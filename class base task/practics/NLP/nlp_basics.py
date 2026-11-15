
import string

# Step 1: Raw text
text = "The movie was AMAZING!!!"
print("Raw Text:", text)

# Step 2: Lowercase
text = text.lower()
print("Lowercase:", text)

# Step 3: Remove punctuation
text = text.translate(str.maketrans("", "", string.punctuation))
print("Clean Text:", text)

# Step 4: Tokenization
tokens = text.split()
print("Tokens:", tokens)

# Step 5: Create vocabulary
sentences = ["I love AI", "I love NLP"]

tokens1 = sentences[0].split()
tokens2 = sentences[1].split()

vocabulary = ["I", "love", "AI", "NLP"]

print("Sentence 1 Tokens:", tokens1)
print("Sentence 2 Tokens:", tokens2)
print("Vocabulary:", vocabulary)

# Step 6: Assign word IDs
word_ids = {
    "I": 1,
    "love": 2,
    "AI": 3,
    "NLP": 4
}

print("Word IDs:", word_ids)

# Step 7: Convert sentence into IDs
sentence = "I love NLP"
numbers = [word_ids[word] for word in sentence.split()]

print("Sentence:", sentence)
print("Numerical Representation:", numbers)

# Step 8: One-hot Encoding

vocabulary = ["I", "love", "AI", "NLP"]

for word in vocabulary:
    vector = []

    for vocab_word in vocabulary:
        if word == vocab_word:
            vector.append(1)
        else:
            vector.append(0)

    print(word, ":", vector)


# Step 9: Bag of Words

vocabulary = ["good", "movie", "bad"]
text = "good movie"

tokens = text.split()

vector = []

for word in vocabulary:
    count = tokens.count(word)
    vector.append(count)

print("Vocabulary:", vocabulary)
print("Text:", text)
print("Bag of Words:", vector)

# Step 10: TF-IDF

from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "I love this movie",
    "I love this book",
    "I love AI"
]

vectorizer = TfidfVectorizer()
result = vectorizer.fit_transform(documents)

print("Vocabulary:")
print(vectorizer.get_feature_names_out())

print("TF-IDF Values:")
print(result.toarray().round(2))

# Step 11: Text Classification Forward Pass

import math

# Bag of Words input
x = [1, 1, 0]

# Model weights
w = [0.6, 0.8, -0.5]

# Bias
b = -0.4

# Step 1: Weighted sum
z = w[0]*x[0] + w[1]*x[1] + w[2]*x[2] + b

print("Weighted Sum:", z)

# Step 2: Sigmoid
y_hat = 1 / (1 + math.exp(-z))

print("Prediction Probability:", round(y_hat, 3))

# Step 3: Classification
if y_hat >= 0.5:
    print("Sentiment: Positive")
else:
    print("Sentiment: Negative")

# Step 12: Complete NLP Pipeline

import string
import math

# 1. Raw text
text = "This movie is AMAZING!!!"
print("Raw Text:", text)

# 2. Lowercase
text = text.lower()

# 3. Remove punctuation
text = text.translate(str.maketrans("", "", string.punctuation))
print("Clean Text:", text)

# 4. Tokenization
tokens = text.split()
print("Tokens:", tokens)

# 5. Remove stop words
stop_words = ["this", "is"]
tokens = [word for word in tokens if word not in stop_words]
print("After Stop-word Removal:", tokens)

# 6. Bag of Words
vocabulary = ["good", "movie", "bad", "amazing"]
x = [tokens.count(word) for word in vocabulary]
print("Bag of Words:", x)

# 7. Model weights
w = [0.6, 0.8, -0.5, 0.9]
b = -0.4

# 8. Weighted sum
z = sum(w[i] * x[i] for i in range(len(x))) + b
print("Weighted Sum:", z)

# 9. Sigmoid
y_hat = 1 / (1 + math.exp(-z))
print("Prediction Probability:", round(y_hat, 3))

# 10. Final prediction
if y_hat >= 0.5:
    print("Final Prediction: Positive")
else:
    print("Final Prediction: Negative")

# Step 13: NLP Backpropagation

import math

# Input
x = [0, 1, 0, 1]

# Initial weights and bias
w = [0.6, 0.8, -0.5, 0.9]
b = -0.4

# Actual label and learning rate
y = 1
learning_rate = 0.1

# Step 1: Forward pass
z = sum(w[i] * x[i] for i in range(len(x))) + b
y_hat = 1 / (1 + math.exp(-z))

print("Weighted Sum:", round(z, 4))
print("Prediction:", round(y_hat, 4))

# Step 2: Calculate Binary Cross-Entropy Loss
loss = -(y * math.log(y_hat) + (1-y) * math.log(1-y_hat))
print("Loss:", round(loss, 4))

# Step 3: Calculate gradient
dz = y_hat - y
print("Gradient dz:", round(dz, 4))

# Step 4: Calculate weight gradients
dw = [dz * x[i] for i in range(len(x))]
db = dz

print("Weight Gradients:", [round(g, 4) for g in dw])
print("Bias Gradient:", round(db, 4))

# Step 5: Update weights and bias
for i in range(len(w)):
    w[i] = w[i] - learning_rate * dw[i]

b = b - learning_rate * db

print("Updated Weights:", [round(v, 4) for v in w])
print("Updated Bias:", round(b, 4))

# Step 6: New prediction
z_new = sum(w[i] * x[i] for i in range(len(x))) + b
y_new = 1 / (1 + math.exp(-z_new))

print("New Weighted Sum:", round(z_new, 4))
print("New Prediction:", round(y_new, 4))

import math

x = [0, 1, 0, 1]
w = [0.6, 0.8, -0.5, 0.9]
b = -0.4

y = 1
learning_rate = 0.1

# Forward pass
z = sum(w[i] * x[i] for i in range(len(x))) + b
y_hat = 1 / (1 + math.exp(-z))

# Squared loss
loss = (y - y_hat) ** 2

print("Prediction:", round(y_hat, 4))
print("Squared Loss:", round(loss, 4))

# Backpropagation
dL_dy = 2 * (y_hat - y)
dy_dz = y_hat * (1 - y_hat)
dL_dz = dL_dy * dy_dz

dw = [dL_dz * x[i] for i in range(len(x))]
db = dL_dz

print("Gradient:", round(dL_dz, 4))
print("Weight Gradients:", [round(g, 4) for g in dw])

# Update weights
for i in range(len(w)):
    w[i] -= learning_rate * dw[i]

b -= learning_rate * db

print("Updated Weights:", [round(v, 4) for v in w])
print("Updated Bias:", round(b, 4))

# New prediction and loss
z_new = sum(w[i] * x[i] for i in range(len(x))) + b
y_new = 1 / (1 + math.exp(-z_new))
new_loss = (y - y_new) ** 2

print("New Prediction:", round(y_new, 4))
print("New Squared Loss:", round(new_loss, 4))

import math

# Updated values after backpropagation
x = [0, 1, 0, 1]
w = [0.6, 0.8072, -0.5, 0.9072]
b = -0.3928

y = 1

# Forward Pass
z = sum(w[i] * x[i] for i in range(len(x))) + b
print("Weighted Sum:", round(z, 4))

y_hat = 1 / (1 + math.exp(-z))
print("Prediction:", round(y_hat, 4))

# Squared Loss
loss = (y - y_hat) ** 2
print("Squared Loss:", round(loss, 4))

if y_hat >= 0.5:
    print("Sentiment: Positive")
else:
    print("Sentiment: Negative")

