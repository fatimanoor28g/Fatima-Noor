
import torch
import torch.nn as nn
import torch.optim as optim


# Reproducibility
torch.manual_seed(42)


# Training dataset
X = torch.tensor([
    [[0.1], [0.2], [0.3]],
    [[0.2], [0.3], [0.4]],
    [[0.3], [0.4], [0.5]],
    [[0.4], [0.5], [0.6]],
    [[0.5], [0.6], [0.7]],
    [[0.6], [0.7], [0.8]],
], dtype=torch.float32)

y = torch.tensor([
    [0.4],
    [0.5],
    [0.6],
    [0.7],
    [0.8],
    [0.9]
], dtype=torch.float32)


# RNN Model
class RNNModel(nn.Module):

    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()

        self.rnn = nn.RNN(
            input_size=input_size,
            hidden_size=hidden_size,
            batch_first=True
        )

        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        output, hidden = self.rnn(x)

        last_output = output[:, -1, :]

        prediction = self.fc(last_output)

        return prediction


# Model initialization
model = RNNModel(
    input_size=1,
    hidden_size=16,
    output_size=1
)


# Loss and optimizer
criterion = nn.MSELoss()

optimizer = optim.Adam(
    model.parameters(),
    lr=0.01
)


# Training
epochs = 500

for epoch in range(epochs):

    model.train()

    predictions = model(X)

    loss = criterion(predictions, y)

    optimizer.zero_grad()

    loss.backward()

    optimizer.step()

    if (epoch + 1) % 50 == 0:
        print(
            f"Epoch [{epoch + 1}/{epochs}], "
            f"Loss: {loss.item():.6f}"
        )


# Evaluation
model.eval()

with torch.no_grad():

    predictions = model(X)

    print("\nActual Values:")
    print(y.squeeze())

    print("\nPredicted Values:")
    print(predictions.squeeze())

    test_input = torch.tensor(
        [[[0.7], [0.8], [0.9]]],
        dtype=torch.float32
    )

    test_prediction = model(test_input)

    print("\nNew Sequence Prediction:")
    print(test_prediction.item())
