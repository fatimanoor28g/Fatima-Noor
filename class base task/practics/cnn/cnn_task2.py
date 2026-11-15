
import numpy as np

np.set_printoptions(precision=4, suppress=True)

# Given setup
X = np.array([
    [1, 2, 0, 1, 3, 1],
    [0, 1, 2, 2, 1, 0],
    [2, 1, 3, 0, 2, 1],
    [1, 0, 2, 1, 3, 2],
    [0, 2, 1, 2, 0, 1],
    [1, 1, 0, 3, 2, 2]
], dtype=float)

F = np.array([
    [1, 0, -1],
    [1, 0, -1],
    [1, 0, -1]
], dtype=float)

W = np.array([0.08, -0.05, 0.10, 0.07])
b = -0.40
y = 1.0
learning_rate = 0.05

# ==================================================
# QUESTION 1 - Input image
# ==================================================
print("\nQUESTION 1 - INPUT IMAGE")
print(X)
print("Image shape:", X.shape)
print("Rows:", X.shape[0])
print("Columns:", X.shape[1])

# ==================================================
# QUESTION 2 - Filter and output size
# ==================================================
print("\nQUESTION 2 - FILTER AND OUTPUT SIZE")
print("Filter:\n", F)

stride = 1
padding = 0

output_height = (X.shape[0] - F.shape[0] + 2 * padding) // stride + 1
output_width = (X.shape[1] - F.shape[1] + 2 * padding) // stride + 1

print("Expected feature-map size:",
      (output_height, output_width))

# ==================================================
# QUESTION 3 - Manual convolution
# ==================================================
print("\nQUESTION 3 - CONVOLUTION")

def convolution(image, filter_matrix):
    height = image.shape[0] - filter_matrix.shape[0] + 1
    width = image.shape[1] - filter_matrix.shape[1] + 1

    feature_map = np.zeros((height, width))

    for i in range(height):
        for j in range(width):
            patch = image[
                i:i + filter_matrix.shape[0],
                j:j + filter_matrix.shape[1]
            ]

            products = patch * filter_matrix
            feature_map[i, j] = np.sum(products)

    return feature_map

feature_map = convolution(X, F)

print("Feature map:\n", feature_map)
print("Feature-map shape:", feature_map.shape)

# ==================================================
# QUESTION 4 - Max pooling and maximum positions
# ==================================================
print("\nQUESTION 4 - MAX POOLING")

def max_pooling(feature_map):
    pool_size = 2
    pool_stride = 2

    height = feature_map.shape[0] // pool_stride
    width = feature_map.shape[1] // pool_stride

    pooled = np.zeros((height, width))
    max_positions = {}

    for i in range(height):
        for j in range(width):
            row = i * pool_stride
            col = j * pool_stride

            region = feature_map[
                row:row + pool_size,
                col:col + pool_size
            ]

            local_position = np.unravel_index(
                np.argmax(region), region.shape
            )

            max_row = row + local_position[0]
            max_col = col + local_position[1]

            pooled[i, j] = feature_map[max_row, max_col]
            max_positions[(i, j)] = (max_row, max_col)

    return pooled, max_positions

pooled, max_positions = max_pooling(feature_map)

print("Pooled feature map:\n", pooled)
print("Maximum positions:", max_positions)

# ==================================================
# QUESTION 5 - Flatten
# ==================================================
print("\nQUESTION 5 - FLATTEN")

flat = pooled.flatten()

print("Pooled map:\n", pooled)
print("Flattened vector:", flat)
print("Pooled shape:", pooled.shape)
print("Flattened shape:", flat.shape)

# ==================================================
# QUESTION 6 - Output neuron
# ==================================================
print("\nQUESTION 6 - OUTPUT NEURON")

z = np.sum(W * flat) + b

print("Weights:", W)
print("Bias:", b)
print("z =", z)

# ==================================================
# QUESTION 7 - Sigmoid prediction
# ==================================================
print("\nQUESTION 7 - SIGMOID")

