from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             roc_auc_score, confusion_matrix, classification_report)
from backend.data import FEATURES, load_dataset

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "reports"

def build_models():
    return {
        "Logistic Regression": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=2000, class_weight="balanced", random_state=42))
        ]),
        "K-Nearest Neighbors": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("classifier", KNeighborsClassifier(n_neighbors=7))
        ]),
        "Random Forest": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("classifier", RandomForestClassifier(n_estimators=400, class_weight="balanced",
                                                  min_samples_leaf=2, random_state=42))
        ])
    }

def train_all(data_path=None):
    df = load_dataset(data_path) if data_path else load_dataset()
    X, y = df[FEATURES], df["target"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=42
    )
    MODEL_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    metrics, fitted = {}, {}
    for name, model in build_models().items():
        cv_scores = cross_validate(model, X_train, y_train, cv=cv,
            scoring={"accuracy":"accuracy","precision":"precision","recall":"recall","f1":"f1","roc_auc":"roc_auc"},
            return_train_score=False)
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        prob = model.predict_proba(X_test)[:, 1]
        metrics[name] = {
            "accuracy": float(accuracy_score(y_test, pred)),
            "precision": float(precision_score(y_test, pred, zero_division=0)),
            "recall": float(recall_score(y_test, pred, zero_division=0)),
            "f1": float(f1_score(y_test, pred, zero_division=0)),
            "roc_auc": float(roc_auc_score(y_test, prob)),
            "cv": {k.replace("test_", ""): {
                "mean": float(np.mean(v)), "std": float(np.std(v))
            } for k, v in cv_scores.items() if k.startswith("test_")},
            "confusion_matrix": confusion_matrix(y_test, pred).tolist()
        }
        fitted[name] = model
        joblib.dump(model, MODEL_DIR / (name.lower().replace(" ", "_").replace("-", "") + ".joblib"))
    best_name = max(metrics, key=lambda n: metrics[n]["cv"]["recall"]["mean"])
    payload = {"models": metrics, "selected_model": best_name,
               "features": FEATURES, "test_size": len(y_test), "train_size": len(y_train)}
    (REPORT_DIR / "evaluation_metrics.json").write_text(json.dumps(payload, indent=2))
    (REPORT_DIR / "dataset_audit.json").write_text(json.dumps({
        "rows": int(len(df)), "features": len(FEATURES),
        "missing_values": int(df[FEATURES].isna().sum().sum()),
        "class_counts": {str(k): int(v) for k,v in y.value_counts().sort_index().items()}
    }, indent=2))
    return fitted, payload

def load_models_and_metrics():
    metric_path = REPORT_DIR / "evaluation_metrics.json"
    if not metric_path.exists():
        return {}, None
    metrics = json.loads(metric_path.read_text())
    models = {}
    for name in metrics["models"]:
        path = MODEL_DIR / (name.lower().replace(" ", "_").replace("-", "") + ".joblib")
        if path.exists():
            models[name] = joblib.load(path)
    return models, metrics
