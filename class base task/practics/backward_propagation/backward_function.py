def backpropagation(x, w, y, learning_rate):

    # -------------------------
    # Forward Pass
    # -------------------------

    y_hat = x * w

    loss = (y - y_hat) ** 2

    print("Prediction:", y_hat)
    print("Loss:", loss)

    # -------------------------
    # Backward Pass
    # -------------------------

    # Effect of prediction on loss
    dL_dy_hat = 2 * (y_hat - y)

    # Effect of weight on prediction
    dy_hat_dw = x

    # Chain Rule
    dL_dw = dL_dy_hat * dy_hat_dw

    print("dL/dy_hat:", dL_dy_hat)
    print("dy_hat/dw:", dy_hat_dw)
    print("Gradient dL/dw:", dL_dw)

    # -------------------------
    # Weight Update
    # -------------------------

    w = w - learning_rate * dL_dw

    print("New Weight:", w)

    # -------------------------
    # New Forward Pass
    # -------------------------

    y_hat = x * w

    loss = (y - y_hat) ** 2

    print("New Prediction:", y_hat)
    print("New Loss:", loss)


# Function call
backpropagation(2, 0.5, 2, 0.1)