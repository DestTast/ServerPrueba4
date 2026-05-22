from pathlib import Path
import sys
import warnings

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import (
    GradientBoostingClassifier,
    HistGradientBoostingClassifier,
    RandomForestClassifier,
)
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import StandardScaler

try:
    from xgboost import XGBClassifier
except Exception:  # pragma: no cover - optional dependency
    XGBClassifier = None

try:
    from lightgbm import LGBMClassifier
except Exception:  # pragma: no cover - optional dependency
    LGBMClassifier = None

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from app.constrained_logistic import ConstrainedLogisticRegression

DATA_PATH = BASE_DIR / "Z-Alizadeh sani dataset.xlsx"
OUT_CSV = BASE_DIR / "benchmark_modelos_cardiu.csv"
OUT_MD = BASE_DIR / "benchmark_modelos_cardiu.md"
OUT_PNG = BASE_DIR / "benchmark_modelos_cardiu.png"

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
    for col in x.columns:
        x[col] = pd.to_numeric(x[col], errors="coerce")

    for col in FEATURE_ORDER:
        if col not in x.columns:
            x[col] = 0

    return x[FEATURE_ORDER], y


def constrained_logistic():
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


def build_models():
    models = {
        "Logistic Regression original": make_pipeline(
            SimpleImputer(strategy="median"),
            StandardScaler(),
            LogisticRegression(max_iter=2500, class_weight="balanced"),
        ),
        "Logistic Regression restringida": constrained_logistic(),
        "Random Forest": make_pipeline(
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
        "Gradient Boosting": make_pipeline(
            SimpleImputer(strategy="median"),
            GradientBoostingClassifier(random_state=42),
        ),
        "HistGradientBoosting": make_pipeline(
            SimpleImputer(strategy="median"),
            HistGradientBoostingClassifier(random_state=42, max_iter=180),
        ),
    }

    if XGBClassifier is not None:
        models["XGBoost"] = make_pipeline(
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
        )

    if LGBMClassifier is not None:
        models["LightGBM"] = make_pipeline(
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
        )

    return models


def metric_row(name, model, x_train, x_test, y_train, y_test, x_all, y_all):
    model.fit(x_train, y_train)
    pred = model.predict(x_test)
    proba = model.predict_proba(x_test)[:, 1]

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_validate(
        model,
        x_all,
        y_all,
        cv=cv,
        scoring={
            "roc_auc": "roc_auc",
            "f1": "f1",
            "precision": "precision",
            "recall": "recall",
            "average_precision": "average_precision",
        },
        n_jobs=-1,
        error_score="raise",
    )

    interpretability = {
        "Logistic Regression restringida": 5,
        "Logistic Regression original": 4,
        "Random Forest": 3,
        "Gradient Boosting": 3,
        "HistGradientBoosting": 3,
        "XGBoost": 2,
        "LightGBM": 2,
    }.get(name, 3)

    thesis_score = (
        0.40 * roc_auc_score(y_test, proba)
        + 0.25 * f1_score(y_test, pred, zero_division=0)
        + 0.20 * (interpretability / 5)
        + 0.15 * scores["test_roc_auc"].mean()
    )

    return {
        "modelo": name,
        "accuracy_holdout": accuracy_score(y_test, pred),
        "precision_holdout": precision_score(y_test, pred, zero_division=0),
        "recall_holdout": recall_score(y_test, pred, zero_division=0),
        "f1_holdout": f1_score(y_test, pred, zero_division=0),
        "roc_auc_holdout": roc_auc_score(y_test, proba),
        "pr_auc_holdout": average_precision_score(y_test, proba),
        "roc_auc_cv_media": scores["test_roc_auc"].mean(),
        "roc_auc_cv_std": scores["test_roc_auc"].std(),
        "f1_cv_media": scores["test_f1"].mean(),
        "precision_cv_media": scores["test_precision"].mean(),
        "recall_cv_media": scores["test_recall"].mean(),
        "pr_auc_cv_media": scores["test_average_precision"].mean(),
        "interpretabilidad_1a5": interpretability,
        "puntaje_tesis": thesis_score,
    }


def save_chart(results):
    plot_df = results.sort_values("puntaje_tesis", ascending=True)
    labels = plot_df["modelo"].tolist()
    y = range(len(labels))

    fig, ax = plt.subplots(figsize=(12, 6.8))
    ax.barh([i - 0.22 for i in y], plot_df["roc_auc_holdout"], height=0.22, label="ROC-AUC")
    ax.barh([i for i in y], plot_df["f1_holdout"], height=0.22, label="F1-score")
    ax.barh(
        [i + 0.22 for i in y],
        plot_df["puntaje_tesis"],
        height=0.22,
        label="Puntaje tesis",
    )

    ax.set_yticks(list(y))
    ax.set_yticklabels(labels)
    ax.set_xlim(0, 1)
    ax.set_xlabel("Valor de metrica")
    ax.set_title("Benchmarking del modelo ML de CARDIOU")
    ax.grid(axis="x", alpha=0.25)
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=180)
    plt.close(fig)


