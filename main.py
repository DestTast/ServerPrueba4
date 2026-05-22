# main.py - Backend para Deteccion de Riesgo Coronario (Z-Alizadeh Sani)
# Modelo: sklearn Pipeline con LogisticRegression
# Version: 3.1 - Con recomendaciones preventivas

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

# Importar esquemas y servicios
from app.schemas import UserData
from app.model_service import (
    predecir, obtener_metadata, prepare_features, get_model,
    FEATURE_ORDER, THRESHOLD, MODEL_VERSION
)
from app.explain_service import obtener_explicaciones, obtener_top_explicaciones
from app.clinical_indices import (
    calcular_todos_indices, obtener_dominios_resumen, obtener_nivel_preventivo,
    obtener_antropometria, obtener_nivel_por_probabilidad
)
from app.recommendation_service import (
    generar_recomendaciones, obtener_scoring_info, calcular_nivel_preventivo_final
)
from app.plan_service import generar_plan_semanal

# Inicializar API
app = FastAPI(
    title="Coronary Risk API - Z-Alizadeh Sani",
    description="API para prediccion de riesgo coronario y recomendaciones preventivas. "
                "Esta API genera recomendaciones preventivas y educativas, NO diagnosticos medicos.",
    version="3.3"
)

# CORS para Flutter
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pre-cargar modelo al iniciar
get_model()


# ENDPOINT: HEALTH CHECK
@app.get("/")
def health_check():
    return {
        "status": "ok",
        "message": "Coronary Risk API v3.3 - Z-Alizadeh Sani",
        "threshold": THRESHOLD,
        "features": len(FEATURE_ORDER),
        "disclaimer": "Esta API genera recomendaciones preventivas y educativas, NO diagnosticos medicos."
    }


def formatear_variables_influyentes_modelo(data, top_n: int = 5):
    """Variables mas influyentes para UI, sin usar etiqueta SHAP."""
    variables = []
    explicaciones = obtener_top_explicaciones(data, top_n=14)
    seleccion = [
        exp for exp in explicaciones
        if exp["variable"] not in {"Age", "Sex_Male"}
    ][:top_n]

    total = sum(abs(exp["impactoExplicativo"]) for exp in seleccion)
    for exp in seleccion:
        porcentaje_ui = (
            abs(exp["impactoExplicativo"]) / total * 100
            if total > 0 else exp["porcentaje"]
        )
        estado = _estado_variable_resultado(exp["variable"], data)

        variables.append({
            "variable": exp["variable"],
            "nombre": exp["variable_display"],
            "valor": exp["valor"],
            "impacto": exp["impacto"],
            "contribucion": exp["impactoExplicativo"],
            "direccion": exp["direccion"],
            "estado": estado,
            "porcentaje": round(porcentaje_ui, 2),
            "metodo": "contribucion_lineal_modelo"
        })
    return variables


def _estado_variable_resultado(variable, data):
    """Estado semantico para UI, basado en rangos clinico-preventivos."""
    if variable in {"BP", "HTN"}:
        return "alterada_aumenta_prioridad" if data.BP >= 130 or data.HTN == 1 else "favorable_reduce_prioridad"
    if variable == "LDL":
        return "alterada_aumenta_prioridad" if data.LDL >= 130 or data.DLP == 1 else "favorable_reduce_prioridad"
    if variable == "HDL":
        return "alterada_aumenta_prioridad" if data.HDL < 40 else "favorable_reduce_prioridad"
    if variable == "TG":
        return "alterada_aumenta_prioridad" if data.TG >= 150 or data.DLP == 1 else "favorable_reduce_prioridad"
    if variable == "DM":
        return "alterada_aumenta_prioridad" if data.DM == 1 else "favorable_reduce_prioridad"
    if variable == "FBS":
        return "alterada_aumenta_prioridad" if data.FBS == 1 else "favorable_reduce_prioridad"
    if variable == "Current Smoker":
        return "alterada_aumenta_prioridad" if data.Current_Smoker == 1 else "favorable_reduce_prioridad"
    if variable == "FH":
        return "alterada_aumenta_prioridad" if data.FH == 1 else "favorable_reduce_prioridad"
    if variable == "BMI":
        return "alterada_aumenta_prioridad" if data.BMI >= 25 else "favorable_reduce_prioridad"
    if variable == "Obesity_Y":
        return "alterada_aumenta_prioridad" if int(data.Obesity) == 1 else "favorable_reduce_prioridad"
    if variable == "DLP_Y":
        return "alterada_aumenta_prioridad" if data.DLP == 1 else "favorable_reduce_prioridad"
    return "informativa"


