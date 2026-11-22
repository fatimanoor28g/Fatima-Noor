import torch
import torch.nn as nn

torch.manual_seed(42)

class BiRNN(nn.Module):

    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()

        self.rnn = nn.RNN(
            input_size=input_size,
            hidden_size=hidden_size,
            batch_first=True,
            bidirectional=True
        )

        self.fc = nn.Linear(hidden_size * 2, output_size)

    def forward(self, x):
        output, hidden = self.rnn(x)

        # Last time step output
        last_output = output[:, -1, :]

        return self.fc(last_output)


model = BiRNN(
    input_size=3,
    hidden_size=16,
    output_size=2
)

X = torch.randn(100, 5, 3)
y = torch.randint(0, 2, (100,))

criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(100):

    optimizer.zero_grad()

    predictions = model(X)
    loss = criterion(predictions, y)

    loss.backward()
    optimizer.step()

    if (epoch + 1) % 20 == 0:
        print(
            f"Epoch {epoch+1}, Loss: {loss.item():.4f}"
        )

with torch.no_grad():
    test = torch.randn(1, 5, 3)
    prediction = model(test).argmax(dim=1)

print("\nPredicted Class:", prediction.item())