from flask import Flask, render_template, request
import pandas as pd
import pickle
import sys
import os

# Allow importing from src
sys.path.append(os.path.abspath("."))

from src.preprocess import preprocess_data

app = Flask(__name__)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        # Create raw input dictionary (MATCH TRAINING COLUMNS)
        input_data = {
            "customerID": "0000",
            "gender": request.form["gender"],
            "SeniorCitizen": int(request.form["SeniorCitizen"]),
            "Partner": "Yes",
            "Dependents": "No",
            "tenure": int(request.form["tenure"]),
            "PhoneService": "Yes",
            "MultipleLines": "No",
            "InternetService": "Fiber optic",
            "OnlineSecurity": "No",
            "OnlineBackup": "No",
            "DeviceProtection": "No",
            "TechSupport": "No",
            "StreamingTV": "No",
            "StreamingMovies": "No",
            "Contract": request.form["Contract"],
            "PaperlessBilling": "Yes",
            "PaymentMethod": "Electronic check",
            "MonthlyCharges": float(request.form["MonthlyCharges"]),
            "TotalCharges": float(request.form["TotalCharges"]),
            "Churn": "No"  # Dummy value (will be dropped)
        }

        df = pd.DataFrame([input_data])

        # Preprocess input
        clean_df = preprocess_data(df)

        # Drop target
        X_input = clean_df.drop("Churn", axis=1)

        # Predict
        result = model.predict(X_input)[0]

        prediction = "Customer WILL Churn" if result == 1 else "Customer will NOT Churn"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
