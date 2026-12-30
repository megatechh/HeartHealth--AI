import base64
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
EMAIL = "meprashant302@gmail.com"
MAIL = f"[{EMAIL}](mailto:{EMAIL})"

def img_uri(name):
    data = (ROOT / "assets/images" / name).read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode()

def brand():
    logo = img_uri("logo.svg")
    st.markdown(f'<div class="brand"><img src="{logo}" alt="">HeartHealth AI</div>',
                unsafe_allow_html=True)

def header(title, sub):
    st.title(title)
    st.caption(sub)

def go(page):
    # used as an on_click callback
    st.session_state.page = page
