import torch
import torch.nn as nn

torch.manual_seed(42)

class BiLSTM(nn.Module):

    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()

        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            batch_first=True,
            bidirectional=True
        )

        self.fc = nn.Linear(hidden_size * 2, output_size)

    def forward(self, x):
        output, (hidden, cell) = self.lstm(x)

        forward_hidden = hidden[-2]
        backward_hidden = hidden[-1]

        combined = torch.cat(
            [forward_hidden, backward_hidden],
            dim=1
        )

        return self.fc(combined)


model = BiLSTM(3, 16, 2)

X = torch.randn(100, 6, 3)
y = torch.randint(0, 2, (100,))

criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(100):

    optimizer.zero_grad()

    output = model(X)
    loss = criterion(output, y)

    loss.backward()
    optimizer.step()

    if (epoch + 1) % 20 == 0:
        print(
            f"Epoch {epoch+1}, Loss: {loss.item():.4f}"
        )

with torch.no_grad():
    test = torch.randn(1, 6, 3)
    prediction = model(test).argmax(dim=1)

print("\nPredicted Class:", prediction.item())