import math

def perfect_prediction_test(x, w, b, y):

    # Forward Pass
    z = w * x + b
    y_hat = 1 / (1 + math.exp(-z))
    loss = (y_hat - y) ** 2

    print("z =", z)
    print("y_hat =", y_hat)
    print("Loss =", loss)

    # Backward Pass
    dL_dy_hat = 2 * (y_hat - y)
    print("dL/dy_hat =", dL_dy_hat)

    dy_hat_dz = y_hat * (1 - y_hat)
    print("dy_hat/dz =", dy_hat_dz)

    dz_dw = x
    print("dz/dw =", dz_dw)

    # Final Weight Gradient
    dL_dw = dL_dy_hat * dy_hat_dz * dz_dw
    print("dL/dw =", dL_dw)


perfect_prediction_test(2, 2.5, 0, 1)