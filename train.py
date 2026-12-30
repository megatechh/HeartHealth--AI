from backend.database import init_db
from backend.ml import train_all

if __name__ == "__main__":
    init_db()
    fitted, report = train_all()
    print("Training complete.")
    print("Selected model (highest mean 5-fold CV recall):", report["selected_model"])
    for name, metrics in report["models"].items():
        print(name, "accuracy=", round(metrics["accuracy"], 4),
              "recall=", round(metrics["recall"], 4),
              "cv_recall=", round(metrics["cv"]["recall"]["mean"], 4))
