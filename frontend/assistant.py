import streamlit as st

from backend import gemini_service as gemini
from components.header import header

def clear():
    st.session_state.chat = []

def render():
    header("AI Assistant", "Ask about heart health, risk factors, terms and this project")
    st.caption("Educational information only, not medical advice. Messages are sent to Google Gemini.")
    history = st.session_state.setdefault("chat", [])
    ready = gemini.is_available()
    if not ready:
        st.info("The assistant is off. Add GEMINI_API_KEY to .env and restart the app.")
    st.button("Clear Chat", on_click=clear, icon=":material/delete:", disabled=not history)
    for msg in history:
        st.chat_message("assistant" if msg["role"] == "model" else "user").write(msg["text"])
    question = st.chat_input("Type your question", disabled=not ready)
    if question:
        st.chat_message("user").write(question)
        message = {"role": "user", "text": question}
        try:
            with st.spinner("Thinking..."):
                answer = gemini.chat(history[-20:] + [message])
        except gemini.GeminiError as exc:
            st.error(str(exc))
        else:
            history.extend([message, {"role": "model", "text": answer}])
            st.rerun()
