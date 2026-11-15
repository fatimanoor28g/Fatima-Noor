"""
Linear Regression with Gradient Descent

This file contains:

1. Gradient Descent WITHOUT vectorization
2. Gradient Descent WITH vectorization
3. Execution time comparison

Install:
    pip install numpy

Run:
    python linear_regression_vectorized_vs_non_vectorized_with_time.py
"""

import time
import numpy as np


# ============================================================
# PART 1: SMALL DATASET FOR EASY UNDERSTANDING
# ============================================================

# x = study hours
# y = actual exam score

x = np.array([1.0, 2.0, 3.0])

y = np.array([3.0, 5.0, 7.0])


# Number of training rows

n = len(x)


# Learning rate

learning_rate = 0.1


# Number of Gradient Descent iterations

iterations = 500


print("====================================")
print("SMALL TEACHING DATASET")
print("====================================")

print("x =", x)

print("Actual y =", y)


# ============================================================
# PART 2: WITHOUT VECTORIZATION
# ============================================================

def gradient_descent_without_vectorization(
    x,
    y,
    learning_rate,
    iterations
):
    """
    Gradient Descent using Python loops.

    Each training row is processed separately.
    """

    n = len(x)

    # Starting model parameters

    w = 0.0

    b = 0.0


    for iteration in range(iterations):

        # Store total gradient contributions

        dw_sum = 0.0

        db_sum = 0.0


        # ----------------------------------------
        # Process one training row at a time
        # ----------------------------------------

        for i in range(n):

            # Model prediction
            #
            # y_hat = w*x + b

            y_hat = w * x[i] + b


            # Error
            #
            # error = prediction - actual

            error = y_hat - y[i]


            # Contribution to dw
            #
            # error * x

            dw_sum += error * x[i]


            # Contribution to db
            #
            # error

            db_sum += error


        # ----------------------------------------
        # Average gradients
        # ----------------------------------------

        dw = dw_sum / n

        db = db_sum / n


        # ----------------------------------------
        # Gradient Descent update
        # ----------------------------------------

        w = w - learning_rate * dw

        b = b - learning_rate * db


    return w, b


# ============================================================
# PART 3: WITH VECTORIZATION
# ============================================================

def gradient_descent_with_vectorization(
    x,
    y,
    learning_rate,
    iterations
):
    """
    Gradient Descent using NumPy vectorization.

    All training rows are calculated together.
    """

    n = len(x)

    # Starting model parameters

    w = 0.0

    b = 0.0


    for iteration in range(iterations):

        # ----------------------------------------
        # Predict all rows together
        # ----------------------------------------

        predictions = w * x + b


        # ----------------------------------------
        # Calculate all errors together
        # ----------------------------------------

        errors = predictions - y


        # ----------------------------------------
        # Calculate gradients
        # ----------------------------------------

        # dw = average(error * x)

        dw = np.mean(errors * x)


        # db = average(error)

        db = np.mean(errors)


        # ----------------------------------------
        # Gradient Descent update
        # ----------------------------------------

        w = w - learning_rate * dw

        b = b - learning_rate * db


    return w, b


# ============================================================
# PART 4: TRAIN BOTH ON THE SMALL DATASET
# ============================================================

w_loop, b_loop = gradient_descent_without_vectorization(
    x,
    y,
    learning_rate,
    iterations
)


w_vector, b_vector = gradient_descent_with_vectorization(
    x,
    y,
    learning_rate,
    iterations
)


print("\nWITHOUT VECTORIZATION")

print("w =", round(w_loop, 4))

print("b =", round(b_loop, 4))

print(
    f"Model: y_hat = {w_loop:.4f}x + {b_loop:.4f}"
)


print("\nWITH VECTORIZATION")

print("w =", round(w_vector, 4))

print("b =", round(b_vector, 4))

print(
    f"Model: y_hat = {w_vector:.4f}x + {b_vector:.4f}"
)


# ============================================================
# PART 5: TEST PREDICTION
# ============================================================

new_x = 4.0


prediction_loop = (
    w_loop * new_x
    + b_loop
)


prediction_vector = (
    w_vector * new_x
    + b_vector
)


print("\n====================================")
print("TEST PREDICTION")
print("====================================")

print("Study hours =", new_x)

print(
    "Prediction without vectorization =",
    round(prediction_loop, 2)
)

print(
    "Prediction with vectorization =",
    round(prediction_vector, 2)
)


# ============================================================
# PART 6: COMPUTATION TIME COMPARISON
# ============================================================

# The small dataset has only 3 rows.
#
# Because it is very small, the timing difference may not be
# easy to see.
#
# So for the speed test, we create a larger dataset.


print("\n====================================")
print("COMPUTATION TIME COMPARISON")
print("====================================")


# Create 100,000 training rows.

large_x = np.linspace(
    1.0,
    100.0,
    100_000
)


# Actual relationship:
#
# y = 2x + 1

large_y = 2 * large_x + 1


# For the timing test we use fewer iterations
# because the dataset is much larger.

time_test_iterations = 20


# A smaller learning rate keeps training stable
# because x values go up to 100.

time_test_learning_rate = 0.0001


print(
    "Number of rows =",
    len(large_x)
)

print(
    "Iterations =",
    time_test_iterations
)


# ============================================================
# PART 7: TIME WITHOUT VECTORIZATION
# ============================================================

# Start the timer.

start_time = time.perf_counter()


w_loop_time, b_loop_time = (
    gradient_descent_without_vectorization(
        large_x,
        large_y,
        time_test_learning_rate,
        time_test_iterations
    )
)


# Stop the timer.

end_time = time.perf_counter()


# Total computation time.

loop_time = end_time - start_time


print("\nWITHOUT VECTORIZATION")

print(
    "Execution time =",
    round(loop_time, 6),
    "seconds"
)


# ============================================================
# PART 8: TIME WITH VECTORIZATION
# ============================================================

# Start the timer.

start_time = time.perf_counter()


w_vector_time, b_vector_time = (
    gradient_descent_with_vectorization(
        large_x,
        large_y,
        time_test_learning_rate,
        time_test_iterations
    )
)


# Stop the timer.

end_time = time.perf_counter()


# Total computation time.

vector_time = end_time - start_time


print("\nWITH VECTORIZATION")

print(
    "Execution time =",
    round(vector_time, 6),
    "seconds"
)


# ============================================================
# PART 9: COMPARE BOTH TIMES
# ============================================================

print("\n====================================")
print("FINAL TIME COMPARISON")
print("====================================")


print(
    "Without vectorization:",
    round(loop_time, 6),
    "seconds"
)


print(
    "With vectorization:",
    round(vector_time, 6),
    "seconds"
)


# Calculate how many times faster
# the vectorized version was.

if vector_time > 0:

    speedup = loop_time / vector_time


    print(
        "\nVectorized version was approximately",
        round(speedup, 2),
        "times faster on this run."
    )


# ============================================================
# IMPORTANT NOTE
# ============================================================

print("\nNote:")

print(
    "Execution time can be different on different computers."
)

print(
    "The important point is that vectorization is usually much"
)

print(
    "faster for large numerical datasets because NumPy performs"
)

print(
    "array calculations in optimized compiled code."
)
