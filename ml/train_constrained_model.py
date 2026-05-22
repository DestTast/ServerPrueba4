from pathlib import Path
import pickle
import sys

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from app.constrained_logistic import ConstrainedLogisticRegression

DATA_PATH = BASE_DIR / "Z-Alizadeh sani dataset.xlsx"
MODEL_PATH = BASE_DIR / "z_alizadeh_model.pkl"
METRICS_PATH = BASE_DIR / "metrics_constrained.txt"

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

FEATURE_ORDER = [
    "Age",
    "BMI",
    "DM",
    "HTN",
    "Current Smoker",
    "FH",
    "BP",
    "FBS",
    "LDL",
    "HDL",
    "TG",
    "Sex_Male",
    "Obesity_Y",
    "DLP_Y",
]

EXPECTED_SIGNS = {
    "Age": 1,
    "BMI": 1,
    "DM": 1,
    "HTN": 1,
    "Current Smoker": 1,
    "FH": 1,
    "BP": 1,
    "FBS": 1,
    "LDL": 1,
    "HDL": -1,
    "TG": 1,
    "Sex_Male": 1,
    "Obesity_Y": 1,
    "DLP_Y": 1,
}


def load_data():
    df = pd.read_excel(DATA_PATH)
    x = df[FEATURES].copy()
    y = df["Cath"].astype(str).str.upper().eq("CAD").astype(int)
    x = pd.get_dummies(x, drop_first=True)
    for column in x.columns:
        x[column] = pd.to_numeric(x[column], errors="coerce")
    return x[FEATURE_ORDER], y


def build_model():
    return Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "clf",
                ConstrainedLogisticRegression(
                    sign_constraints=[EXPECTED_SIGNS[col] for col in FEATURE_ORDER],
                    C=0.1,
                    min_abs_coef=0.03,
                    max_iter=2000,
                ),
            ),
        ]
    )


def main():
    x, y = load_data()
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.20, random_state=42, stratify=y
    )

    model = build_model()
    model.fit(x_train, y_train)

    pred = model.predict(x_test)
    proba = model.predict_proba(x_test)[:, 1]
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_auc = cross_val_score(model, x, y, cv=cv, scoring="roc_auc")

    clf = model.named_steps["clf"]
    coef_rows = []
    for feature, coef in zip(FEATURE_ORDER, clf.coef_[0]):
        expected = EXPECTED_SIGNS[feature]
        ok = coef >= 0 if expected > 0 else coef <= 0
        coef_rows.append(f"{feature:16s} coef={coef: .6f} expected={expected:+d} ok={ok}")

    report = []
    report.append("Z-Alizadeh Sani - Constrained Logistic Regression")
    report.append("=" * 56)
    report.append("")
    report.append(f"Rows: {len(x)}")
    report.append(f"Features: {x.shape[1]} ({', '.join(FEATURE_ORDER)})")
    report.append(f"Positive rate: {y.mean():.4f}")
    report.append("")
    report.append("Hold-out metrics")
    report.append(f"accuracy:  {accuracy_score(y_test, pred):.6f}")
    report.append(f"precision: {precision_score(y_test, pred, zero_division=0):.6f}")
    report.append(f"recall:    {recall_score(y_test, pred, zero_division=0):.6f}")
    report.append(f"f1:        {f1_score(y_test, pred, zero_division=0):.6f}")
    report.append(f"roc_auc:   {roc_auc_score(y_test, proba):.6f}")
    report.append("")
    report.append(f"5-fold CV ROC-AUC: {cv_auc.mean():.6f} +/- {cv_auc.std():.6f}")
    report.append("")
    report.append("Confusion matrix")
    report.append(str(confusion_matrix(y_test, pred)))
    report.append("")
    report.append("Classification report")
    report.append(classification_report(y_test, pred, digits=4))
    report.append("")
    report.append("Clinical sign constraints")
    report.extend(coef_rows)

    METRICS_PATH.write_text("\n".join(report), encoding="utf-8")
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    print("\n".join(report))
    print(f"\nSaved model: {MODEL_PATH}")


if __name__ == "__main__":
    main()
