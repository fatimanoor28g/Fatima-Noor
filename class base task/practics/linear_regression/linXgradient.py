# ============================================================
# LINEAR REGRESSION WITH GRADIENT DESCENT
# Beginner Friendly Example
# ============================================================

import numpy as np
import time


# ============================================================
# STEP 1: CREATE OUR SMALL DATASET
# ============================================================

# x = study hours
# y = actual exam score

x = np.array([1.0, 2.0, 3.0])
y = np.array([3.0, 5.0, 7.0])

print("Dataset")
print("x =", x)
print("Actual y =", y)


# ============================================================
# STEP 2: FIND THE ACTUAL LINE y = mx + c
# ============================================================

# We use first two points:
#
# Point 1 = (1, 3)
# Point 2 = (2, 5)

x1 = x[0]
y1 = y[0]

x2 = x[1]
y2 = y[1]


# Formula:
#
# m = (y2 - y1) / (x2 - x1)

m = (y2 - y1) / (x2 - x1)

print("\nStep 2: Find slope m")
print("m =", m)


# Formula:
#
# y = mx + c
#
# Therefore:
#
# c = y - mx

c = y1 - (m * x1)

print("c =", c)

print("\nActual equation:")
print(f"y = {m}x + {c}")


# ============================================================
# STEP 3: MODEL EQUATION
# ============================================================

# In machine learning we normally write:
#
# y_hat = w*x + b
#
# y_hat = model prediction
# w = model slope
# b = model intercept
#
# The model does NOT initially know:
#
# w = 2
# b = 1
#
# It must learn them.


# ============================================================
# STEP 4: START WITH w = 0 AND b = 0
# ============================================================

w = 0.0
b = 0.0

learning_rate = 0.1

print("\nStarting model")
print("w =", w)
print("b =", b)


# ============================================================
# STEP 5: FIRST PREDICTIONS
# ============================================================

# Model:
#
# y_hat = w*x + b
#
# Because w=0 and b=0:
#
# all predictions are 0.

predictions = w * x + b

print("\nStarting predictions:")
print(predictions)


# ============================================================
# STEP 6: CALCULATE ERRORS
# ============================================================

# Formula:
#
# error = model prediction - actual value
#
# error = y_hat - y

errors = predictions - y

print("\nErrors:")
print(errors)

# We get:
#
# Row 1 = 0 - 3 = -3
# Row 2 = 0 - 5 = -5
# Row 3 = 0 - 7 = -7


# ============================================================
# STEP 7: CALCULATE COST
# ============================================================

# Cost tells us how bad the whole model is.
#
# Formula:
#
# J = 1/(2n) * sum(error^2)

n = len(x)

cost = np.sum(errors ** 2) / (2 * n)

print("\nStarting cost:")
print(cost)


# ============================================================
# STEP 8: CALCULATE db
# ============================================================

# db tells us:
#
# Should the whole line move UP or DOWN?
#
# Formula:
#
# db = average error

db = np.mean(errors)

print("\ndb:")
print(db)


# ============================================================
# STEP 9: CALCULATE dw
# ============================================================

# dw tells us:
#
# Should the line become more STEEP or more FLAT?
#
# Formula:
#
# dw = average(error * x)

dw = np.mean(errors * x)

print("\ndw:")
print(dw)


# ============================================================
# STEP 10: UPDATE w AND b
# ============================================================

# Gradient Descent formulas:
#
# w_new = w_old - learning_rate * dw
#
# b_new = b_old - learning_rate * db

w = w - learning_rate * dw

b = b - learning_rate * db

print("\nAfter first Gradient Descent update:")

print("New w =", w)
print("New b =", b)


# ============================================================
# STEP 11: NEW MODEL
# ============================================================

print("\nNew model equation:")

print(f"y_hat = {w:.4f}x + {b:.4f}")


# ============================================================
# STEP 12: NEW PREDICTIONS
# ============================================================

new_predictions = w * x + b

print("\nNew predictions:")
print(new_predictions)


# ============================================================
# STEP 13: NEW COST
# ============================================================

new_errors = new_predictions - y

new_cost = np.sum(new_errors ** 2) / (2 * n)

print("\nNew cost:")
print(new_cost)


# Cost should become smaller.
#
# Old cost = 13.833
#
# New cost is much smaller.
#
# This means Gradient Descent moved w and b
# in a useful direction.