import pandas as pd
import streamlit as st
from components.ai_panel import ai_panel
from components.cards import card
from components.forms import patient_form
from components.header import header
from backend.ml import load_models_and_metrics
from backend.history import save_prediction
from backend.data import FEATURES, load_dataset
from backend.explainability import explain_prediction

def render():
    header("Heart Disease Prediction", "Enter patient details using the UCI 13-feature schema")
    models, metrics = load_models_and_metrics()
    if not models:
        st.warning("Models are not trained yet. Add processed.cleveland.data to data/ and run: python train.py")
        return
    data = patient_form()
    if data:
        model_name = metrics["selected_model"]
        model = models[model_name]
        row = pd.DataFrame([{k: data[k] for k in FEATURES}], columns=FEATURES)
        probability = float(model.predict_proba(row)[0, 1])
        predicted = int(probability >= 0.5)
        st.session_state.patient_data = data
        st.session_state.latest_prediction = {
            "model_name": model_name, "probability": probability,
            "predicted_class": predicted, "features": data, "shap": None
        }
        try:
            df = load_dataset()
            st.session_state.latest_prediction["shap"] = explain_prediction(
                model, df[FEATURES], row).to_dict("records")
        except Exception as exc:
            st.session_state.latest_prediction["shap_error"] = str(exc)
        if st.session_state.get("user_id") is not None:
            save_prediction(st.session_state.user_id, st.session_state.session_id,
                            model_name, probability, predicted, data)
        else:
            # Guest predictions remain in this browser session only.
            import json
            from datetime import datetime
            guest_history = st.session_state.setdefault("guest_history", [])
            guest_history.insert(0, {
                "model_name": model_name, "probability": probability,
                "predicted_class": predicted, "input_json": json.dumps(data),
                "created_at": datetime.now().isoformat(timespec="seconds")
            })
    latest = st.session_state.get("latest_prediction")
    if latest:
        probability, predicted = latest["probability"], latest["predicted_class"]
        st.subheader("Prediction result")
        a, b = st.columns(2)
        with a:
            card("Prediction status", "Elevated model-estimated risk" if predicted else "Lower model-estimated risk")
        with b:
            card("Estimated probability", f"{probability:.1%}")
        st.caption(f"Model: {latest['model_name']}. This is a statistical model output, not a medical diagnosis.")
        if latest["shap"]:
            explanation = pd.DataFrame(latest["shap"])
            st.subheader("Feature contributions (SHAP)")
            st.caption("For Logistic Regression, SHAP values are in log-odds; for other models, in probability.")
            st.bar_chart(explanation.set_index("Feature")["SHAP value"])
            st.dataframe(explanation, hide_index=True)
        else:
            st.info(f"SHAP explanation could not be generated: {latest.get('shap_error')}")
        ai_panel(latest, metrics)
    st.caption("For education and research only. Not a medical diagnosis or substitute for a clinician.")
