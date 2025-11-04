# --- Import dependencies ---
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import joblib
import os

# --- Load Dataset ---
df = pd.read_csv("../dataset/PS.csv")  # adjust path if needed
print("✅ Dataset loaded successfully!")
print(df.head())

# --- Clean missing values ---
df.dropna(inplace=True)
print("✅ Null values removed.")

# --- Select relevant columns ---
features = ['Console', 'Publisher', 'Developer', 'rating', 'metacritic']
target = 'Total Sales'

X = df[features]
y = df[target]

# --- Split data ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- Define preprocessing ---
categorical_cols = ['Console', 'Publisher', 'Developer']
numeric_cols = ['rating', 'metacritic']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_cols),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ]
)

# --- Define model pipeline ---
model_pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
])

# --- Train model ---
model_pipeline.fit(X_train, y_train)
print("✅ Model trained successfully!")

# --- Evaluate ---
y_pred = model_pipeline.predict(X_test)
print("R² Score:", r2_score(y_test, y_pred))
print("MAE:", mean_absolute_error(y_test, y_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))

# --- Save model + columns ---
os.makedirs("../model", exist_ok=True)
joblib.dump(model_pipeline, "../model/model.pkl")
joblib.dump(list(X_train.columns), "../model/columns.pkl")

print("✅ Model and columns saved successfully!")
