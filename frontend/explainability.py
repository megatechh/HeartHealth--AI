import pandas as pd
import streamlit as st
from components.header import header
from backend.ml import load_models_and_metrics, load_dataset
from backend.data import FEATURES
from backend.explainability import explain_prediction

def render():
    header("AI Explainability", "Understand which input features influenced a model output")
    models, metrics = load_models_and_metrics()
    if not models:
        st.warning("Train models first using python train.py.")
        return
    df = load_dataset()
    model_name = st.selectbox("Model", list(models), index=list(models).index(metrics["selected_model"]))
    model = models[model_name]
    st.subheader("Global feature importance")
    try:
        classifier = model.named_steps["classifier"]
        if hasattr(classifier, "feature_importances_"):
            values = classifier.feature_importances_
        elif hasattr(classifier, "coef_"):
            values = abs(classifier.coef_[0])
        else:
            values = None
        if values is not None:
            st.bar_chart(pd.Series(values, index=FEATURES).sort_values())
        else:
            st.info("Global importance is not exposed by this estimator.")
    except Exception as exc:
        st.info(f"Could not calculate global importance: {exc}")
    st.subheader("Explain a sample patient")
    st.caption("For Logistic Regression, SHAP values are in log-odds; for other models, in probability.")
    sample_idx = st.slider("Dataset row", 0, len(df)-1, 0)
    row = df.iloc[[sample_idx]][FEATURES]
    st.dataframe(row, hide_index=True)
    try:
        result = explain_prediction(model, df[FEATURES], row)
        st.bar_chart(result.set_index("Feature")["SHAP value"])
        st.dataframe(result, hide_index=True)
    except Exception as exc:
        st.warning(f"SHAP could not generate this explanation: {exc}")
