
import numpy as np

# Step 1: Original 5x5 Image
image = np.array([
    [1, 2, 0, 1, 0],
    [0, 1, 3, 1, 2],
    [1, 0, 2, 4, 1],
    [2, 1, 0, 1, 3],
    [0, 2, 1, 0, 1]
])

# Step 2: Convolution Filter (2x2)
filter_ = np.array([
    [1, 0],
    [0, 1]
])

print("Original Image:")
print(image)

print("\nConvolution Filter:")
print(filter_)
# Step 3: Convolution
feature_map = np.zeros((4, 4), dtype=int)

for i in range(4):
    for j in range(4):
        patch = image[i:i+2, j:j+2]
        value = np.sum(patch * filter_)
        feature_map[i, j] = value

print("\nFeature Map:")
print(feature_map)
# Step 4: Max Pooling
pooled = np.zeros((2, 2), dtype=int)

for i in range(2):
    for j in range(2):
        patch = feature_map[i*2:i*2+2, j*2:j*2+2]
        pooled[i, j] = np.max(patch)

print("\nPooled Feature Map:")
print(pooled)
# Step 5: Flattening
flattened = pooled.flatten()

print("\nFlattened Vector:")
print(flattened)
# Step 6: Dense Layer
weights = np.array([0.1, 0.1, 0.1, 0.1])
bias = -2

z = np.sum(flattened * weights) + bias

# Step 7: Sigmoid
prediction = 1 / (1 + np.exp(-z))

print("\nZ value:", z)
print("Prediction:", prediction)
# Step 8: Loss Calculation
y = 1

loss = (y - prediction) ** 2

print("\nActual Target:", y)
print("Loss:", loss)
# Step 9: Backpropagation

dL_d_prediction = 2 * (prediction - y)

d_prediction_dz = prediction * (1 - prediction)

dL_dz = dL_d_prediction * d_prediction_dz

print("\nBackward Pass:")
print("dL/d_prediction:", dL_d_prediction)
print("d_prediction/dz:", d_prediction_dz)
print("dL/dz:", dL_dz)
# Step 10: Weight Gradients
dL_dweights = dL_dz * flattened

dL_dbias = dL_dz

print("\nWeight Gradients:")
print(dL_dweights)

print("Bias Gradient:", dL_dbias)


# Step 11: Update Weights
learning_rate = 0.1

weights = weights - learning_rate * dL_dweights
bias = bias - learning_rate * dL_dbias

print("\nUpdated Weights:")
print(weights)

print("Updated Bias:", bias)
# Step 12: Gradient through Max Pooling
pooled_gradient = np.full((2, 2), dL_dz * 0.1)

# Step 13: Send gradients only to maximum positions
feature_gradient = np.zeros((4, 4), dtype=float)

feature_gradient[0, 1] = pooled_gradient[0, 0]
feature_gradient[1, 2] = pooled_gradient[0, 1]
feature_gradient[3, 0] = pooled_gradient[1, 0]
feature_gradient[2, 3] = pooled_gradient[1, 1]

print("\nGradient for Feature Map:")
print(feature_gradient)
# Step 13: Filter Gradient

filter_gradient = np.zeros((2, 2), dtype=float)

for i in range(4):
    for j in range(4):
        patch = image[i:i+2, j:j+2]
        filter_gradient += feature_gradient[i, j] * patch

print("\nFilter Gradient:")
print(filter_gradient)

# Step 14: Update Filter

learning_rate = 0.1

filter_ = filter_ - learning_rate * filter_gradient

print("\nUpdated Filter:")
print(filter_)
# Final Summary
print("\n===== FINAL SUMMARY =====")
print("Feature Map:")
print(feature_map)

print("\nPooled Map:")
print(pooled)

print("\nFlattened Vector:")
print(flattened)

print("\nPrediction:", prediction)
print("Loss:", loss)

print("\nUpdated Weights:")
print(weights)

print("Updated Bias:", bias)

print("\nUpdated Filter:")
print(filter_)
# Training Information
epochs = 10
learning_rate = 0.1

print("\nTraining Setup")
print("Epochs:", epochs)
print("Learning Rate:", learning_rate)
# Simple Training Loop

train_weight = 0.1
train_bias = -2
target = 1

for epoch in range(epochs):
    z = np.sum(flattened * train_weight) + train_bias
    prediction = 1 / (1 + np.exp(-z))
    loss = (target - prediction) ** 2

    dL_dprediction = 2 * (prediction - target)
    dprediction_dz = prediction * (1 - prediction)
    dL_dz = dL_dprediction * dprediction_dz

    dL_dweight = dL_dz * np.sum(flattened)
    dL_dbias = dL_dz

    train_weight -= learning_rate * dL_dweight
    train_bias -= learning_rate * dL_dbias

    print("Epoch:", epoch + 1, "Loss:", loss)

print("Final weight:", train_weight)
print("Final bias:", train_bias)
# Final Prediction After Training
z = np.sum(flattened * train_weight) + train_bias
final_prediction = 1 / (1 + np.exp(-z))

print("Final Prediction:", final_prediction)

# Final Loss After Training
final_loss = (target - final_prediction) ** 2

print("Final Loss:", final_loss)
# Accuracy
predicted_class = 1 if final_prediction >= 0.5 else 0

accuracy = 100 if predicted_class == target else 0

print("Predicted Class:", predicted_class)
print("Accuracy:", accuracy, "%")
