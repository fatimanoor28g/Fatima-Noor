
from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np

from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

# 1. Customer dataset
data = {
    "CustomerID": [101, 102, 103, 104, 105, 105],
    "Age": [25, 40, np.nan, 35, 120, 120],
    "MonthlySpend": [2500, 5200, 3100, np.nan, 4500, 4500],
    "City": [
        "Lahore", "Karachi", "lahore",
        "Islamabad", "Karachi", "Karachi"
    ],
    "Contract": [
        "Monthly", "Yearly", "Monthly",
        "Yearly", None, None
    ],
    "JoinDate": [
        "2025-01-10", "2024-05-15", "2025-03-20",
        "2023-11-05", "2024-09-01", "2024-09-01"
    ],
    "Churn": ["No", "No", "Yes", "No", "Yes", "Yes"]
}

df = pd.DataFrame(data)

# 2. Data preprocessing
df = df.drop_duplicates(subset="CustomerID", keep="first").copy()

df["City"] = df["City"].str.strip().str.title()

# Invalid age ko missing value treat karna
df.loc[~df["Age"].between(18, 100), "Age"] = np.nan

# JoinDate se year aur month nikalna
df["JoinDate"] = pd.to_datetime(df["JoinDate"])
df["JoinYear"] = df["JoinDate"].dt.year
df["JoinMonth"] = df["JoinDate"].dt.month

features = [
    "Age", "MonthlySpend", "City",
    "Contract", "JoinYear", "JoinMonth"
]

X = df[features]
y = df["Churn"]

# 3. Missing values aur categorical data handle karna
numeric_features = ["Age", "MonthlySpend", "JoinYear", "JoinMonth"]
categorical_features = ["City", "Contract"]

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)
])

# 4. Model training
model = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

model.fit(X, y)

# 5. Homepage
@app.route("/")
def home():
    return render_template("index.html")

# 6. Prediction endpoint
@app.route("/predict", methods=["POST"])
def predict():
    try:
        customer = request.get_json()

        input_data = pd.DataFrame([{
            "Age": float(customer["Age"]),
            "MonthlySpend": float(customer["MonthlySpend"]),
            "City": str(customer["City"]).strip().title(),
            "Contract": str(customer["Contract"]),
            "JoinYear": int(customer["JoinYear"]),
            "JoinMonth": int(customer["JoinMonth"])
        }])

        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0]
        churn_index = list(model.classes_).index("Yes")
        churn_probability = float(probability[churn_index])

        result = (
            "Customer may leave"
            if prediction == "Yes"
            else "Customer may stay"
        )

        return jsonify({
            "result": result,
            "churn_probability": round(churn_probability * 100, 2)
        })

    except (ValueError, TypeError, KeyError) as error:
        return jsonify({"result": f"Invalid input: {error}"}), 400

    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"result": "Prediction failed. Check server logs."}), 500


if __name__ == "__main__":
    app.run(debug=True)
