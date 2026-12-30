import pandas as pd
import streamlit as st
from components.cards import card
from components.charts import donut
from components.header import ROOT, header
from backend.history import get_history
from backend.ml import load_models_and_metrics
from backend.data import load_dataset

def render():
    header(f"Welcome, {st.session_state.get('user', 'Guest')}", "Overview of your heart disease prediction system")
    if st.session_state.get("user_id") is not None:
        history = get_history(st.session_state.user_id)
    else:
        history = pd.DataFrame(st.session_state.get("guest_history", []))
    models, metrics = load_models_and_metrics()
    total = len(history)
    best = metrics["selected_model"] if metrics else "Not trained"
    recall = metrics["models"][best]["recall"] if metrics else None
    cols = st.columns(4)
    for col, label, value in zip(cols, ["Your predictions", "Selected model", "Test recall", "Account"],
                                 [str(total), best, f"{recall:.1%}" if recall is not None else "Pending",
                                  "Guest" if st.session_state.get("is_guest") else "Registered"]):
        with col:
            card(label, value)
    a, b = st.columns(2)
    with a:
        try:
            df = load_dataset()
            counts = df.target.value_counts().sort_index()
            donut(["No disease label", "Disease label"], [counts.get(0,0), counts.get(1,0)], "UCI dataset target distribution")
        except FileNotFoundError:
            st.info("Add the UCI Cleveland dataset to data/ to display dataset statistics.")
    with b:
        st.subheader("Your recent prediction history")
        if history.empty:
            st.info("No saved predictions yet.")
        else:
            display = history[["model_name","probability","predicted_class","created_at"]].copy()
            display["probability"] = display["probability"].map(lambda x: f"{x:.1%}")
            st.dataframe(display, hide_index=True, width="stretch")
    st.markdown('<div class="foot">© 2026 Heart Disease Risk Prediction | Created by Prashant Mishra | <a href="mailto:meprashant302@gmail.com">meprashant302@gmail.com</a></div>', unsafe_allow_html=True)
