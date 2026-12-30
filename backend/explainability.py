import numpy as np
import pandas as pd
import shap

from backend.data import FEATURES

def explain_prediction(model, background: pd.DataFrame, patient: pd.DataFrame):
    # log-odds for linear models, probability for the others
    classifier = model.named_steps["classifier"]
    preprocessor = model[:-1]
    background = background[FEATURES].copy()
    patient = patient[FEATURES].copy()
    if hasattr(classifier, "feature_importances_"):
        # TreeExplainer operates on the transformed feature space.
        sample = preprocessor.transform(background)
        row = preprocessor.transform(patient)
        explainer = shap.TreeExplainer(classifier)
        values = explainer.shap_values(row)
        if isinstance(values, list):
            values = values[1]
        else:
            values = np.asarray(values)
            if values.ndim == 3:
                values = values[:, :, 1]
        contributions = np.asarray(values).reshape(-1)
    elif hasattr(classifier, "coef_"):
        # Exact for linear models (in log-odds), using the full background set.
        masker = shap.maskers.Independent(preprocessor.transform(background), max_samples=len(background))
        explainer = shap.LinearExplainer(classifier, masker)
        contributions = np.asarray(explainer.shap_values(preprocessor.transform(patient))).reshape(-1)
    else:
        # KernelExplainer receives raw UCI values; the complete pipeline
        # preprocesses each sample exactly once inside predict_proba.
        sample = background.sample(min(30, len(background)), random_state=42)
        predict_fn = lambda arr: model.predict_proba(
            pd.DataFrame(arr, columns=FEATURES)
        )[:, 1]
        explainer = shap.KernelExplainer(predict_fn, sample.to_numpy())
        contributions = np.asarray(
            explainer.shap_values(patient.to_numpy(), nsamples=100)
        ).reshape(-1)
    return pd.DataFrame({"Feature": FEATURES, "SHAP value": contributions}).sort_values(
        "SHAP value", key=lambda s: s.abs(), ascending=False
    )
