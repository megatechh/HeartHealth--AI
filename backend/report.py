# Numbers in the report come from the app, only the summary is from Gemini.
from datetime import datetime

from fpdf import FPDF

def build_report(prediction, metrics, summary):
    scores = metrics["models"][prediction["model_name"]]
    lines = ["HeartHealth AI - Educational Prediction Report", f"Generated: {datetime.now():%d %b %Y, %H:%M}", "",
             "MODEL RESULT", f"Model: {prediction['model_name']}",
             f"Estimated probability: {prediction['probability']:.1%}",
             "Status: " + ("Elevated" if prediction["predicted_class"] else "Lower") + " model-estimated risk",
             "Test set: " + ", ".join(f"{k} {scores[k]:.1%}" for k in ("accuracy", "precision", "recall", "f1")),
             "", "INPUT VALUES (UCI codes)", ", ".join(f"{k}={v}" for k, v in prediction["features"].items()),
             "", "SHAP CONTRIBUTIONS (log-odds for Logistic Regression, otherwise probability)"]
    lines += [f"{r['Feature']}: {r['SHAP value']:+.3f}" for r in prediction["shap"] or []] or ["Not available"]
    lines += ["", "AI-GENERATED SUMMARY (Gemini)", summary.replace("**", "").replace("#", ""), "",
              "Educational use only. This is not a medical diagnosis. Consult a qualified doctor."]
    return "\n".join(lines)

def to_pdf(text):
    for old, new in {"\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-", "\u2022": "-"}.items():
        text = text.replace(old, new)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(0, 6, text.encode("latin-1", "replace").decode("latin-1"))
    return bytes(pdf.output())
