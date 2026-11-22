
import torch
import torch.nn as nn

torch.manual_seed(42)


# RNN Practice: Sequence Prediction

class RNNPractice(nn.Module):

    def __init__(self):
        super().__init__()
        self.rnn = nn.RNN(1, 16, batch_first=True)
        self.fc = nn.Linear(16, 1)

    def forward(self, x):
        output, hidden = self.rnn(x)
        return self.fc(output[:, -1, :])


model = RNNPractice()

X = torch.tensor([
    [[0.1], [0.2], [0.3]],
    [[0.2], [0.3], [0.4]],
    [[0.3], [0.4], [0.5]],
    [[0.4], [0.5], [0.6]]
])

y = torch.tensor([[0.4], [0.5], [0.6], [0.7]])

criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(200):

    prediction = model(X)
    loss = criterion(prediction, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if (epoch + 1) % 50 == 0:
        print(f"Epoch {epoch + 1}, Loss: {loss.item():.6f}")

model.eval()

with torch.no_grad():
    test = torch.tensor([[[0.5], [0.6], [0.7]]])
    result = model(test)

print("\nRNN Practice")
print("Expected Next Value: 0.8")
print("Predicted Value:", result.item())
print("RNN Practice Completed!")
