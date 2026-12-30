import streamlit as st

from backend import gemini_service as gemini
from backend.report import build_report, to_pdf

def _run(prediction, slot, generate, label):
    try:
        with st.spinner(label):
            prediction[slot] = generate(prediction)
    except gemini.GeminiError as exc:
        st.error(str(exc))

def ai_panel(prediction, metrics):
    st.subheader("AI Explanation")
    if not gemini.is_available():
        st.info("AI features are off. Add GEMINI_API_KEY to .env to enable them. Predictions work without it.")
        return
    st.caption("Clicking a button sends these input values and model results to Google Gemini.")
    if st.button("Generate AI Explanation"):
        _run(prediction, "ai_text", gemini.explain, "Generating explanation...")
    if prediction.get("ai_text"):
        st.markdown(prediction["ai_text"])
    if st.button("Generate AI Report Summary"):
        _run(prediction, "summary", gemini.summarise, "Preparing report...")
    if prediction.get("summary"):
        report = build_report(prediction, metrics, prediction["summary"])
        st.text_area("Report preview", report, height=300, disabled=True)
        left, right = st.columns(2)
        left.download_button("Download TXT", report, "heart_report.txt", "text/plain", width="stretch")
        right.download_button("Download PDF", to_pdf(report), "heart_report.pdf", "application/pdf", width="stretch")
