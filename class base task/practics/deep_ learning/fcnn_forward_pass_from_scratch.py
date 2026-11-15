"""
FCNN Forward Pass From Scratch
Beginner Friendly Example

This code uses the exact same example from the lecture.

Inputs:
    x1 = study effort = 0.8
    x2 = attendance   = 0.6

Network:
    2 input values
    2 hidden neurons
    1 output neuron

Hidden activation:
    ReLU

Output activation:
    Sigmoid

Goal:
    Predict probability of Pass.

Important:
    This file only implements the FORWARD PASS.
    It does not include backpropagation or training yet.
"""

import math


# ============================================================
# 1. RELU ACTIVATION FUNCTION
# ============================================================

def relu(z):
    """
    ReLU keeps positive values.

    Formula:
        ReLU(z) = max(0, z)
    """

    return max(0.0, z)


# ============================================================
# 2. SIGMOID ACTIVATION FUNCTION
# ============================================================

def sigmoid(z):
    """
    Sigmoid converts a number into a value between 0 and 1.

    Formula:
        sigmoid(z) = 1 / (1 + e^(-z))

    We use it in the output neuron because
    we want a probability of Pass.
    """

    return 1 / (1 + math.exp(-z))


# ============================================================
# 3. HIDDEN NEURON 1
# ============================================================

def hidden_neuron_1(x1, x2):
    """
    Hidden neuron 1 uses:

        weight for x1 = 0.5
        weight for x2 = 0.2
        bias          = -0.1

    Step 1:
        z1 = w1*x1 + w2*x2 + b1

    Step 2:
        h1 = ReLU(z1)
    """

    # Weights and bias
    w1 = 0.5
    w2 = 0.2
    bias = -0.1


    # Weighted sum
    z1 = (
        w1 * x1
        +
        w2 * x2
        +
        bias
    )


    # Apply ReLU
    h1 = relu(z1)


    return z1, h1


# ============================================================
# 4. HIDDEN NEURON 2
# ============================================================

def hidden_neuron_2(x1, x2):
    """
    Hidden neuron 2 uses:

        weight for x1 = -0.3
        weight for x2 = 0.8
        bias          = 0.05

    Step 1:
        z2 = w1*x1 + w2*x2 + b2

    Step 2:
        h2 = ReLU(z2)
    """

    # Weights and bias
    w1 = -0.3
    w2 = 0.8
    bias = 0.05


    # Weighted sum
    z2 = (
        w1 * x1
        +
        w2 * x2
        +
        bias
    )


    # Apply ReLU
    h2 = relu(z2)


    return z2, h2


# ============================================================
# 5. HIDDEN LAYER
# ============================================================

def hidden_layer(x1, x2):
    """
    Send the same inputs to both hidden neurons.

    Returns:
        z1, h1
        z2, h2
    """

    z1, h1 = hidden_neuron_1(
        x1,
        x2
    )


    z2, h2 = hidden_neuron_2(
        x1,
        x2
    )


    return z1, h1, z2, h2


# ============================================================
# 6. OUTPUT NEURON
# ============================================================

def output_neuron(h1, h2):
    """
    The output neuron receives h1 and h2.

    Output neuron parameters:

        weight for h1 = 1.0
        weight for h2 = 0.7
        bias          = -0.2

    Step 1:
        z3 = v1*h1 + v2*h2 + b3

    Step 2:
        probability = sigmoid(z3)
    """

    # Output weights and bias
    v1 = 1.0
    v2 = 0.7
    bias = -0.2


    # Weighted sum
    z3 = (
        v1 * h1
        +
        v2 * h2
        +
        bias
    )


    # Convert output score into probability
    probability = sigmoid(z3)


    return z3, probability


# ============================================================
# 7. CONVERT PROBABILITY INTO CLASS
# ============================================================

def predict_class(probability, threshold=0.5):
    """
    Convert probability into final class.

    If probability >= 0.5:
        Pass

    Otherwise:
        Fail
    """

    if probability >= threshold:
        return "Pass"

    return "Fail"


# ============================================================
# 8. COMPLETE FCNN FORWARD PASS
# ============================================================

