# ================================================================
# CNN FORWARD PASS WITH DIFFERENT STRIDES
# Binary Classification Example: Cat = 1, Dog = 0
#
# We compare 4 cases:
#
# 1. Convolution stride = 1, Pooling stride = 1
# 2. Convolution stride = 1, Pooling stride = 2
# 3. Convolution stride = 2, Pooling stride = 1
# 4. Convolution stride = 2, Pooling stride = 2
#
# No custom functions are used.
# Everything is written step by step for beginner understanding.
# ================================================================

import numpy as np


# ================================================================
# STEP 1: INPUT IMAGE
# ================================================================
# Same 6 x 6 grayscale image used in the lecture.

image = np.array([
    [0, 0, 1, 1, 0, 0],
    [0, 1, 2, 2, 1, 0],
    [1, 2, 3, 3, 2, 1],
    [1, 2, 3, 3, 2, 1],
    [0, 1, 2, 2, 1, 0],
    [0, 0, 1, 1, 0, 0]
], dtype=float)

print("=" * 70)
print("INPUT IMAGE")
print("=" * 70)
print(image)


# ================================================================
# STEP 2: TWO 3 x 3 FILTERS
# ================================================================

# Filter 1 mainly detects vertical edge changes.
filter_1 = np.array([
    [1, 0, -1],
    [1, 0, -1],
    [1, 0, -1]
], dtype=float)

# Filter 2 mainly detects horizontal edge changes.
filter_2 = np.array([
    [ 1,  1,  1],
    [ 0,  0,  0],
    [-1, -1, -1]
], dtype=float)

print("\nFILTER 1: Vertical Edge Filter")
print(filter_1)

print("\nFILTER 2: Horizontal Edge Filter")
print(filter_2)


# ================================================================
# CLASSIFICATION SETTINGS
# ================================================================

# We say the current image is a CAT.
# Cat = 1
# Dog = 0
actual_label = 1.0

# For easy comparison, every flattened pooled feature uses
# the same dense weight value.
#
# The number of pooled features changes when stride changes.
# Therefore we create the required number of dense weights
# separately for every case.
dense_weight_value = 0.02
dense_bias = -0.50


# ================================================================
# CASE 1
# CONVOLUTION STRIDE = 1
# POOLING STRIDE = 1
# ================================================================

print("\n\n" + "=" * 70)
print("CASE 1: CONV STRIDE = 1, POOL STRIDE = 1")
print("=" * 70)

conv_stride = 1

