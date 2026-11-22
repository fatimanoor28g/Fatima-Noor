
import torch
import torch.nn as nn

torch.manual_seed(42)


# LSTM Practice: Sequence Classification

class LSTMPractice(nn.Module):

    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(1, 16, batch_first=True)
        self.fc = nn.Linear(16, 2)

    def forward(self, x):
        output, (hidden, cell) = self.lstm(x)
        return self.fc(output[:, -1, :])


model = LSTMPractice()

X = torch.tensor([
    [[0.1], [0.2], [0.3], [0.4]],
    [[0.8], [0.9], [0.7], [0.9]],
    [[0.2], [0.1], [0.2], [0.1]],
    [[0.9], [0.8], [0.9], [0.8]]
])

y = torch.tensor([0, 1, 0, 1])

criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(200):

    output = model(X)
    loss = criterion(output, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if (epoch + 1) % 50 == 0:
        print(f"Epoch {epoch + 1}, Loss: {loss.item():.6f}")

model.eval()

with torch.no_grad():
    predictions = model(X)
    predicted_classes = torch.argmax(predictions, dim=1)

print("\nLSTM Practice")
print("Actual Classes:", y.tolist())
print("Predicted Classes:", predicted_classes.tolist())
print("LSTM Practice Completed!")
