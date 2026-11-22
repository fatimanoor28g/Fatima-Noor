
import torch
import torch.nn as nn

torch.manual_seed(42)


# GRU Practice: Time Series Forecasting

class GRUPractice(nn.Module):

    def __init__(self):
        super().__init__()
        self.gru = nn.GRU(1, 16, batch_first=True)
        self.fc = nn.Linear(16, 1)

    def forward(self, x):
        output, hidden = self.gru(x)
        return self.fc(output[:, -1, :])


model = GRUPractice()

data = torch.arange(1, 51, dtype=torch.float32)

X = []
y = []

for i in range(len(data) - 4):
    X.append(data[i:i + 4])
    y.append(data[i + 4])

X = torch.stack(X).unsqueeze(-1) / 50
y = torch.stack(y).unsqueeze(-1) / 50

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
        [[0.92], [0.94], [0.96], [0.98]]
    ])

    prediction = model(sample)

print("\nGRU Practice")
print("Input Sequence:", [46, 47, 48, 49])
print("Expected Next Value: 50")
print("Predicted Value:", prediction.item() * 50)
print("GRU Practice Completed!")
