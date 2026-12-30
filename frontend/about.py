import streamlit as st
from components.header import header

TEXT = """
### Introduction
An educational project that estimates heart disease risk and explains each estimate.
### Problem statement
A risk score without reasons is hard to understand or trust.
### Objectives
- Estimate heart disease risk
- Explain model outputs
- Provide data insights and general education
### Dataset
UCI processed Cleveland data: 13 input features and a diagnosis target.
### Method
Logistic Regression, KNN and Random Forest, compared with stratified 5-fold cross-validation. The model with the highest mean CV recall is used.
### Explainable AI
SHAP shows how each feature moved a model's output.
### Technology stack
Python, Streamlit, Pandas, NumPy, Scikit-learn, SHAP, Plotly, SQLite, bcrypt, Google Gemini.
### Workflow
Data, preprocessing, training, evaluation, prediction, explanation.
"""

def render():
    header("About This Project", "Heart Disease Risk Prediction with Explainable AI")
    st.markdown(TEXT)
    st.subheader("Developer information")
    st.markdown("**Created By:** Prashant Mishra \n\n Fardeen Akhtar Siddiqui \n\n**Contact Email:** [meprashant302@gmail.com](mailto:meprashant302@gmail.com) \n\n**Contact Email:**[fardeenakhtar1000@gmail.com](mailto:fardeenakhtar1000@gmail.com)")
    st.warning("For educational and research purposes only. It is not a substitute for professional medical diagnosis.")
