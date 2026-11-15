import math

def backpropagation(x1, x2, x3, w1, w2, w3, b, y, learning_rate):

    # Forward Pass
    z = w1 * x1 + w2 * x2 + w3 * x3 + b
    y_hat = 1 / (1 + math.exp(-z))
    loss = (y_hat - y) ** 2

    print("z =", z)
    print("y_hat =", y_hat)
    print("Loss =", loss)

    # Backward Pass
    dL_dy_hat = 2 * (y_hat - y)
    dy_hat_dz = y_hat * (1 - y_hat)

    dL_dz = dL_dy_hat * dy_hat_dz

    print("dL/dy_hat =", dL_dy_hat)
    print("dy_hat/dz =", dy_hat_dz)
    print("dL/dz =", dL_dz)

    # Weight Gradients
    dL_dw1 = dL_dz * x1
    dL_dw2 = dL_dz * x2
    dL_dw3 = dL_dz * x3
    dL_db = dL_dz * 1

    print("dL/dw1 =", dL_dw1)
    print("dL/dw2 =", dL_dw2)
    print("dL/dw3 =", dL_dw3)
    print("dL/db =", dL_db)

    # Update
    w1 = w1 - learning_rate * dL_dw1
    w2 = w2 - learning_rate * dL_dw2
    w3 = w3 - learning_rate * dL_dw3
    b = b - learning_rate * dL_db

    print("New w1 =", w1)
    print("New w2 =", w2)
    print("New w3 =", w3)
    print("New b =", b)


backpropagation(1, 0.5, 2, 0.1, -0.2, 0.3, 0, 1, 0.1)