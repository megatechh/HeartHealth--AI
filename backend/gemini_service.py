# All Gemini calls live here. Nothing in this file changes the ML prediction.
import json
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = "gemini-3.8-flash"
SAFETY = ("You support an educational heart disease ML project, not a clinical system. Use simple English. "
          "Never diagnose, never prescribe or name medicines to take, never advise stopping or changing treatment. "
          "Model output is a statistical estimate, not a diagnosis. SHAP values describe the model, not medical cause. "
          "For symptoms such as chest pain or breathlessness, tell the person to seek emergency care now. "
          "Politely decline topics unrelated to heart health or this project.")
CODES = ("UCI Cleveland coding: sex 1=male; cp 1=typical angina, 2=atypical, 3=non-anginal, 4=asymptomatic; "
         "restecg 0=normal, 1=ST-T abnormality, 2=LV hypertrophy; slope 1=up, 2=flat, 3=down; thal 3=normal, "
         "6=fixed, 7=reversible defect; positive SHAP raises the estimated probability; "
         "Logistic Regression SHAP values are log-odds, not percentages.")

class GeminiError(Exception):
    # the message is shown to the user as it is
    pass

def _key():
    load_dotenv(ROOT / ".env")
    key = os.getenv("GEMINI_API_KEY", "").strip()
    return "" if key.startswith("your_") else key

def is_available():
    return bool(_key())

def _generate(contents):
    key = _key()
    if not key:
        raise GeminiError("Gemini is not configured. Add GEMINI_API_KEY to the .env file and restart the app.")
    try:
        from google import genai
        from google.genai import errors, types
    except ImportError:
        raise GeminiError("google-genai is not installed. Run: python -m pip install -r requirements.txt")
    try:
        seconds = int(os.getenv("GEMINI_TIMEOUT") or 60)
        client = genai.Client(api_key=key, http_options=types.HttpOptions(timeout=seconds * 1000))
        reply = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL") or DEFAULT_MODEL, contents=contents,
            config=types.GenerateContentConfig(system_instruction=SAFETY))
    except errors.APIError as exc:
        if exc.code in (401, 403) or "API key" in str(exc.message):
            raise GeminiError("Gemini rejected the API key. Check GEMINI_API_KEY in .env.")
        hints = {404: "Model not found. Check GEMINI_MODEL in .env.",
                 429: "Gemini quota or rate limit reached. Try again later."}
        raise GeminiError(hints.get(exc.code, f"Gemini API error ({exc.code}). Try again later."))
    except Exception as exc:
        if "timeout" in type(exc).__name__.lower():
            raise GeminiError("Gemini took too long to respond. Try again.")
        raise GeminiError("Could not reach Gemini. Check your internet connection and .env settings.")
    if not reply.text:
        raise GeminiError("Gemini returned no text. Try again.")
    return reply.text

def _facts(prediction):
    return json.dumps({k: prediction[k] for k in ("model_name", "probability", "predicted_class", "features", "shap")})

def explain(prediction):
    return _generate(f"{CODES}\nExplain this existing model result in under 200 words, focusing on the largest SHAP "
                     f"contributions. Quote numbers exactly. If shap is null, say factors are unavailable.\n{_facts(prediction)}")

def summarise(prediction):
    return _generate(f"{CODES}\nWrite plain text (no markdown) with headings Summary, Key factors, General educational "
                     f"recommendations, Limitations. Under 300 words. Do not restate a different prediction.\n{_facts(prediction)}")

def chat(history):
    return _generate([{"role": message["role"], "parts": [{"text": message["text"]}]}
                      for message in history])
