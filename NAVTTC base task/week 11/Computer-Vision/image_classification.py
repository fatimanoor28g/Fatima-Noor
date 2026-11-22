import numpy as np

# Sample image feature vectors (not real image pixels)
images = np.array([
    [0.9, 0.1, 0.1],
    [0.1, 0.8, 0.1],
    [0.1, 0.1, 0.9],
    [0.8, 0.2, 0.1]
])

labels = ["Red", "Green", "Blue", "Red"]

print("IMAGE CLASSIFICATION DEMO")

for i, image in enumerate(images):

    predicted_index = np.argmax(image)

    classes = ["Red", "Green", "Blue"]

    prediction = classes[predicted_index]

    print(
        f"Image {i+1}: "
        f"Predicted = {prediction}, "
        f"Expected = {labels[i]}"
    )