def calcular_simulacion_futura(data):
    """Simula riesgo futuro manteniendo constantes los demas factores."""
    if data.Age < 40:
        edad_futura = 40
    elif data.Age < 65:
        edad_futura = 65
    else:
        return None

    futuro = data.model_copy(update={"Age": edad_futura})
    _, proba_futura, nivel_futuro = predecir(futuro)
    diferencia = round((proba_futura - predecir(data)[1]) * 100, 2)
    return {
        "edadActual": data.Age,
        "edadFutura": edad_futura,
        "probabilidadFutura": proba_futura,
        "probabilidadFuturaPct": round(proba_futura * 100, 2),
        "nivelFuturo": obtener_nivel_por_probabilidad(proba_futura),
        "diferenciaPuntosPorcentuales": diferencia,
        "supuesto": "Se mantiene constante el perfil clinico y de estilo de vida; solo cambia la edad.",
        "tipo": "simulacion_educativa_no_diagnostica"
    }


def formatear_factores_desde_recomendaciones(recomendaciones, top_n: int = 5):
    """Factores accionables que explican por que se generaron recomendaciones."""
    factores = []
    for rec in recomendaciones[:top_n]:
        factores.append({
            "variable": rec.get("variable"),
            "nombre": rec.get("titulo"),
            "dominio": rec.get("dominio"),
            "nivelPreventivo": rec.get("nivelPreventivo"),
            "valor": rec.get("valorPaciente"),
            "impacto": rec.get("impactoExplicativo", 0.0),
            "porcentaje": rec.get("porcentajeExplicativo", 0.0),
            "scorePrioridad": rec.get("scorePrioridad"),
            "metodo": "priorizacion_preventiva"
        })
    return factores


