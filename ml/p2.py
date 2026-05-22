from pathlib import Path
import pickle

import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "Z-Alizadeh sani dataset.xlsx"
MODEL_PATH = BASE_DIR / "z_alizadeh_model.pkl"
METRICS_PATH = BASE_DIR / "metrics.txt"

FEATURES = [
    "Age",
    "Sex",
    "BMI",
    "DM",
    "HTN",
    "Current Smoker",
    "FH",
    "Obesity",
    "DLP",
    "BP",
    "FBS",
    "LDL",
    "HDL",
    "TG",
]


def load_data():
    df = pd.read_excel(DATA_PATH)
    x = df[FEATURES].copy()
    y = df["Cath"].astype(str).str.upper().eq("CAD").astype(int)

    x = pd.get_dummies(x, drop_first=True)
    for column in x.columns:
        x[column] = pd.to_numeric(x[column], errors="coerce")

    return x, y


def build_models():
    return {
        "LogReg": make_pipeline(
            SimpleImputer(strategy="median"),
            StandardScaler(),
            LogisticRegression(max_iter=2500, class_weight="balanced"),
        ),
        "RF": make_pipeline(
            SimpleImputer(strategy="median"),
            RandomForestClassifier(
                n_estimators=350,
                max_depth=8,
                min_samples_leaf=5,
                random_state=42,
                n_jobs=-1,
                class_weight="balanced",
            ),
        ),
        "GB": make_pipeline(
            SimpleImputer(strategy="median"),
            GradientBoostingClassifier(random_state=42),
        ),
        "XGB": make_pipeline(
            SimpleImputer(strategy="median"),
            XGBClassifier(
                n_estimators=260,
                max_depth=3,
                learning_rate=0.04,
                subsample=0.9,
                colsample_bytree=0.9,
                eval_metric="logloss",
                random_state=42,
                n_jobs=-1,
            ),
        ),
        "LGBM": make_pipeline(
            SimpleImputer(strategy="median"),
            LGBMClassifier(
                n_estimators=260,
                learning_rate=0.04,
                num_leaves=16,
                subsample=0.9,
                colsample_bytree=0.9,
                random_state=42,
                n_jobs=-1,
                verbose=-1,
            ),
        ),
    }


def main():
    x, y = load_data()
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    rows = []
    best_name = None
    best_model = None
    best_pred = None
    best_auc = -1.0

    for name, model in build_models().items():
        model.fit(x_train, y_train)
        pred = model.predict(x_test)
        proba = model.predict_proba(x_test)[:, 1]

        metrics = {
            "model": name,
            "accuracy": accuracy_score(y_test, pred),
            "precision": precision_score(y_test, pred, zero_division=0),
            "recall": recall_score(y_test, pred, zero_division=0),
            "f1": f1_score(y_test, pred, zero_division=0),
            "roc_auc": roc_auc_score(y_test, proba),
        }
        rows.append(metrics)

        if metrics["roc_auc"] > best_auc:
            best_auc = metrics["roc_auc"]
            best_name = name
            best_model = model
            best_pred = pred

    results = pd.DataFrame(rows).sort_values(
        ["roc_auc", "f1", "recall"], ascending=False
    )
    results.to_csv(BASE_DIR / "all_model_metrics.csv", index=False)

    report_lines = []
    report_lines.append("Z-Alizadeh Sani - Coronary Artery Disease")
    report_lines.append("=" * 48)
    report_lines.append("")
    report_lines.append(f"Rows: {len(x)}")
    report_lines.append(f"Features: {x.shape[1]}")
    report_lines.append(f"Positive rate: {y.mean():.4f}")
    report_lines.append("")
    report_lines.append("Models")
    report_lines.append(results.to_string(index=False))
    report_lines.append("")
    report_lines.append(f"Best model by ROC-AUC: {best_name}")
    report_lines.append("")
    report_lines.append("Confusion matrix")
    report_lines.append(str(confusion_matrix(y_test, best_pred)))
    report_lines.append("")
    report_lines.append("Classification report")
    report_lines.append(classification_report(y_test, best_pred, digits=4))

    METRICS_PATH.write_text("\n".join(report_lines), encoding="utf-8")

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(best_model, f)

    print(results.to_string(index=False))
    print("")
    print(f"Best model: {best_name}")
    print(f"Saved model to: {MODEL_PATH}")
    print(f"Saved metrics to: {METRICS_PATH}")


if __name__ == "__main__":
    main()
