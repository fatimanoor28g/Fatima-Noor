
import torch
import torch.nn as nn

torch.manual_seed(42)


# =====================================
# 1. SEQUENCE PREDICTION
# =====================================

print("\n1. SEQUENCE PREDICTION")

sequence = [1, 2, 3, 4, 5]

print("Input Sequence:", sequence)
print("Expected Next Value:", 6)


# =====================================
# 2. TIME SERIES FORECASTING
# =====================================

print("\n2. TIME SERIES FORECASTING")


class TimeSeriesGRU(nn.Module):

    def __init__(self):
        super().__init__()

        self.gru = nn.GRU(
            input_size=1,
            hidden_size=16,
            batch_first=True
        )

        self.fc = nn.Linear(16, 1)

    def forward(self, x):

        output, hidden = self.gru(x)

        return self.fc(output[:, -1, :])


data = torch.arange(1, 101, dtype=torch.float32)

X = []
y = []

for i in range(len(data) - 5):
    X.append(data[i:i + 5])
    y.append(data[i + 5])

X = torch.stack(X).unsqueeze(-1) / 100
y = torch.stack(y).unsqueeze(-1) / 100

model = TimeSeriesGRU()

criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)


for epoch in range(200):

    predictions = model(X)

    loss = criterion(predictions, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if (epoch + 1) % 50 == 0:
        print(f"Epoch {epoch + 1}, Loss: {loss.item():.6f}")


model.eval()

with torch.no_grad():

    sample = torch.tensor([
        [[0.96], [0.97], [0.98], [0.99], [1.00]]
    ])

    prediction = model(sample)

print("Next Value Prediction:", prediction.item() * 100)


# =====================================
# 3. SEQUENCE CLASSIFICATION
# =====================================

print("\n3. SEQUENCE CLASSIFICATION")


class SequenceClassifier(nn.Module):

    def __init__(self):
        super().__init__()

        self.gru = nn.GRU(
            input_size=1,
            hidden_size=16,
            batch_first=True
        )

        self.fc = nn.Linear(16, 2)

    def forward(self, x):

        output, hidden = self.gru(x)

        return self.fc(output[:, -1, :])


classifier = SequenceClassifier()

samples = torch.tensor([
    [[0.1], [0.2], [0.3], [0.4]],
    [[0.8], [0.9], [0.7], [0.9]]
])

labels = torch.tensor([0, 1])

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    classifier.parameters(),
    lr=0.01
)


for epoch in range(100):

    outputs = classifier(samples)

    loss = criterion(outputs, labels)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()


classifier.eval()

with torch.no_grad():

    outputs = classifier(samples)

    predicted = torch.argmax(outputs, dim=1)


print("Actual Classes:", labels.tolist())
print("Predicted Classes:", predicted.tolist())


# =====================================
# 4. DIFFERENT INPUT SEQUENCES
# =====================================

print("\n4. DIFFERENT INPUT SEQUENCES")

test_sequences = [
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [2, 4, 6, 8, 10]
]

for seq in test_sequences:

    print("Sequence:", seq)
    print("Length:", len(seq))


print("\nGRU Practical Examples Completed!")