# ENDPOINT: PREDICCION (mantener compatibilidad)
@app.post("/predict")
def predict(data: UserData):
    """Realiza prediccion de riesgo de enfermedad coronaria."""
    try:
        pred, proba, nivel = predecir(data)
        indices = calcular_todos_indices(data)

        # Convertir nivel a formato legible para compatibilidad
        nivel_display = {
            "nivel_preventivo_bajo": "Bajo",
            "nivel_preventivo_medio": "Medio",
            "nivel_preventivo_moderado": "Moderado",
            "prioridad_preventiva_alta": "Alto",
            "prioridad_preventiva_muy_alta": "Muy alto",
            "prioridad_preventiva_critica": "Critico"
        }.get(nivel, nivel)

        return {
            "prediccion": pred,
            "probabilidad": proba,
            "nivel_riesgo": nivel_display,
            "nivelPreventivo": nivel,
            "antropometria": obtener_antropometria(data),
            "simulacionFutura": calcular_simulacion_futura(data),
            "threshold_usado": THRESHOLD,
            "indices": {
                "IDX_Lipidico": indices["lipidico"],
                "IDX_Metabolico": indices["metabolico"],
                "IDX_CV": indices["cardiovascular"]
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en prediccion: {str(e)}")


# ENDPOINT: EXPLICACION (mantener compatibilidad)
@app.post("/explain")
def explain(data: UserData):
    """Genera explicacion de la prediccion usando coeficientes del modelo."""
    try:
        pred, proba, nivel = predecir(data)
        explicaciones = obtener_top_explicaciones(data, top_n=5)
        indices = calcular_todos_indices(data)

        # Formatear para compatibilidad con frontend existente
        explicacion_formateada = []
        for exp in explicaciones:
            explicacion_formateada.append({
                "variable": exp["variable_display"],
                "variable_original": exp["variable"],
                "impacto": exp["impacto"],
                "shap_value": exp["impactoExplicativo"],
                "direccion": exp["direccion"],
                "porcentaje": exp["porcentaje"],
                "valor": exp["valor"]
            })

        nivel_display = {
            "nivel_preventivo_bajo": "Bajo",
            "nivel_preventivo_medio": "Medio",
            "nivel_preventivo_moderado": "Moderado",
            "prioridad_preventiva_alta": "Alto",
            "prioridad_preventiva_muy_alta": "Muy alto",
            "prioridad_preventiva_critica": "Critico"
        }.get(nivel, nivel)

        return {
            "prediccion": pred,
            "probabilidad": proba,
            "nivel_riesgo": nivel_display,
            "nivelPreventivo": nivel,
            "antropometria": obtener_antropometria(data),
            "simulacionFutura": calcular_simulacion_futura(data),
            "explicacion": explicacion_formateada,
            "variables_influyentes": explicacion_formateada,
            "impactos": explicacion_formateada,
            "indices": {
                "IDX_Lipidico": indices["lipidico"],
                "IDX_Metabolico": indices["metabolico"],
                "IDX_CV": indices["cardiovascular"]
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en explicacion: {str(e)}")


# ENDPOINT: RECOMENDACIONES PREVENTIVAS (NUEVO)
@app.post("/recommend")
def recommend(data: UserData):
    """
    Genera recomendaciones preventivas personalizadas con plan semanal.

    IMPORTANTE: Este endpoint genera recomendaciones preventivas y educativas,
    NO diagnosticos medicos ni indicaciones clinicas.
    """
    try:
        # 1. Obtener prediccion y nivel preventivo
        pred, proba, nivel_modelo = predecir(data)

        # 2. Calcular indices clinicos
        indices = calcular_todos_indices(data)
        nivel_final = calcular_nivel_preventivo_final(proba, indices)

        # 3. Generar recomendaciones ordenadas por prioridad
        recomendaciones = generar_recomendaciones(data)

        # 4. Mantener campo por compatibilidad, sin usar plan semanal como eje.
        plan_semanal = []

        # 5. Obtener resumen de dominios
        dominios_resumen = obtener_dominios_resumen(indices)

        # 6. Obtener variables del modelo para la torta del resultado
        variables_modelo = formatear_variables_influyentes_modelo(data, top_n=14)
        factores_preventivos = formatear_factores_desde_recomendaciones(recomendaciones, top_n=5)

        # 7. Construir respuesta completa
        return {
            "metadata": obtener_metadata(),
            "resultado": {
                "probabilidad": proba,
                "nivelPreventivo": nivel_final,
                "nivelModelo": nivel_modelo,
                "indices": {
                    "cardiovascular": indices["cardiovascular"],
                    "lipidico": indices["lipidico"],
                    "metabolico": indices["metabolico"]
                },
                "antropometria": obtener_antropometria(data),
                "simulacionFutura": calcular_simulacion_futura(data)
            },
            "scoring": obtener_scoring_info(),
            "variablesInfluyentesModelo": variables_modelo,
            "variablesInfluyentes": variables_modelo,
            "factoresPreventivos": factores_preventivos,
            "factoresPrincipales": factores_preventivos,
            "recomendaciones": recomendaciones,
            "plan_semanal": plan_semanal,
            "dominios_resumen": dominios_resumen,
            "disclaimer": "Orientacion preventiva. Esta app no reemplaza una evaluacion medica profesional."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generando recomendaciones: {str(e)}")


# ENDPOINT: INFO DEL MODELO
@app.get("/model-info")
def model_info():
    return {
        "version": MODEL_VERSION,
        "dataset": "Z-Alizadeh Sani",
        "threshold": THRESHOLD,
        "features": FEATURE_ORDER,
        "n_features": len(FEATURE_ORDER),
        "model_type": "sklearn.pipeline.Pipeline (LogisticRegression)",
        "endpoints": ["/predict", "/explain", "/recommend", "/model-info"],
        "rangos_resultado": {
            "0-9.9": "nivel_preventivo_bajo",
            "10-24.9": "nivel_preventivo_medio",
            "25-39.9": "prioridad_preventiva_alta",
            "40-59.9": "prioridad_preventiva_muy_alta",
            "60+": "prioridad_preventiva_critica"
        },
        "antropometria": "BMI puede enviarse directo o calcularse con WeightKg + HeightCm. WaistCm + HeightCm calculan ICA y ajustan Obesity para el modelo.",
        "disclaimer": "Esta API genera recomendaciones preventivas y educativas, NO diagnosticos medicos."
    }


# Ejecutar (para desarrollo local)
if __name__ == "__main__":
    import uvicorn
    import os

    is_render = os.environ.get("RENDER", False)

    if is_render:
        host = "0.0.0.0"
        port = int(os.environ.get("PORT", 10000))
    else:
        host = "127.0.0.1"
        port = 8000

    print(f"Servidor en {host}:{port}")
    print("Endpoints disponibles: /predict, /explain, /recommend, /model-info")
    uvicorn.run(app, host=host, port=port)
