import pandas as pd
import streamlit as st
from components.charts import bar, donut, heatmap
from components.header import header
from backend.data import load_dataset, FEATURES

def render():
    header("Dataset Explorer", "Explore the UCI Cleveland heart disease dataset")
    try:
        df = load_dataset()
    except FileNotFoundError:
        st.warning("Place processed.cleveland.data in the project's data/ folder.")
        return
    st.write(f"Rows: {len(df)} | Input features: {len(FEATURES)} | Missing input values: {int(df[FEATURES].isna().sum().sum())}")
    t1, t2, t3 = st.tabs(["Overview", "Distributions", "Correlation"])
    with t1:
        st.dataframe(df.head(25), hide_index=True, width="stretch")
        counts = df.target.value_counts().sort_index()
        donut(["No disease label","Disease label"], [counts.get(0,0),counts.get(1,0)], "Target distribution")
    with t2:
        feature = st.selectbox("Feature", FEATURES)
        values = df[feature].dropna()
        if values.nunique() <= 10:
            counts = values.value_counts().sort_index()
            bar([str(x) for x in counts.index], counts.values, f"{feature} distribution")
        else:
            st.bar_chart(values.value_counts(bins=10, sort=False))
    with t3:
        heatmap(df.corr(numeric_only=True).round(2).values, "Feature correlation",
                list(df.columns), list(df.columns))
