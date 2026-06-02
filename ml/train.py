import argparse
import json
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


TARGET = "target"
NUMERIC_FEATURES = ["age", "trestbps", "chol", "thalach", "oldpeak", "ca"]
CATEGORICAL_FEATURES = ["sex", "cp", "fbs", "restecg", "exang", "slope", "thal"]


def build_preprocessor() -> ColumnTransformer:
    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, NUMERIC_FEATURES),
            ("categorical", categorical_pipeline, CATEGORICAL_FEATURES),
        ]
    )


def evaluate(model: Pipeline, x_test: pd.DataFrame, y_test: pd.Series) -> dict:
    probabilities = model.predict_proba(x_test)[:, 1]
    labels = (probabilities >= 0.5).astype(int)
    return {
        "roc_auc": round(roc_auc_score(y_test, probabilities), 4),
        "accuracy": round(accuracy_score(y_test, labels), 4),
        "precision": round(precision_score(y_test, labels, zero_division=0), 4),
        "recall": round(recall_score(y_test, labels, zero_division=0), 4),
        "f1": round(f1_score(y_test, labels, zero_division=0), 4),
    }


def save_model(model: Pipeline, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        import skops.io as sio

        sio.dump(model, out_path)
    except ImportError:
        import joblib

        fallback = out_path.with_suffix(".joblib")
        joblib.dump(model, fallback)
        print(f"skops is unavailable; saved joblib artifact to {fallback}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Train the HeartGuard AI heart risk model.")
    parser.add_argument("--data", required=True, help="Path to UCI-style heart CSV")
    parser.add_argument("--out", required=True, help="Output model artifact path")
    args = parser.parse_args()

    data_path = Path(args.data)
    out_path = Path(args.out)
    df = pd.read_csv(data_path)

    missing = set(NUMERIC_FEATURES + CATEGORICAL_FEATURES + [TARGET]) - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    x = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = df[TARGET].astype(int)
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    candidates = {
        "logistic_regression": LogisticRegression(max_iter=2000, class_weight="balanced"),
        "random_forest": RandomForestClassifier(
            n_estimators=300,
            min_samples_leaf=4,
            random_state=42,
            class_weight="balanced_subsample",
        ),
    }

    results = {}
    best_name = ""
    best_model = None
    best_auc = -1.0

    for name, classifier in candidates.items():
        model = Pipeline(
            steps=[
                ("preprocessor", build_preprocessor()),
                ("classifier", classifier),
            ]
        )
        model.fit(x_train, y_train)
        metrics = evaluate(model, x_test, y_test)
        results[name] = metrics
        if metrics["roc_auc"] > best_auc:
            best_auc = metrics["roc_auc"]
            best_name = name
            best_model = model

    if best_model is None:
        raise RuntimeError("No model was trained")

    save_model(best_model, out_path)
    metrics_path = out_path.with_suffix(".metrics.json")
    metrics_path.write_text(
        json.dumps({"selected_model": best_name, "candidates": results}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"selected_model": best_name, "metrics": results[best_name]}, indent=2))


if __name__ == "__main__":
    main()

