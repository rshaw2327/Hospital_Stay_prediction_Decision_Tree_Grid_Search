from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained pipeline
model = joblib.load("grid_search.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Collect form data
        data = {
            "Hospital_code": int(request.form["Hospital_code"]),
            "Hospital_type_code": request.form["Hospital_type_code"],
            "City_Code_Hospital": int(request.form["City_Code_Hospital"]),
            "Hospital_region_code": request.form["Hospital_region_code"],
            "Available Extra Rooms in Hospital": int(request.form["Available Extra Rooms in Hospital"]),
            "Department": request.form["Department"],
            "Ward_Type": request.form["Ward_Type"],
            "Ward_Facility_Code": request.form["Ward_Facility_Code"],
            "Bed Grade": int(request.form["Bed Grade"]),
            "patientid": int(request.form["patientid"]),
            "City_Code_Patient": int(request.form["City_Code_Patient"]),
            "Type of Admission": request.form["Type of Admission"],
            "Severity of Illness": request.form["Severity of Illness"],
            "Visitors with Patient": int(request.form["Visitors with Patient"]),
            "Age": request.form["Age"],
            "Admission_Deposit": float(request.form["Admission_Deposit"])
        }

        # Convert to DataFrame (single row)
        df = pd.DataFrame([data])

        prediction = model.predict(df)[0]

        return render_template("index.html",
                               prediction_text=f"Predicted Stay: {prediction}")

    except Exception as e:
        return render_template("index.html",
                               prediction_text=f"Error: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True)