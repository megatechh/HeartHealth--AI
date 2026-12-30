from html import escape
import streamlit as st

def card(label, value, note=""):
    st.markdown(f'<div class="card"><small>{escape(label)}</small><b>{escape(value)}</b>'
                f'<small>{escape(note)}</small></div>', unsafe_allow_html=True)

def demo_note(text="Demo data. These are illustrative values, not real results."):
    st.info(text, icon=":material/science:")
