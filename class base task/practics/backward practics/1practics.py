import math

def backpropagation(x, w, b, y, learning_rate):

    # Forward Pass
    z = w * x + b

    print("z =", z)

    y_hat = 1 / (1 + math.exp(-z))

    print("y_hat =", y_hat)
    loss = (y_hat - y) ** 2

    print("Loss =", loss)
    dL_dy_hat = 2 * (y_hat - y)

    print("dL/dy_hat =", dL_dy_hat)
    dy_hat_dz = y_hat * (1 - y_hat)

    print("dy_hat/dz =", dy_hat_dz)
    dz_dw = x
    dz_db = 1

    print("dz/dw =", dz_dw)
    print("dz/db =", dz_db)
    dL_dw = dL_dy_hat * dy_hat_dz * dz_dw

    print("dL/dw =", dL_dw)
    dL_db = dL_dy_hat * dy_hat_dz * dz_db

    print("dL/db =", dL_db)
    w = w - learning_rate * dL_dw
    b = b - learning_rate * dL_db

    print("New w =", w)
    print("New b =", b)
    z_new = w * x + b
    y_hat_new = 1 / (1 + math.exp(-z_new))
    loss_new = (y_hat_new - y) ** 2

    print("New z =", z_new)
    print("New y_hat =", y_hat_new)
    print("New Loss =", loss_new)
backpropagation(3, 0.2, 0.1, 1, 0.1)
