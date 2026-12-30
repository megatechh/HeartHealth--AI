import re
import streamlit as st

def valid_email(value):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value.strip()))

def pick(col, label, options, help=None):
    # returns the UCI numeric code, not the label
    return col.selectbox(label, list(options), format_func=options.get, help=help)

YES_NO = {0: "No", 1: "Yes"}

def choice(col, label, options):
    return col.radio(label, list(options), format_func=options.get, horizontal=True)

def section(title):
    box = st.container(border=True)
    box.markdown(f"#### {title}")
    return box

def patient_form():
    # 13 features in UCI Cleveland coding, returned only on submit
    features = {}
    with st.form("patient", border=False):
        box = section("1. Patient details")
        left, right = box.columns(2)
        features["age"] = left.number_input("Age (years)", 18, 100, 52)
        features["sex"] = choice(right, "Sex", {1: "Male", 0: "Female"})
        features["cp"] = pick(box, "Chest pain type", {
            1: "Typical angina", 2: "Atypical angina", 3: "Non-anginal pain", 4: "Asymptomatic"})

        box = section("2. Vitals and blood test")
        left, right = box.columns(2)
        features["trestbps"] = left.number_input("Resting blood pressure (mm Hg)", 80, 220, 120)
        features["chol"] = right.number_input("Serum cholesterol (mg/dl)", 100, 600, 240)
        features["thalach"] = left.number_input("Maximum heart rate (bpm)", 60, 220, 150)
        features["fbs"] = choice(right, "Fasting blood sugar above 120 mg/dl", YES_NO)

        box = section("3. ECG and cardiac tests")
        left, right = box.columns(2)
        features["restecg"] = pick(left, "Resting ECG", {0: "Normal", 1: "ST-T abnormality", 2: "Left ventricular hypertrophy"})
        features["slope"] = pick(right, "ST slope", {1: "Upsloping", 2: "Flat", 3: "Downsloping"})
        features["oldpeak"] = left.number_input("ST depression (oldpeak)", 0.0, 7.0, 1.0, 0.1, help="Induced by exercise, relative to rest")
        features["thal"] = pick(right, "Thalassemia", {3: "Normal", 6: "Fixed defect", 7: "Reversible defect"})
        features["exang"] = choice(left, "Exercise-induced angina", YES_NO)
        features["ca"] = choice(right, "Major vessels on fluoroscopy", {i: str(i) for i in range(4)})

        if st.form_submit_button("Predict Risk", type="primary", width="stretch"):
            return features
    return None
