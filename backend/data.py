from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW_FILE = DATA_DIR / "processed.cleveland.data"
FEATURES = ["age","sex","cp","trestbps","chol","fbs","restecg","thalach",
            "exang","oldpeak","slope","ca","thal"]
COLUMNS = FEATURES + ["target"]

def load_dataset(path=RAW_FILE):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. Put UCI processed.cleveland.data in the data/ folder."
        )
    df = pd.read_csv(path, header=None, names=COLUMNS, na_values="?", skipinitialspace=True)
    for col in COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["target"]).copy()
    df["target"] = (df["target"] > 0).astype(int)
    return df
