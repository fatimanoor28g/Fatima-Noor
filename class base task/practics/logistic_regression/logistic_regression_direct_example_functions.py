"""
Logistic Regression with Gradient Descent
Beginner Friendly Function-Based Example

Example:
    x = study hours
    y = actual class

    0 = Fail
    1 = Pass

Dataset:
    1 hour  -> Fail
    2 hours -> Fail
    4 hours -> Pass
    5 hours -> Pass

This file follows the same flow as the lecture:

1. Create data
2. Start with w = 0 and b = 0
3. Calculate z = wx + b
4. Apply sigmoid
5. Calculate BCE loss
6. Calculate gradients dw and db
7. Update w and b
8. Repeat training
9. Make final predictions
10. Connect Logistic Regression with one tiny neural network
"""

import numpy as np


# ============================================================
# 1. SIGMOID FUNCTION
# ============================================================

def sigmoid(z):
    """
    Convert any value of z into a probability between 0 and 1.

    Formula:
        sigmoid(z) = 1 / (1 + e^(-z))
    """

    return 1 / (1 + np.exp(-z))


# ============================================================
# 2. BINARY CROSS-ENTROPY LOSS
# ============================================================

def binary_cross_entropy(y_true, probabilities):
    """
    Measure how bad the probability predictions are.

    Lower BCE loss means the model is doing better.

    Formula:
        BCE =
        -average[
            y*log(p)
            +
            (1-y)*log(1-p)
        ]
    """

    # Prevent log(0)
    epsilon = 1e-12

    probabilities = np.clip(
        probabilities,
        epsilon,
        1 - epsilon
    )

    loss = -np.mean(
        y_true * np.log(probabilities)
        +
        (1 - y_true) * np.log(1 - probabilities)
    )

    return loss


# ============================================================
# 3. FORWARD PASS
# ============================================================

def forward_pass(x, w, b):
    """
    Calculate model probabilities.

    Step 1:
        z = wx + b

    Step 2:
        p = sigmoid(z)

    Returns:
        z
        probabilities
    """

    z = w * x + b

    probabilities = sigmoid(z)

    return z, probabilities


# ============================================================
# 4. CALCULATE GRADIENTS
# ============================================================

def compute_gradients(x, y_true, probabilities):
    """
    Calculate dw and db.

    For Logistic Regression with sigmoid + BCE:

        gradient signal = p - y

        dw = average((p-y) * x)

        db = average(p-y)

    BCE tells us how bad the model is.

    The gradients tell us how to change
    w and b to reduce that loss.
    """

    # Derivative signal from sigmoid + BCE
    error_signal = probabilities - y_true

    # Gradient for w
    dw = np.mean(
        error_signal * x
    )

    # Gradient for b
    db = np.mean(
        error_signal
    )

    return dw, db, error_signal


# ============================================================
# 5. UPDATE MODEL PARAMETERS
# ============================================================

def update_parameters(
    w,
    b,
    dw,
    db,
    learning_rate
):
    """
    Perform one Gradient Descent update.

    Formula:

        w_new = w - learning_rate * dw

        b_new = b - learning_rate * db
    """

    w = w - learning_rate * dw

    b = b - learning_rate * db

    return w, b


# ============================================================
# 6. CONVERT PROBABILITY INTO CLASS
# ============================================================

def predict_classes(
    probabilities,
    threshold=0.5
):
    """
    Convert probability into class.

    If probability >= 0.5:
        predict 1 = Pass

    Otherwise:
        predict 0 = Fail
    """

    return (
        probabilities >= threshold
    ).astype(int)


# ============================================================
# 7. PRINT ONE ITERATION
# ============================================================

def print_iteration(
    iteration,
    w,
    b,
    loss,
    probabilities,
    predictions
):
    """
    Print model progress in a simple form.
    """

    print(
        f"\nIteration {iteration}"
    )

    print(
        f"w = {w:.4f}"
    )

    print(
        f"b = {b:.4f}"
    )

    print(
        f"BCE loss = {loss:.4f}"
    )

    print(
        "Probabilities =",
        np.round(
            probabilities,
            4
        )
    )

    print(
        "Predicted classes =",
        predictions
    )


# ============================================================
# 8. TRAIN LOGISTIC REGRESSION
# ============================================================

def train_logistic_regression(
    x,
    y_true,
    learning_rate=0.5,
    iterations=20
):
    """
    Train Logistic Regression using Gradient Descent.

    Complete training cycle:

        x
        ->
        z = wx + b
        ->
        sigmoid
        ->
        probability
        ->
        BCE loss
        ->
        gradients
        ->
        update w and b
        ->
        repeat
    """

    # Start with simple values

    w = 0.0

    b = 0.0


    # We print these iterations
    # because they match the lecture flow.

    important_iterations = {
        0,
        1,
        2,
        5,
        10,
        20
    }


    for iteration in range(
        iterations + 1
    ):

        # ----------------------------------------
        # STEP 1: FORWARD PASS
        # ----------------------------------------

        z, probabilities = forward_pass(
            x,
            w,
            b
        )


        # ----------------------------------------
        # STEP 2: CALCULATE BCE LOSS
        # ----------------------------------------

        loss = binary_cross_entropy(
            y_true,
            probabilities
        )


        # ----------------------------------------
        # STEP 3: CONVERT PROBABILITIES TO CLASSES
        # ----------------------------------------

        predictions = predict_classes(
            probabilities
        )


        # ----------------------------------------
        # SHOW MODEL PROGRESS
        # ----------------------------------------

        if iteration in important_iterations:

            print_iteration(
                iteration,
                w,
                b,
                loss,
                probabilities,
                predictions
            )


        # Stop after showing the final iteration.

        if iteration == iterations:

            break


        # ----------------------------------------
        # STEP 4: CALCULATE GRADIENTS
        # ----------------------------------------

        dw, db, error_signal = compute_gradients(
            x,
            y_true,
            probabilities
        )


        # ----------------------------------------
        # STEP 5: UPDATE w AND b
        # ----------------------------------------

        w, b = update_parameters(
            w,
            b,
            dw,
            db,
            learning_rate
        )


    return w, b


