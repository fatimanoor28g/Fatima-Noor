import math

def zero_input_test(x1, x2, x3, w1, w2, w3, b, y):

    # Forward Pass
    z = w1 * x1 + w2 * x2 + w3 * x3 + b
    y_hat = 1 / (1 + math.exp(-z))

    # Backward Pass
    dL_dy_hat = 2 * (y_hat - y)
    dy_hat_dz = y_hat * (1 - y_hat)

    dL_dz = dL_dy_hat * dy_hat_dz

    # Derivative for w2
    dz_dw2 = x2
    dL_dw2 = dL_dz * dz_dw2

    print("x2 =", x2)
    print("dz/dw2 =", dz_dw2)
    print("dL/dw2 =", dL_dw2)


zero_input_test(1, 0, -1, 0.2, 0.3, -0.1, 0.1, 1)