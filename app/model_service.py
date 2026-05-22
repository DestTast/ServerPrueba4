# app/model_service.py - Servicio de prediccion del modelo ML

import pickle
import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any

# Constantes del modelo
MODEL_PATH = "ml/z_alizadeh_model.pkl"
MODEL_VERSION = "3.2-constrained-logreg"
THRESHOLD = 0.5
EXPLAINER_TYPE = "Constrained linear contribution"

FEATURE_ORDER = [
    'Age', 'BMI', 'DM', 'HTN', 'Current Smoker', 'FH',
    'BP', 'FBS', 'LDL', 'HDL', 'TG',
    'Sex_Male', 'Obesity_Y', 'DLP_Y'
]

FEATURE_NAMES_DISPLAY = {
    'Age': 'Edad',
    'BMI': 'IMC',
    'DM': 'Diabetes',
    'HTN': 'Hipertension',
    'Current Smoker': 'Tabaco',
    'FH': 'Antecedente Familiar',
    'BP': 'Presion Arterial',
    'FBS': 'Glucosa Elevada',
    'LDL': 'Colesterol LDL',
    'HDL': 'Colesterol HDL',
    'TG': 'Trigliceridos',
    'Sex_Male': 'Sexo Masculino',
    'Obesity_Y': 'Obesidad',
    'DLP_Y': 'Dislipidemia'
}

# Cargar modelo al importar
_model = None


def get_model():
    """Carga el modelo si no esta cargado."""
    global _model
    if _model is None:
        with open(MODEL_PATH, "rb") as f:
            _model = pickle.load(f)
    return _model


def prepare_features(data) -> pd.DataFrame:
    """Convierte los datos de entrada al formato que espera el modelo."""
    row = {
        'Age': data.Age,
        'BMI': data.BMI,
        'DM': data.DM,
        'HTN': data.HTN,
        'Current Smoker': data.Current_Smoker,
        'FH': data.FH,
        'BP': data.BP,
        'FBS': data.FBS,
        'LDL': data.LDL,
        'HDL': data.HDL,
        'TG': data.TG,
        'Sex_Male': data.Sex,
        'Obesity_Y': data.Obesity,
        'DLP_Y': data.DLP,
    }
    return pd.DataFrame([row])[FEATURE_ORDER]


def predecir(data) -> Tuple[int, float, str]:
    """Realiza prediccion y retorna (prediccion, probabilidad, nivel_preventivo)."""
    model = get_model()
    df = prepare_features(data)

    proba = float(model.predict_proba(df)[:, 1][0])
    pred = int(proba >= THRESHOLD)

    pct = proba * 100
    if pct < 10:
        nivel = "nivel_preventivo_bajo"
    elif pct < 25:
        nivel = "nivel_preventivo_medio"
    elif pct < 40:
        nivel = "prioridad_preventiva_alta"
    elif pct < 60:
        nivel = "prioridad_preventiva_muy_alta"
    else:
        nivel = "prioridad_preventiva_critica"

    return pred, round(proba, 4), nivel


def obtener_metadata() -> Dict[str, Any]:
    """Retorna metadata del modelo."""
    from datetime import datetime
    return {
        "modelVersion": MODEL_VERSION,
        "threshold": THRESHOLD,
        "explainer": EXPLAINER_TYPE,
        "generatedAt": datetime.utcnow().isoformat() + "Z"
    }
