import streamlit as st

from components.forms import valid_email
from components.header import brand, go
from frontend.welcome import guest
from backend.auth import authenticate

def render():
    _, mid, _ = st.columns([1, 1.3, 1])
    with mid:
        brand()
        with st.form("login"):
            st.subheader("Sign in to your account")
            email = st.text_input("Email address")
            password = st.text_input("Password", type="password")
            if st.form_submit_button("Sign In", type="primary", width="stretch"):
                if not (valid_email(email) and password):
                    st.error("Enter a valid email address and password.")
                else:
                    user = authenticate(email, password)
                    if user:
                        st.session_state.update(user=user["name"], user_id=user["id"],
                                                email=user["email"], is_guest=False, page="dashboard")
                        st.rerun()
                    else:
                        st.error("Incorrect email or password.")
        st.button("Create an account", on_click=go, args=("signup",), width="stretch")
        st.button("Continue as Guest", on_click=guest, width="stretch")
        st.button("Back", on_click=go, args=("welcome",))
