# HeartHealth AI — Integrated Project

Streamlit application with SQLite authentication, user-specific prediction history, UCI Cleveland dataset training, three classifiers, 5-fold stratified cross-validation and SHAP explanations.

## 1. Dataset setup
Download the **processed Cleveland** file from the UCI Heart Disease repository. Place it here with this exact filename:

`data/processed.cleveland.data`

The file is expected to be the original headerless Cleveland data file with 14 columns (13 inputs plus target). The application converts original target values 1–4 to binary class 1 and 0 to class 0. Missing `?` values in input columns are imputed inside each training fold by the model pipeline.

## 2. Install and train (Windows)
```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python train.py
streamlit run app.py
```

## Features
- Sign up/sign in with bcrypt password hashing.
- SQLite user accounts and prediction history.
- Guest demo predictions stay in Streamlit session state only and are not written to SQLite.
- Logistic Regression, KNN and Random Forest.
- Stratified 5-fold CV; accuracy, precision, recall, F1 and ROC-AUC.
- SHAP explanation for predictions and selected dataset rows.
- Dataset explorer uses the real Cleveland dataset.

## Important
This is an educational research demonstration, not a medical device or diagnosis. Model estimates must not guide treatment or delay clinical care. Dataset performance does not establish clinical validity.

## Developer
Created by Fardeen Akhtar Siddiqui — fardeenakhtar1000@gmail.com

## Gemini AI features
Copy .env.example to .env, set GEMINI_API_KEY (from Google AI Studio), restart the app.
Adds AI explanation, AI report (TXT/PDF) and the AI Assistant page. Inputs and chat text are sent to Google.
The app works without a key.
