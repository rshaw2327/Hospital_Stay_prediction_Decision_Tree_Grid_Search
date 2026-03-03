# 🏥 Hospital Stay Prediction System

This project is a Machine Learning web application built using **Flask** that predicts the patient's hospital stay duration using a trained model (`grid_search.pkl`).

The model was trained using Scikit-Learn with preprocessing pipelines and hyperparameter tuning via GridSearchCV.

---

## 🚀 Project Overview

The system:

- Accepts patient and hospital details through a web form
- Converts the input into a Pandas DataFrame
- Uses a trained Scikit-Learn Pipeline
- Returns the predicted hospital stay

The trained model includes:

- SimpleImputer
- StandardScaler
- OneHotEncoder
- OrdinalEncoder
- ColumnTransformer
- DecisionTreeClassifier
- GridSearchCV (best estimator saved)

---

## 📂 Project Structure
decision-tree/
│
├── app.py
├── grid_search.pkl
│
├── templates/
│ └── index.html
│
├── static/
│ └── style.css
│
└── README.md


---

## 📊 Model Input Features

The model expects the following 16 features:

1. Hospital_code  
2. Hospital_type_code  
3. City_Code_Hospital  
4. Hospital_region_code  
5. Available Extra Rooms in Hospital  
6. Department  
7. Ward_Type  
8. Ward_Facility_Code  
9. Bed Grade  
10. patientid  
11. City_Code_Patient  
12. Type of Admission  
13. Severity of Illness  
14. Visitors with Patient  
15. Age  
16. Admission_Deposit  

⚠️ All column names must match exactly as shown above.

---

## 🧠 Model Details

- Algorithm: Decision Tree Classifier
- Hyperparameter Tuning: GridSearchCV
- Preprocessing: Scikit-Learn Pipeline
- Target: Hospital Stay Duration (classification)

---

## 🛠 Requirements

Make sure you install the correct version of scikit-learn used during training.

Python 3.10
scikit-learn==1.6.1
pandas
flask
joblib


Install dependencies:

```bash
pip install flask pandas joblib scikit-learn==1.6.1

👨‍💻 Author

Richard shaw
GitHub: https://github.com/rshaw2327

📜 License

This project is for educational purposes.
