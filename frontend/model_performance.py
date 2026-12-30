import pandas as pd
import streamlit as st
from components.charts import bar, heatmap
from components.header import header
from backend.ml import load_models_and_metrics

def render():
    header("Model Performance", "Evaluation on a held-out test set and stratified 5-fold CV")
    models, payload = load_models_and_metrics()
    if not payload:
        st.warning("No evaluation report found. Add the UCI dataset and run python train.py.")
        return
    rows = []
    for name, m in payload["models"].items():
        rows.append({"Model": name, **{k: m[k] for k in ["accuracy","precision","recall","f1","roc_auc"]},
                     "CV recall mean": m["cv"]["recall"]["mean"]})
    st.caption(f"Selected by highest mean 5-fold CV recall: {payload['selected_model']}")
    st.dataframe(pd.DataFrame(rows).style.format({c:"{:.3f}" for c in rows[0] if c != "Model"}),
                 hide_index=True, width="stretch")
    selected = st.selectbox("Confusion matrix model", list(payload["models"]))
    heatmap(payload["models"][selected]["confusion_matrix"], f"{selected} confusion matrix",
            ["Predicted no disease","Predicted disease"], ["Actual no disease","Actual disease"])
    chosen = payload["models"][selected]["cv"]
    bar(["Accuracy","Precision","Recall","F1","ROC-AUC"],
        [chosen[k]["mean"] for k in ["accuracy","precision","recall","f1","roc_auc"]],
        f"{selected} 5-fold CV means")
    st.info("Metrics are dataset-specific research results. Recall is highlighted because false negatives matter, but this tool is not for clinical decisions.")
