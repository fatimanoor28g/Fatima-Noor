
import torch
import torch.nn as nn

torch.manual_seed(42)


# =====================================
# 1. PREPARE DATA
# =====================================

data = torch.arange(1, 101, dtype=torch.float32)

X = []
y = []

for i in range(len(data) - 5):
    X.append(data[i:i + 5])
    y.append(data[i + 5])

X = torch.stack(X).unsqueeze(-1)
y = torch.stack(y).unsqueeze(-1)

# Normalize data
X = X / 100
y = y / 100

print("Input Shape:", X.shape)
print("Target Shape:", y.shape)


# =====================================
# 2. BUILD LSTM MODEL
# =====================================

class LSTMModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.lstm = nn.LSTM(
            input_size=1,
            hidden_size=32,
            num_layers=1,
            batch_first=True
        )

        self.fc = nn.Linear(32, 1)

    def forward(self, x):

        output, (hidden, cell) = self.lstm(x)

        last_output = output[:, -1, :]

        prediction = self.fc(last_output)

        return prediction


model = LSTMModel()

print("\nLSTM MODEL")
print(model)


# =====================================
# 3. LOSS AND OPTIMIZER
# =====================================

criterion = nn.MSELoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.01
)


# =====================================
# 4. TRAIN MODEL
# =====================================

epochs = 300

print("\nTRAINING STARTED")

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


# =====================================
# 5. TEST MODEL
# =====================================

model.eval()

with torch.no_grad():

    sample = torch.tensor([
        [[0.96], [0.97], [0.98], [0.99], [1.00]]
    ])

    prediction = model(sample)

    actual_prediction = prediction.item() * 100

print("\nTESTING RESULT")

print("Input Sequence:", [96, 97, 98, 99, 100])

print("Predicted Next Value:", actual_prediction)


# =====================================
# 6. MODEL INFORMATION
# =====================================

total_parameters = sum(
    parameter.numel()
    for parameter in model.parameters()
)

print("\nTotal Model Parameters:", total_parameters)

print("\nLSTM PyTorch Completed!")
