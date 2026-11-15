
import numpy as np

# Task 1: 6 x 6 Grayscale Image
image = np.array([
    [1, 2, 3, 2, 1, 0],
    [2, 4, 5, 4, 2, 1],
    [3, 5, 6, 5, 3, 2],
    [2, 4, 5, 4, 2, 1],
    [1, 2, 3, 2, 1, 0],
    [0, 1, 2, 1, 0, 1]
])

# Filters
filter1 = np.array([
    [-1, 0, 1],
    [-1, 0, 1],
    [-1, 0, 1]
])

filter2 = np.array([
    [-1, -1, -1],
    [ 0,  0,  0],
    [ 1,  1,  1]
])

print("Image:\n", image)
print("\nFilter 1:\n", filter1)
print("\nFilter 2:\n", filter2)


# Task 2: Convolution
def convolution(image, kernel):
    h, w = image.shape
    kh, kw = kernel.shape

    output = np.zeros((h - kh + 1, w - kw + 1))

    for i in range(output.shape[0]):
        for j in range(output.shape[1]):
            region = image[i:i+kh, j:j+kw]
            output[i, j] = np.sum(region * kernel)

    return output


feature1 = convolution(image, filter1)
feature2 = convolution(image, filter2)

print("\nFeature Map 1:\n", feature1)
print("Feature Map 1 Shape:", feature1.shape)

print("\nFeature Map 2:\n", feature2)
print("Feature Map 2 Shape:", feature2.shape)


# Task 3: ReLU
relu1 = np.maximum(0, feature1)
relu2 = np.maximum(0, feature2)

print("\nReLU Map 1:\n", relu1)
print("\nReLU Map 2:\n", relu2)


# Task 4: Max Pooling
def max_pooling(matrix):
    h, w = matrix.shape
    pooled = np.zeros((h // 2, w // 2))

    for i in range(0, h, 2):
        for j in range(0, w, 2):
            pooled[i // 2, j // 2] = np.max(
                matrix[i:i+2, j:j+2]
            )

    return pooled


pool1 = max_pooling(relu1)
pool2 = max_pooling(relu2)

print("\nPooled Map 1:\n", pool1)
print("Pooled Map 1 Shape:", pool1.shape)

print("\nPooled Map 2:\n", pool2)
print("Pooled Map 2 Shape:", pool2.shape)


# Task 5: Flatten
flat1 = pool1.flatten()
flat2 = pool2.flatten()

feature_vector = np.concatenate((flat1, flat2))

print("\nFlattened Map 1:", flat1)
print("Flattened Map 2:", flat2)
print("Feature Vector:", feature_vector)
print("Feature Vector Shape:", feature_vector.shape)


# Task 6: Dense Layer
weights = np.array([0.1] * 8, dtype=float)
bias = -0.5

# Cat = 1, Dog = 0
true_label = 1

learning_rate = 0.01
epochs = 100
epsilon = 1e-7


# Task 7: Training Loop and Backpropagation
print("\n--- Training Started ---")

for epoch in range(epochs):

    # Forward Pass
    dense_output = np.dot(feature_vector, weights) + bias

    probability = 1 / (1 + np.exp(-dense_output))

    p = np.clip(probability, epsilon, 1 - epsilon)

    loss = -(
        true_label * np.log(p)
        + (1 - true_label) * np.log(1 - p)
    )

    # Backpropagation
    dL_dz = probability - true_label

    dL_dweights = feature_vector * dL_dz

    dL_dbias = dL_dz

    # Update Weights and Bias
    weights = weights - learning_rate * dL_dweights

    bias = bias - learning_rate * dL_dbias

    if (epoch + 1) % 10 == 0:
        print(
            f"Epoch {epoch + 1}: "
            f"Probability = {probability:.6f}, "
            f"Loss = {loss:.6f}"
        )


# Task 8: Final Prediction
dense_output = np.dot(feature_vector, weights) + bias

probability = 1 / (1 + np.exp(-dense_output))

prediction = 1 if probability >= 0.5 else 0

predicted_class = "Cat" if prediction == 1 else "Dog"

p = np.clip(probability, epsilon, 1 - epsilon)

final_loss = -(
    true_label * np.log(p)
    + (1 - true_label) * np.log(1 - p)
)

print("\n--- Final Results ---")
print("Final Dense Output:", dense_output)
print("Final Probability:", probability)
print("Predicted Class:", predicted_class)
print("True Label:", true_label)
print("Final Loss:", final_loss)
print("Final Weights:", weights)
print("Final Bias:", bias)
