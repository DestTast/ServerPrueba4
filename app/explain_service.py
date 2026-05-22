# app/explain_service.py - Servicio de explicabilidad del modelo

import numpy as np
from typing import List, Dict, Any
from .model_service import (
    get_model, prepare_features, FEATURE_ORDER,
    FEATURE_NAMES_DISPLAY, THRESHOLD
)


def obtener_explicaciones(data) -> List[Dict[str, Any]]:
    """
    Genera explicaciones de la prediccion usando coeficientes del modelo.
    Retorna lista de impactos ordenados por importancia.
    """
    model = get_model()
    df = prepare_features(data)

    # Extraer componentes del pipeline
    scaler = None
    clf = None
    for name, step in model.steps:
        if hasattr(step, 'transform') and hasattr(step, 'mean_'):
            scaler = step
        if hasattr(step, 'coef_'):
            clf = step

    if clf is None:
        raise ValueError("No se encontro LogisticRegression en el pipeline")

    # Transformar datos con scaler si existe
    X = df.values
    if scaler is not None:
        X_scaled = scaler.transform(X)
    else:
        X_scaled = X

    # Calcular contribuciones: coef * valor_escalado
    coefs = clf.coef_[0]
    contributions = coefs * X_scaled[0]

    # Calcular total para porcentajes
    abs_contributions = np.abs(contributions)
    total_abs = np.sum(abs_contributions)

    # Crear lista de explicaciones para TODAS las variables
    explicaciones = []
    for i, feature in enumerate(FEATURE_ORDER):
        contribution = float(contributions[i])
        abs_contrib = float(abs_contributions[i])
        value = float(df[feature].iloc[0])

        if contribution > 0.001:
            direccion = "aumenta el riesgo"
        elif contribution < -0.001:
            direccion = "reduce el riesgo"
        else:
            direccion = "sin impacto significativo"

        porcentaje = (abs_contrib / total_abs * 100) if total_abs > 0 else 0

        explicaciones.append({
            "variable": feature,
            "variable_display": FEATURE_NAMES_DISPLAY.get(feature, feature),
            "impacto": round(abs_contrib, 4),
            "impactoExplicativo": round(contribution, 4),
            "direccion": direccion,
            "porcentaje": round(porcentaje, 2),
            "valor": value
        })

    # Ordenar por impacto absoluto descendente
    explicaciones.sort(key=lambda x: x["impacto"], reverse=True)

    return explicaciones


def obtener_top_explicaciones(data, top_n: int = 5) -> List[Dict[str, Any]]:
    """Retorna las top N variables mas influyentes."""
    todas = obtener_explicaciones(data)
    return todas[:top_n]