def forward_pass(x1, x2):
    """
    Complete Forward Pass.

    Flow:

        x1, x2

        -> hidden neuron 1
        -> hidden neuron 2

        -> output neuron

        -> sigmoid probability

        -> Pass / Fail
    """

    # ----------------------------------------
    # STEP 1: HIDDEN LAYER
    # ----------------------------------------

    z1, h1, z2, h2 = hidden_layer(
        x1,
        x2
    )


    # ----------------------------------------
    # STEP 2: OUTPUT LAYER
    # ----------------------------------------

    z3, probability = output_neuron(
        h1,
        h2
    )


    # ----------------------------------------
    # STEP 3: FINAL CLASS
    # ----------------------------------------

    final_class = predict_class(
        probability
    )


    # Return every value so students can
    # see all intermediate calculations.

    return {
        "z1": z1,
        "h1": h1,
        "z2": z2,
        "h2": h2,
        "z3": z3,
        "probability": probability,
        "class": final_class
    }


# ============================================================
# 9. DISPLAY THE COMPLETE CALCULATION
# ============================================================

def show_results(x1, x2, result):
    """
    Print all forward-pass steps clearly.
    """

    print(
        "========================================"
    )

    print(
        "FCNN FORWARD PASS FROM SCRATCH"
    )

    print(
        "========================================"
    )


    print("\nINPUTS")

    print(
        "x1 = Study effort =",
        x1
    )

    print(
        "x2 = Attendance =",
        x2
    )


    # ----------------------------------------
    # HIDDEN NEURON 1
    # ----------------------------------------

    print(
        "\n----------------------------------------"
    )

    print(
        "HIDDEN NEURON 1"
    )

    print(
        "----------------------------------------"
    )


    print(
        "Formula:"
    )

    print(
        "z1 = 0.5*x1 + 0.2*x2 - 0.1"
    )


    print(
        "\nSubstitute:"
    )

    print(
        f"z1 = 0.5({x1}) + 0.2({x2}) - 0.1"
    )


    print(
        "\nz1 =",
        round(
            result["z1"],
            4
        )
    )


    print(
        "h1 = ReLU(z1)"
    )


    print(
        "h1 =",
        round(
            result["h1"],
            4
        )
    )


    # ----------------------------------------
    # HIDDEN NEURON 2
    # ----------------------------------------

    print(
        "\n----------------------------------------"
    )

    print(
        "HIDDEN NEURON 2"
    )

    print(
        "----------------------------------------"
    )


    print(
        "Formula:"
    )

    print(
        "z2 = -0.3*x1 + 0.8*x2 + 0.05"
    )


    print(
        "\nSubstitute:"
    )

    print(
        f"z2 = -0.3({x1}) + 0.8({x2}) + 0.05"
    )


    print(
        "\nz2 =",
        round(
            result["z2"],
            4
        )
    )


    print(
        "h2 = ReLU(z2)"
    )


    print(
        "h2 =",
        round(
            result["h2"],
            4
        )
    )


    # ----------------------------------------
    # OUTPUT NEURON
    # ----------------------------------------

    print(
        "\n----------------------------------------"
    )

    print(
        "OUTPUT NEURON"
    )

    print(
        "----------------------------------------"
    )


    print(
        "Formula:"
    )

    print(
        "z3 = 1.0*h1 + 0.7*h2 - 0.2"
    )


    print(
        "\nSubstitute:"
    )

    print(
        f'z3 = 1.0({result["h1"]:.4f}) '
        f'+ 0.7({result["h2"]:.4f}) '
        f'- 0.2'
    )


    print(
        "\nz3 =",
        round(
            result["z3"],
            4
        )
    )


    # ----------------------------------------
    # SIGMOID OUTPUT
    # ----------------------------------------

    print(
        "\n----------------------------------------"
    )

    print(
        "SIGMOID OUTPUT"
    )

    print(
        "----------------------------------------"
    )


    print(
        "probability = sigmoid(z3)"
    )


    print(
        "Probability of Pass =",
        round(
            result["probability"],
            4
        )
    )


    print(
        "Probability percentage =",
        round(
            result["probability"] * 100,
            2
        ),
        "%"
    )


    # ----------------------------------------
    # FINAL CLASS
    # ----------------------------------------

    print(
        "\n----------------------------------------"
    )

    print(
        "FINAL PREDICTION"
    )

    print(
        "----------------------------------------"
    )


    print(
        "Threshold = 0.5"
    )


    print(
        "Predicted class =",
        result["class"]
    )


# ============================================================
# 10. MAIN PROGRAM
# ============================================================

def main():

    # Exact input values from the lecture

    x1 = 0.8

    x2 = 0.6


    # Run the complete network

    result = forward_pass(
        x1,
        x2
    )


    # Show every calculation

    show_results(
        x1,
        x2,
        result
    )


# ============================================================
# 11. RUN THE PROGRAM
# ============================================================

if __name__ == "__main__":

    main()
