import streamlit as st

from components.header import MAIL, brand, go, img_uri

def guest():
    st.session_state.update(user="Guest", user_id=None, is_guest=True, page="dashboard")

def render():
    left, right = st.columns([1.1, 1], vertical_alignment="center")
    with left:
        brand()
        st.title("Heart Disease Risk Prediction")
        st.subheader("With Explainable AI")
        st.write("Assess heart disease risk with machine learning, and see which factors drive each result.")
        a, b = st.columns(2)
        a.button("Sign In", type="primary", on_click=go, args=("login",), width="stretch")
        b.button("Sign Up", on_click=go, args=("signup",), width="stretch")
        st.button("Continue as Guest", key="guest", on_click=guest, width="stretch")
        st.caption(f"Created by:\n\n Prashant Mishra \n\n Fardeen Akhtar Siddiqui \n\n Contact: {MAIL} \n\n Contact:fardeenakhtar1000@gmail.com")
    right.image(img_uri("heart.svg"), width="stretch")
