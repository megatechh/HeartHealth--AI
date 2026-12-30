import streamlit as st

from components.header import brand, go

NAV = {"dashboard": ("Overview", "home"), "prediction": ("Prediction", "monitor_heart"),
       "explainability": ("AI Explainability", "psychology"), "model_performance": ("Model Performance", "insights"),
       "dataset_explorer": ("Dataset Explorer", "table_chart"),
       "assistant": ("AI Assistant", "smart_toy"), "about": ("About Project", "info")}

def logout():
    st.session_state.clear()
    st.session_state.page = "welcome"

def sidebar():
    with st.sidebar:
        brand()
        st.write("")
        for key, (label, icon) in NAV.items():
            st.button(label, key=f"nav_{key}", icon=f":material/{icon}:", on_click=go, args=(key,),
                      type="primary" if st.session_state.page == key else "secondary", width="stretch")
        st.divider()
        st.write(f":material/account_circle: {st.session_state.get('user', 'Guest')}")
        st.button("Logout" if not st.session_state.get("is_guest") else "Exit Guest Demo",
                  icon=":material/logout:", on_click=logout, width="stretch")
