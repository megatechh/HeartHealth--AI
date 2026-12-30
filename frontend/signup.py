import streamlit as st

from components.forms import valid_email
from components.header import brand, go
from backend.auth import create_user

def render():
    _, mid, _ = st.columns([1, 1.3, 1])
    with mid:
        brand()
        with st.form("signup"):
            st.subheader("Create your account")
            name = st.text_input("Full name")
            email = st.text_input("Email address")
            password = st.text_input("Password", type="password", help="At least 8 characters.")
            confirm = st.text_input("Confirm password", type="password")
            if st.form_submit_button("Create Account", type="primary", width="stretch"):
                if not all([name.strip(), email.strip(), password, confirm]):
                    st.error("Fill in all fields.")
                elif not valid_email(email):
                    st.error("Enter a valid email address.")
                elif password != confirm:
                    st.error("Passwords do not match.")
                else:
                    ok, result = create_user(name, email, password)
                    if ok:
                        st.success("Account created. Please sign in.")
                    else:
                        st.error(result)
        st.button("Already have an account? Sign In", on_click=go, args=("login",), width="stretch")
        st.button("Back", on_click=go, args=("welcome",))