def save_markdown(results, rows, positive_rate):
    top = results.iloc[0]
    md = []
    md.append("# Benchmarking del modelo ML de CARDIOU")
    md.append("")
    md.append(f"- Dataset: Z-Alizadeh Sani ({rows} registros).")
    md.append(f"- Variables usadas: {len(FEATURE_ORDER)} variables del formulario.")
    md.append(f"- Proporcion de casos CAD: {positive_rate:.2%}.")
    md.append("- Evaluacion: hold-out estratificado 80/20 + validacion cruzada 5-fold.")
    md.append("")
    md.append("## Resultado recomendado para la diapositiva")
    md.append("")
    md.append(
        f"Modelo seleccionado: **{top['modelo']}**. "
        f"ROC-AUC={top['roc_auc_holdout']:.3f}, "
        f"F1={top['f1_holdout']:.3f}, "
        f"interpretabilidad={top['interpretabilidad_1a5']}/5."
    )
    md.append("")
    md.append("## Tabla resumen")
    md.append("")
    cols = [
        "modelo",
        "roc_auc_holdout",
        "f1_holdout",
        "precision_holdout",
        "recall_holdout",
        "pr_auc_holdout",
        "interpretabilidad_1a5",
        "puntaje_tesis",
    ]
    table = results[cols].copy()
    for col in cols[1:]:
        table[col] = table[col].map(lambda value: f"{value:.3f}")
    md.append("| " + " | ".join(cols) + " |")
    md.append("| " + " | ".join(["---"] * len(cols)) + " |")
    for _, row in table.iterrows():
        md.append("| " + " | ".join(str(row[col]) for col in cols) + " |")
    OUT_MD.write_text("\\n".join(md), encoding="utf-8")


def main():
    warnings.filterwarnings("ignore")
    x, y = load_data()
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.20, random_state=42, stratify=y
    )

    rows = []
    for name, model in build_models().items():
        print(f"Evaluando: {name}")
        rows.append(metric_row(name, model, x_train, x_test, y_train, y_test, x, y))

    results = pd.DataFrame(rows).sort_values(
        ["puntaje_tesis", "roc_auc_holdout", "f1_holdout"], ascending=False
    )
    results.to_csv(OUT_CSV, index=False)
    save_chart(results)
    save_markdown(results, len(x), y.mean())

    print("")
    print(results[["modelo", "roc_auc_holdout", "f1_holdout", "precision_holdout", "recall_holdout", "interpretabilidad_1a5", "puntaje_tesis"]].round(4).to_string(index=False))
    print("")
    print(f"CSV: {OUT_CSV}")
    print(f"MD:  {OUT_MD}")
    print(f"PNG: {OUT_PNG}")


if __name__ == "__main__":
    main()