# ============================================================
# 9. PREDICT ONE NEW STUDENT
# ============================================================

def predict_one_student(
    study_hours,
    w,
    b,
    threshold=0.5
):
    """
    Predict Pass/Fail for one new student.
    """

    z = (
        w * study_hours
        + b
    )

    probability = float(
        sigmoid(z)
    )

    predicted_class = (
        1
        if probability >= threshold
        else 0
    )

    return (
        probability,
        predicted_class
    )


# ============================================================
# 10. TINY NEURAL NETWORK FORWARD PASS
# ============================================================

def tiny_neural_network_forward(
    study_hours
):
    """
    Very small Neural Network example.

    This is only a forward pass.

    It shows how Logistic Regression
    connects to Neural Networks.

    Input:
        study hours

    Hidden layer:
        2 sigmoid neurons

    Output:
        1 sigmoid neuron
    """

    # ----------------------------------------
    # HIDDEN NEURON 1
    # ----------------------------------------

    z1 = (
        1.0 * study_hours
        - 3.0
    )

    h1 = float(
        sigmoid(z1)
    )


    # ----------------------------------------
    # HIDDEN NEURON 2
    # ----------------------------------------

    z2 = (
        0.5 * study_hours
        - 1.0
    )

    h2 = float(
        sigmoid(z2)
    )


    # ----------------------------------------
    # OUTPUT NEURON
    # ----------------------------------------

    z_output = (
        1.0 * h1
        +
        1.0 * h2
        -
        1.0
    )

    probability = float(
        sigmoid(z_output)
    )


    predicted_class = (
        1
        if probability >= 0.5
        else 0
    )


    return {
        "h1": h1,
        "h2": h2,
        "probability": probability,
        "class": predicted_class
    }


# ============================================================
# 11. MAIN PROGRAM
# ============================================================

def main():

    # ----------------------------------------
    # OUR DATASET
    # ----------------------------------------

    x = np.array([
        1.0,
        2.0,
        4.0,
        5.0
    ])


    y = np.array([
        0.0,
        0.0,
        1.0,
        1.0
    ])


    print(
        "========================================"
    )

    print(
        "LOGISTIC REGRESSION EXAMPLE"
    )

    print(
        "========================================"
    )


    print(
        "\nStudy hours:",
        x
    )

    print(
        "Actual classes:",
        y.astype(int)
    )

    print(
        "\n0 = Fail"
    )

    print(
        "1 = Pass"
    )


    # ----------------------------------------
    # TRAIN THE MODEL
    # ----------------------------------------

    w, b = train_logistic_regression(
        x,
        y,
        learning_rate=0.5,
        iterations=20
    )


    # ----------------------------------------
    # FINAL MODEL
    # ----------------------------------------

    print(
        "\n========================================"
    )

    print(
        "FINAL LOGISTIC REGRESSION MODEL"
    )

    print(
        "========================================"
    )


    print(
        f"Final w = {w:.4f}"
    )

    print(
        f"Final b = {b:.4f}"
    )


    print(
        f"\nz = {w:.4f}x + ({b:.4f})"
    )


    # ----------------------------------------
    # TEST ONE NEW STUDENT
    # ----------------------------------------

    study_hours = 4.0


    probability, predicted_class = (
        predict_one_student(
            study_hours,
            w,
            b
        )
    )


    print(
        "\n========================================"
    )

    print(
        "PREDICT ONE STUDENT"
    )

    print(
        "========================================"
    )


    print(
        "Study hours =",
        study_hours
    )

    print(
        "Probability of Pass =",
        round(
            probability,
            4
        )
    )


    if predicted_class == 1:

        print(
            "Predicted class = Pass"
        )

    else:

        print(
            "Predicted class = Fail"
        )


    # ----------------------------------------
    # TINY NEURAL NETWORK BRIDGE
    # ----------------------------------------

    nn_result = tiny_neural_network_forward(
        study_hours
    )


    print(
        "\n========================================"
    )

    print(
        "TINY NEURAL NETWORK FORWARD PASS"
    )

    print(
        "========================================"
    )


    print(
        "Study hours =",
        study_hours
    )

    print(
        "Hidden neuron 1 =",
        round(
            nn_result["h1"],
            4
        )
    )

    print(
        "Hidden neuron 2 =",
        round(
            nn_result["h2"],
            4
        )
    )

    print(
        "Output probability =",
        round(
            nn_result["probability"],
            4
        )
    )


    if nn_result["class"] == 1:

        print(
            "Tiny network class = Pass"
        )

    else:

        print(
            "Tiny network class = Fail"
        )


# ============================================================
# RUN PROGRAM
# ============================================================

if __name__ == "__main__":

    main()
