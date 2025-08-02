import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os

df = pd.read_csv('../data/sample_loan_data.csv')
print("✅ Data loaded successfully")

le = LabelEncoder()
df["has_guarantor"] = le.fit_transform(df["has_guarantor"])
df["owns_home"] = le.fit_transform(df["owns_home"])
df["job_title"] = le.fit_transform(df["job_title"])

X = df[["has_guarantor", "owns_home", "job_title", "monthly_income", "loan_amount"]]
y = df["approved"]  

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

model_path = os.path.join(os.path.dirname(__file__), "loan_model.pkl")
joblib.dump(model, model_path)
print(f"✅ Model trained and saved at: {model_path}")
