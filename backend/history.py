import json
import pandas as pd
from backend.database import get_conn

def save_prediction(user_id, session_id, model_name, probability, predicted_class, features):
    with get_conn() as con:
        con.execute("""
            INSERT INTO predictions(user_id,session_id,model_name,probability,predicted_class,input_json)
            VALUES(?,?,?,?,?,?)
        """, (user_id, session_id, model_name, float(probability), int(predicted_class),
              json.dumps(features, allow_nan=False)))

def get_history(user_id=None, session_id=None, limit=100):
    if user_id is not None:
        query = """SELECT model_name,probability,predicted_class,input_json,created_at
                   FROM predictions WHERE user_id=? ORDER BY id DESC LIMIT ?"""
        params = (user_id, limit)
    elif session_id:
        query = """SELECT model_name,probability,predicted_class,input_json,created_at
                   FROM predictions WHERE session_id=? AND user_id IS NULL
                   ORDER BY id DESC LIMIT ?"""
        params = (session_id, limit)
    else:
        return pd.DataFrame()
    with get_conn() as con:
        rows = con.execute(query, params).fetchall()
    return pd.DataFrame([dict(r) for r in rows])
