import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier


df = pd.read_csv("play_tennis_14_records.csv")
X = df[["Outlook", "Temperature", "Humidity", "Wind"]]
y = df["Play"]

tree_model = Pipeline([
("encode", OneHotEncoder(handle_unknown="ignore")),
("tree", DecisionTreeClassifier(criterion="entropy", random_state=42))
])
tree_model.fit(X, y)
new_day = pd.DataFrame([{
"Outlook": "Sunny",
"Temperature": "Cool",
"Humidity": "High",
"Wind": "Strong"
}])
print(tree_model.predict(new_day))
from sklearn.preprocessing import OrdinalEncoder
from sklearn.naive_bayes import CategoricalNB
encoder = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)
X_encoded = encoder.fit_transform(X)
nb_model = CategoricalNB(alpha=1.0)
nb_model.fit(X_encoded, y)
new_encoded = encoder.transform(new_day)
print(nb_model.predict(new_encoded))
print(nb_model.predict_proba(new_encoded))