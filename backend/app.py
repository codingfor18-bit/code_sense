from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ✅ Load model and feature columns
model = joblib.load("../model/model.pkl")
columns = joblib.load("../model/columns.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    df = pd.DataFrame([data], columns=columns)
    prediction = model.predict(df)[0]
    return jsonify({"predicted_sales": round(prediction, 2)})

if __name__ == "__main__":
    app.run(debug=True)