def sigmoid(value):
    return 1 / (1 + np.exp(-value))

y_hat = sigmoid(z)

print(f"Prediction: {y_hat:.6f}")

# ==================================================
# QUESTION 8 - Squared loss
# ==================================================
print("\nQUESTION 8 - SQUARED LOSS")

loss = (y - y_hat) ** 2

print("Actual label:", y)
print("Prediction:", y_hat)
print("Loss:", loss)

# ==================================================
# QUESTION 9 - Loss derivative
# ==================================================
print("\nQUESTION 9 - LOSS DERIVATIVE")

dL_dyhat = 2 * (y_hat - y)

print("dL/dy_hat:", dL_dyhat)

# The gradient is negative because y_hat is less than y.

# ==================================================
# QUESTION 10 - Back through sigmoid
# ==================================================
print("\nQUESTION 10 - SIGMOID GRADIENT")

dyhat_dz = y_hat * (1 - y_hat)
dL_dz = dL_dyhat * dyhat_dz

print("dy_hat/dz:", dyhat_dz)
print("dL/dz:", dL_dz)

# ==================================================
# QUESTION 11 - Weight and bias gradients
# ==================================================
print("\nQUESTION 11 - WEIGHT AND BIAS GRADIENTS")

dW = dL_dz * flat
db = dL_dz

print("Weight gradients:", dW)
print("Bias gradient:", db)

# ==================================================
# QUESTION 12 - Gradients of flattened values
# ==================================================
print("\nQUESTION 12 - FLATTENED INPUT GRADIENTS")

dflat = dL_dz * W

print("Flattened gradients:", dflat)

# ==================================================
# QUESTION 13 - Reverse flattening
# ==================================================
print("\nQUESTION 13 - REVERSE FLATTENING")

dpooled = dflat.reshape(pooled.shape)

print("Pooled gradient matrix:\n", dpooled)

# ==================================================
# QUESTION 14 - Backprop through max pooling
# ==================================================
print("\nQUESTION 14 - MAX POOLING BACKPROPAGATION")

dfeature_map = np.zeros_like(feature_map)

for (i, j), (max_row, max_col) in max_positions.items():
    dfeature_map[max_row, max_col] = dpooled[i, j]

print("Feature-map gradient:\n", dfeature_map)

# ==================================================
# QUESTION 15 - Backprop through convolution
# ==================================================
print("\nQUESTION 15 - FILTER GRADIENT")

dF = np.zeros_like(F)

for i in range(dfeature_map.shape[0]):
    for j in range(dfeature_map.shape[1]):

        incoming_gradient = dfeature_map[i, j]

        if incoming_gradient != 0:
            patch = X[i:i + 3, j:j + 3]

            print(f"\nPatch at position ({i}, {j}):")
            print(patch)
            print("Incoming gradient:", incoming_gradient)

            dF += patch * incoming_gradient

print("\nFilter gradient dL/dF:\n", dF)

# ==================================================
# QUESTION 16 - Update parameters and test again
# ==================================================
print("\nQUESTION 16 - PARAMETER UPDATE")

F_new = F - learning_rate * dF
W_new = W - learning_rate * dW
b_new = b - learning_rate * db

print("Updated filter:\n", F_new)
print("Updated weights:", W_new)
print("Updated bias:", b_new)

# Run another complete forward pass
new_feature_map = convolution(X, F_new)
new_pooled, _ = max_pooling(new_feature_map)
new_flat = new_pooled.flatten()

new_z = np.sum(W_new * new_flat) + b_new
new_y_hat = sigmoid(new_z)
new_loss = (y - new_y_hat) ** 2

print("\nUpdated feature map:\n", new_feature_map)
print("Updated pooled map:\n", new_pooled)
print("Updated flattened vector:", new_flat)
print("New prediction:", new_y_hat)
print("New loss:", new_loss)

# The new loss is lower than the original loss.
