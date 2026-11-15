
import os
import numpy as np
from PIL import Image

# ==========================================
# 1. SETTINGS
# ==========================================

np.random.seed(42)

IMAGE_SIZE = (32, 32)
EPOCHS = 1000

DENSE_LEARNING_RATE = 0.05
CONV_LEARNING_RATE = 0.01

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ==========================================
# 2. INITIAL CONVOLUTION FILTERS
# ==========================================

filter1 = np.array([
    [-1, 0, 1],
    [-1, 0, 1],
    [-1, 0, 1]
], dtype=float)

filter2 = np.array([
    [-1, -1, -1],
    [ 0,  0,  0],
    [ 1,  1,  1]
], dtype=float)


# ==========================================
# 3. LOAD IMAGE
# ==========================================

def load_image(image_path):
    image = Image.open(image_path).convert("L")
    image = image.resize(IMAGE_SIZE)

    return np.asarray(image, dtype=float) / 255.0


# ==========================================
# 4. CONVOLUTION FORWARD PASS
# ==========================================

def convolution(image, kernel):
    height, width = image.shape
    kh, kw = kernel.shape

    output = np.zeros(
        (height - kh + 1, width - kw + 1)
    )

    for i in range(output.shape[0]):
        for j in range(output.shape[1]):
            region = image[i:i + kh, j:j + kw]
            output[i, j] = np.sum(region * kernel)

    return output


# ==========================================
# 5. MAX POOLING FORWARD PASS
# ==========================================

