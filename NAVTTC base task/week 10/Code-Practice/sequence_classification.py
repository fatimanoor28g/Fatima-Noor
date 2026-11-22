import torch
import torch.nn as nn

torch.manual_seed(42)

class AttentionBiLSTM(nn.Module):

    def __init__(self):
        super().__init__()

        self.lstm = nn.LSTM(
            input_size=4,
            hidden_size=16,
            batch_first=True,
            bidirectional=True
        )

        self.attention = nn.Linear(32, 1)

        self.fc = nn.Linear(32, 2)

    def forward(self, x):

        outputs, _ = self.lstm(x)

        scores = self.attention(outputs)

        weights = torch.softmax(scores, dim=1)

        context = torch.sum(
            outputs * weights,
            dim=1
        )

        return self.fc(context)


# Synthetic dataset
X = torch.randn(200, 6, 4)

# Labels based on sequence values
y = (X[:, :, 0].mean(dim=1) > 0).long()

model = AttentionBiLSTM()

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.01
)

# Training
for epoch in range(100):

    optimizer.zero_grad()

    predictions = model(X)

    loss = criterion(predictions, y)

    loss.backward()

    optimizer.step()

    if (epoch + 1) % 20 == 0:
        accuracy = (
            predictions.argmax(dim=1) == y
        ).float().mean()

        print(
            f"Epoch {epoch+1}, "
            f"Loss: {loss.item():.4f}, "
            f"Accuracy: {accuracy.item():.4f}"
        )

# Testing
test_data = torch.randn(1, 6, 4)

with torch.no_grad():
    result = model(test_data)
    predicted_class = result.argmax(dim=1)

print("\nPredicted Class:", predicted_class.item())