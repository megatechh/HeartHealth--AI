import importlib
import uuid

import streamlit as st

from backend.database import init_db
from components.header import ROOT
from components.sidebar import NAV, sidebar

st.set_page_config(page_title="HeartHealth AI", page_icon="❤️",
                   layout="wide", initial_sidebar_state="auto")
st.markdown(f"<style>{(ROOT / 'styles/main.css').read_text()}</style>", unsafe_allow_html=True)
init_db()

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
page = st.session_state.setdefault("page", "welcome")
if page in NAV:
    sidebar()
importlib.import_module(f"frontend.{page}").render()