def max_pooling(feature_map):
    height, width = feature_map.shape

    pooled = np.zeros((height // 2, width // 2))
    max_positions = np.zeros(
        pooled.shape, dtype=int
    )

    for i in range(pooled.shape[0]):
        for j in range(pooled.shape[1]):

            region = feature_map[
                i * 2:i * 2 + 2,
                j * 2:j * 2 + 2
            ]

            max_positions[i, j] = np.argmax(region)
            pooled[i, j] = np.max(region)

    return pooled, max_positions


# ==========================================
# 6. MAX POOLING BACKWARD PASS
# ==========================================

def max_pooling_backward(gradient, max_positions):
    output_gradient = np.zeros((30, 30))

    for i in range(gradient.shape[0]):
        for j in range(gradient.shape[1]):

            position = max_positions[i, j]

            row_offset = position // 2
            col_offset = position % 2

            output_gradient[
                i * 2 + row_offset,
                j * 2 + col_offset
            ] = gradient[i, j]

    return output_gradient


# ==========================================
# 7. LOAD THE 10 IMAGES
# ==========================================

images = []
labels = []
image_names = []

for category, label in [("cat", 1), ("dog", 0)]:

    for number in range(1, 6):

        image_name = f"{category}{number}.jpg"

        image_path = os.path.join(
            BASE_DIR, "dataset", category, image_name
        )

        if not os.path.exists(image_path):
            raise FileNotFoundError(
                f"Image not found: {image_path}"
            )

        images.append(load_image(image_path))
        labels.append(label)
        image_names.append(image_name)

images = np.array(images)
labels = np.array(labels, dtype=float)

print("Images loaded:", len(images))
print("Image shape:", images[0].shape)


# ==========================================
# 8. DENSE LAYER INITIALIZATION
# ==========================================

# Two pooled feature maps:
# 15 x 15 + 15 x 15 = 450 features

weights = np.random.normal(0, 0.01, 450)
bias = 0.0


# ==========================================
# 9. COMPLETE CNN FORWARD PASS
# ==========================================

def forward_pass(image, kernel1, kernel2, weights, bias):

    # Convolution
    conv1 = convolution(image, kernel1)
    conv2 = convolution(image, kernel2)

    # ReLU
    relu1 = np.maximum(0, conv1)
    relu2 = np.maximum(0, conv2)

    # Max pooling
    pool1, positions1 = max_pooling(relu1)
    pool2, positions2 = max_pooling(relu2)

    # Flatten and concatenate
    features = np.concatenate([
        pool1.flatten(),
        pool2.flatten()
    ])

    # Dense layer
    z = np.dot(weights, features) + bias

    # Sigmoid
    probability = 1.0 / (
        1.0 + np.exp(-np.clip(z, -500, 500))
    )

    cache = (
        image, conv1, conv2, relu1, relu2,
        positions1, positions2, features
    )

    return probability, cache


# ==========================================
# 10. COMPLETE BACKPROPAGATION
# ==========================================

def backward_pass(cache, probability, label, weights):

    (
        image, conv1, conv2, relu1, relu2,
        positions1, positions2, features
    ) = cache

    # Binary cross-entropy + sigmoid derivative
    d_z = probability - label

    # Dense layer gradients
    d_weights = features * d_z
    d_bias = d_z

    # Gradient flowing back into flattened features
    d_features = weights * d_z

    # Split gradients for both feature maps
    d_pool1 = d_features[:225].reshape(15, 15)
    d_pool2 = d_features[225:].reshape(15, 15)

    # Backward through max pooling
    d_relu1 = max_pooling_backward(
        d_pool1, positions1
    )

    d_relu2 = max_pooling_backward(
        d_pool2, positions2
    )

    # Backward through ReLU
    d_conv1 = d_relu1 * (conv1 > 0)
    d_conv2 = d_relu2 * (conv2 > 0)

    # Gradients for convolution filters
    d_filter1 = np.zeros((3, 3))
    d_filter2 = np.zeros((3, 3))

    for i in range(30):
        for j in range(30):

            image_region = image[i:i + 3, j:j + 3]

            d_filter1 += image_region * d_conv1[i, j]
            d_filter2 += image_region * d_conv2[i, j]

    return (
        d_weights, d_bias,
        d_filter1, d_filter2
    )


# ==========================================
# 11. TRAINING LOOP
# ==========================================

for epoch in range(EPOCHS):

    total_loss = 0.0

    # Batch gradients: accumulate before updating
    total_dw = np.zeros_like(weights)
    total_db = 0.0
    total_df1 = np.zeros((3, 3))
    total_df2 = np.zeros((3, 3))

    for image, label in zip(images, labels):

        # Forward pass
        probability, cache = forward_pass(
            image, filter1, filter2, weights, bias
        )

        # Binary cross-entropy loss
        p = np.clip(probability, 1e-7, 1 - 1e-7)

        loss = -(
            label * np.log(p)
            + (1 - label) * np.log(1 - p)
        )

        total_loss += loss

        # Backpropagation
        dw, db, df1, df2 = backward_pass(
            cache, probability, label, weights
        )

        total_dw += dw
        total_db += db
        total_df1 += df1
        total_df2 += df2

    # Average gradients across all 10 images
    total_dw /= len(images)
    total_db /= len(images)
    total_df1 /= len(images)
    total_df2 /= len(images)

    # Update dense weights and bias
    weights -= DENSE_LEARNING_RATE * total_dw
    bias -= DENSE_LEARNING_RATE * total_db

    # Update convolution filters too
    filter1 -= CONV_LEARNING_RATE * total_df1
    filter2 -= CONV_LEARNING_RATE * total_df2

    if (epoch + 1) % 100 == 0:
        print(
            f"Epoch {epoch + 1}: "
            f"Average Loss = {total_loss / len(images):.6f}"
        )


# ==========================================
# 12. FINAL RESULTS
# ==========================================

print("\n--- FINAL TRAINING RESULTS ---")

correct = 0
final_loss = 0.0
results = []

for image, label, name in zip(images, labels, image_names):

    probability, _ = forward_pass(
        image, filter1, filter2, weights, bias
    )

    predicted_label = 1 if probability >= 0.5 else 0

    actual = "Cat" if label == 1 else "Dog"
    predicted = "Cat" if predicted_label == 1 else "Dog"

    p = np.clip(probability, 1e-7, 1 - 1e-7)

    loss = -(
        label * np.log(p)
        + (1 - label) * np.log(1 - p)
    )

    final_loss += loss

    is_correct = predicted_label == label

    if is_correct:
        correct += 1

    line = (
        f"{name:12} Actual: {actual:4} "
        f"Probability: {probability:.4f} "
        f"Predicted: {predicted:4} "
        f"Correct: {is_correct}"
    )

    print(line)
    results.append(line)

accuracy = (correct / len(images)) * 100

print(f"\nFinal Average Loss: {final_loss / len(images):.6f}")
print(f"Correct Predictions: {correct}/{len(images)}")
print(f"Training Accuracy: {accuracy:.2f}%")

print("\nUpdated Filter 1:")
print(filter1)

print("\nUpdated Filter 2:")
print(filter2)

with open(
    os.path.join(BASE_DIR, "results.txt"),
    "w",
    encoding="utf-8"
) as file:

    file.write("CNN Training Results\n\n")
    file.write("\n".join(results))
    file.write(f"\n\nFinal Average Loss: {final_loss / len(images):.6f}")
    file.write(f"\nTraining Accuracy: {accuracy:.2f}%")
    file.write("\n\nUpdated Filter 1:\n")
    file.write(np.array2string(filter1))
    file.write("\n\nUpdated Filter 2:\n")
    file.write(np.array2string(filter2))

print("\nResults saved to results.txt")
print("Complete CNN training finished!")