# Output size:
# ((6 - 3) // 1) + 1 = 4
conv_output_size = ((image.shape[0] - filter_1.shape[0]) // conv_stride) + 1

feature_map_1_s1 = np.zeros((conv_output_size, conv_output_size))
feature_map_2_s1 = np.zeros((conv_output_size, conv_output_size))

# Convolution with Filter 1 and Filter 2.
for row in range(conv_output_size):
    for col in range(conv_output_size):

        start_row = row * conv_stride
        start_col = col * conv_stride

        patch = image[
            start_row:start_row + 3,
            start_col:start_col + 3
        ]

        feature_map_1_s1[row, col] = np.sum(patch * filter_1)
        feature_map_2_s1[row, col] = np.sum(patch * filter_2)

print("\nFeature Map from Filter 1:")
print(feature_map_1_s1)

print("\nFeature Map from Filter 2:")
print(feature_map_2_s1)


# ReLU
relu_1_s1 = np.maximum(0, feature_map_1_s1)
relu_2_s1 = np.maximum(0, feature_map_2_s1)

print("\nAfter ReLU - Filter 1:")
print(relu_1_s1)

print("\nAfter ReLU - Filter 2:")
print(relu_2_s1)


# Max Pooling
pool_size = 2
pool_stride = 1

# Pooling output size:
# ((4 - 2) // 1) + 1 = 3
pool_output_size = ((relu_1_s1.shape[0] - pool_size) // pool_stride) + 1

pool_1_case1 = np.zeros((pool_output_size, pool_output_size))
pool_2_case1 = np.zeros((pool_output_size, pool_output_size))

for row in range(pool_output_size):
    for col in range(pool_output_size):

        start_row = row * pool_stride
        start_col = col * pool_stride

        pool_patch_1 = relu_1_s1[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_patch_2 = relu_2_s1[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_1_case1[row, col] = np.max(pool_patch_1)
        pool_2_case1[row, col] = np.max(pool_patch_2)

print("\nPooled Map from Filter 1:")
print(pool_1_case1)

print("\nPooled Map from Filter 2:")
print(pool_2_case1)


# Flatten both pooled maps and combine them.
flat_case1 = np.concatenate([
    pool_1_case1.flatten(),
    pool_2_case1.flatten()
])

print("\nCombined Flattened Features:")
print(flat_case1)


# Dense layer
dense_weights_case1 = np.full(flat_case1.shape, dense_weight_value)

dense_z_case1 = np.sum(flat_case1 * dense_weights_case1) + dense_bias

# Sigmoid prediction
prediction_case1 = 1 / (1 + np.exp(-dense_z_case1))

# Squared loss
squared_loss_case1 = (prediction_case1 - actual_label) ** 2

# Binary Cross Entropy loss
bce_loss_case1 = -(
    actual_label * np.log(prediction_case1 + 1e-12)
    +
    (1 - actual_label) * np.log(1 - prediction_case1 + 1e-12)
)

print("\nDense z =", round(dense_z_case1, 4))
print("Prediction =", round(prediction_case1, 4))
print("Squared Loss =", round(squared_loss_case1, 4))
print("BCE Loss =", round(bce_loss_case1, 4))


# ================================================================
# CASE 2
# CONVOLUTION STRIDE = 1
# POOLING STRIDE = 2
# ================================================================

print("\n\n" + "=" * 70)
print("CASE 2: CONV STRIDE = 1, POOL STRIDE = 2")
print("=" * 70)

# Convolution stride is still 1.
# Therefore we reuse the same ReLU feature maps from Case 1.

pool_stride = 2

# Pooling output size:
# ((4 - 2) // 2) + 1 = 2
pool_output_size = ((relu_1_s1.shape[0] - pool_size) // pool_stride) + 1

pool_1_case2 = np.zeros((pool_output_size, pool_output_size))
pool_2_case2 = np.zeros((pool_output_size, pool_output_size))

for row in range(pool_output_size):
    for col in range(pool_output_size):

        start_row = row * pool_stride
        start_col = col * pool_stride

        pool_patch_1 = relu_1_s1[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_patch_2 = relu_2_s1[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_1_case2[row, col] = np.max(pool_patch_1)
        pool_2_case2[row, col] = np.max(pool_patch_2)

print("\nPooled Map from Filter 1:")
print(pool_1_case2)

print("\nPooled Map from Filter 2:")
print(pool_2_case2)

flat_case2 = np.concatenate([
    pool_1_case2.flatten(),
    pool_2_case2.flatten()
])

print("\nCombined Flattened Features:")
print(flat_case2)

dense_weights_case2 = np.full(flat_case2.shape, dense_weight_value)

dense_z_case2 = np.sum(flat_case2 * dense_weights_case2) + dense_bias

prediction_case2 = 1 / (1 + np.exp(-dense_z_case2))

squared_loss_case2 = (prediction_case2 - actual_label) ** 2

bce_loss_case2 = -(
    actual_label * np.log(prediction_case2 + 1e-12)
    +
    (1 - actual_label) * np.log(1 - prediction_case2 + 1e-12)
)

print("\nDense z =", round(dense_z_case2, 4))
print("Prediction =", round(prediction_case2, 4))
print("Squared Loss =", round(squared_loss_case2, 4))
print("BCE Loss =", round(bce_loss_case2, 4))


# ================================================================
# CASE 3
# CONVOLUTION STRIDE = 2
# POOLING STRIDE = 1
# ================================================================

print("\n\n" + "=" * 70)
print("CASE 3: CONV STRIDE = 2, POOL STRIDE = 1")
print("=" * 70)

conv_stride = 2

# Convolution output size:
# ((6 - 3) // 2) + 1 = 2
conv_output_size = ((image.shape[0] - filter_1.shape[0]) // conv_stride) + 1

feature_map_1_s2 = np.zeros((conv_output_size, conv_output_size))
feature_map_2_s2 = np.zeros((conv_output_size, conv_output_size))

for row in range(conv_output_size):
    for col in range(conv_output_size):

        start_row = row * conv_stride
        start_col = col * conv_stride

        patch = image[
            start_row:start_row + 3,
            start_col:start_col + 3
        ]

        feature_map_1_s2[row, col] = np.sum(patch * filter_1)
        feature_map_2_s2[row, col] = np.sum(patch * filter_2)

print("\nFeature Map from Filter 1:")
print(feature_map_1_s2)

print("\nFeature Map from Filter 2:")
print(feature_map_2_s2)


# ReLU
relu_1_s2 = np.maximum(0, feature_map_1_s2)
relu_2_s2 = np.maximum(0, feature_map_2_s2)

print("\nAfter ReLU - Filter 1:")
print(relu_1_s2)

print("\nAfter ReLU - Filter 2:")
print(relu_2_s2)


# Pooling
pool_stride = 1

# Feature map is 2 x 2.
# Pool size is also 2 x 2.
#
# ((2 - 2) // 1) + 1 = 1
pool_output_size = ((relu_1_s2.shape[0] - pool_size) // pool_stride) + 1

pool_1_case3 = np.zeros((pool_output_size, pool_output_size))
pool_2_case3 = np.zeros((pool_output_size, pool_output_size))

for row in range(pool_output_size):
    for col in range(pool_output_size):

        start_row = row * pool_stride
        start_col = col * pool_stride

        pool_patch_1 = relu_1_s2[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_patch_2 = relu_2_s2[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_1_case3[row, col] = np.max(pool_patch_1)
        pool_2_case3[row, col] = np.max(pool_patch_2)

print("\nPooled Map from Filter 1:")
print(pool_1_case3)

print("\nPooled Map from Filter 2:")
print(pool_2_case3)

flat_case3 = np.concatenate([
    pool_1_case3.flatten(),
    pool_2_case3.flatten()
])

print("\nCombined Flattened Features:")
print(flat_case3)

dense_weights_case3 = np.full(flat_case3.shape, dense_weight_value)

dense_z_case3 = np.sum(flat_case3 * dense_weights_case3) + dense_bias

prediction_case3 = 1 / (1 + np.exp(-dense_z_case3))

squared_loss_case3 = (prediction_case3 - actual_label) ** 2

bce_loss_case3 = -(
    actual_label * np.log(prediction_case3 + 1e-12)
    +
    (1 - actual_label) * np.log(1 - prediction_case3 + 1e-12)
)

print("\nDense z =", round(dense_z_case3, 4))
print("Prediction =", round(prediction_case3, 4))
print("Squared Loss =", round(squared_loss_case3, 4))
print("BCE Loss =", round(bce_loss_case3, 4))


# ================================================================
# CASE 4
# CONVOLUTION STRIDE = 2
# POOLING STRIDE = 2
# ================================================================

print("\n\n" + "=" * 70)
print("CASE 4: CONV STRIDE = 2, POOL STRIDE = 2")
print("=" * 70)

# Reuse the stride-2 convolution feature maps.
pool_stride = 2

# Feature map is 2 x 2 and pool is 2 x 2.
#
# ((2 - 2) // 2) + 1 = 1
#
# So pooling stride 1 and stride 2 both produce one value
# in this particular case.
pool_output_size = ((relu_1_s2.shape[0] - pool_size) // pool_stride) + 1

pool_1_case4 = np.zeros((pool_output_size, pool_output_size))
pool_2_case4 = np.zeros((pool_output_size, pool_output_size))

for row in range(pool_output_size):
    for col in range(pool_output_size):

        start_row = row * pool_stride
        start_col = col * pool_stride

        pool_patch_1 = relu_1_s2[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_patch_2 = relu_2_s2[
            start_row:start_row + 2,
            start_col:start_col + 2
        ]

        pool_1_case4[row, col] = np.max(pool_patch_1)
        pool_2_case4[row, col] = np.max(pool_patch_2)

print("\nPooled Map from Filter 1:")
print(pool_1_case4)

print("\nPooled Map from Filter 2:")
print(pool_2_case4)

flat_case4 = np.concatenate([
    pool_1_case4.flatten(),
    pool_2_case4.flatten()
])

print("\nCombined Flattened Features:")
print(flat_case4)

dense_weights_case4 = np.full(flat_case4.shape, dense_weight_value)

dense_z_case4 = np.sum(flat_case4 * dense_weights_case4) + dense_bias

prediction_case4 = 1 / (1 + np.exp(-dense_z_case4))

squared_loss_case4 = (prediction_case4 - actual_label) ** 2

bce_loss_case4 = -(
    actual_label * np.log(prediction_case4 + 1e-12)
    +
    (1 - actual_label) * np.log(1 - prediction_case4 + 1e-12)
)

print("\nDense z =", round(dense_z_case4, 4))
print("Prediction =", round(prediction_case4, 4))
print("Squared Loss =", round(squared_loss_case4, 4))
print("BCE Loss =", round(bce_loss_case4, 4))


# ================================================================
# FINAL COMPARISON OF ALL 4 OUTCOMES
# ================================================================

print("\n\n" + "=" * 70)
print("FINAL LOSS COMPARISON")
print("=" * 70)

print("\nActual Label = 1 (Cat)")

print("\nCase 1: Conv S=1, Pool S=1")
print("Prediction   =", round(prediction_case1, 4))
print("Squared Loss =", round(squared_loss_case1, 4))
print("BCE Loss     =", round(bce_loss_case1, 4))

print("\nCase 2: Conv S=1, Pool S=2")
print("Prediction   =", round(prediction_case2, 4))
print("Squared Loss =", round(squared_loss_case2, 4))
print("BCE Loss     =", round(bce_loss_case2, 4))

print("\nCase 3: Conv S=2, Pool S=1")
print("Prediction   =", round(prediction_case3, 4))
print("Squared Loss =", round(squared_loss_case3, 4))
print("BCE Loss     =", round(bce_loss_case3, 4))

print("\nCase 4: Conv S=2, Pool S=2")
print("Prediction   =", round(prediction_case4, 4))
print("Squared Loss =", round(squared_loss_case4, 4))
print("BCE Loss     =", round(bce_loss_case4, 4))


# ================================================================
# IMPORTANT STUDENT OBSERVATION
# ================================================================

print("\n" + "=" * 70)
print("IMPORTANT OBSERVATION")
print("=" * 70)

print("""
1. Stride 1 checks more positions, so it keeps more spatial information.

2. Stride 2 skips positions, so its feature map is smaller.

3. Pooling stride 1 creates overlapping pooling windows.

4. Pooling stride 2 jumps farther and produces a smaller pooled map.

5. In Case 3 and Case 4, convolution stride 2 already creates a 2 x 2
   feature map.

6. Because our pooling window is also 2 x 2, both pooling stride 1 and
   pooling stride 2 can only make ONE pooling window.

7. Therefore Case 3 and Case 4 produce the same pooled values and the
   same loss in this particular example.

8. This is not an error. It happens because the feature map is already
   the same size as the pooling window.
""")
