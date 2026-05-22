# app/clinical_indices.py - Calculo de indices clinicos

from typing import Dict

# Constantes para niveles preventivos
NIVELES_PREVENTIVOS = {
    (0.0, 2.9): "nivel_preventivo_bajo",
    (3.0, 5.9): "nivel_preventivo_moderado",
    (6.0, 7.9): "prioridad_preventiva_alta",
    (8.0, 10.0): "prioridad_preventiva_muy_alta"
}


def obtener_nivel_preventivo(score: float) -> str:
    """Convierte un score (0-10) a nivel preventivo."""
    if score < 3.0:
        return "nivel_preventivo_bajo"
    elif score < 6.0:
        return "nivel_preventivo_moderado"
    elif score < 8.0:
        return "prioridad_preventiva_alta"
    else:
        return "prioridad_preventiva_muy_alta"


def obtener_nivel_por_probabilidad(proba: float) -> str:
    """Clasifica la probabilidad del modelo con rangos mas claros para UI."""
    pct = proba * 100
    if pct < 10:
        return "nivel_preventivo_bajo"
    if pct < 25:
        return "nivel_preventivo_medio"
    if pct < 40:
        return "prioridad_preventiva_alta"
    if pct < 60:
        return "prioridad_preventiva_muy_alta"
    return "prioridad_preventiva_critica"


def calcular_ica(waist_cm: float | None, height_cm: float | None) -> float | None:
    """Calcula indice cintura-altura si existen ambos datos."""
    if waist_cm is None or height_cm is None or height_cm <= 0:
        return None
    return round(waist_cm / height_cm, 3)


def clasificar_imc(bmi: float) -> str:
    if bmi < 18.5:
        return "bajo_peso"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "sobrepeso"
    if bmi < 35:
        return "obesidad_i"
    if bmi < 40:
        return "obesidad_ii"
    return "obesidad_iii_severa"


def clasificar_ica(ica: float | None) -> str | None:
    if ica is None:
        return None
    if ica < 0.50:
        return "bajo_riesgo_abdominal"
    if ica < 0.60:
        return "riesgo_abdominal_aumentado"
    return "riesgo_abdominal_alto"


def obtener_antropometria(data) -> Dict[str, object]:
    """Resumen antropometrico para trazabilidad del calculo de obesidad."""
    ica = calcular_ica(getattr(data, "WaistCm", None), getattr(data, "HeightCm", None))
    return {
        "bmi": round(float(data.BMI), 2),
        "imcCategoria": clasificar_imc(float(data.BMI)),
        "waistCm": getattr(data, "WaistCm", None),
        "heightCm": getattr(data, "HeightCm", None),
        "ica": ica,
        "icaCategoria": clasificar_ica(ica),
        "obesityForModel": int(data.Obesity),
        "criterioObesity": obtener_criterio_obesidad(data, ica),
        "alertasAtipicas": detectar_valores_atipicos(data, ica),
    }


def detectar_valores_atipicos(data, ica: float | None = None) -> list[Dict[str, object]]:
    """Detecta valores extremos que conviene verificar antes de interpretar."""
    if ica is None:
        ica = calcular_ica(getattr(data, "WaistCm", None), getattr(data, "HeightCm", None))

    alertas = []

    def add(variable: str, valor, nivel: str, mensaje: str):
        alertas.append({
            "variable": variable,
            "valor": valor,
            "nivel": nivel,
            "mensaje": mensaje,
        })

    bmi = float(data.BMI)
    weight = getattr(data, "WeightKg", None)
    height = getattr(data, "HeightCm", None)
    waist = getattr(data, "WaistCm", None)

    if bmi < 16:
        add("BMI", round(bmi, 2), "critico_bajo", "IMC muy bajo: verifica peso y altura; si el dato es correcto, considera orientacion profesional.")
    elif bmi < 18.5:
        add("BMI", round(bmi, 2), "bajo", "IMC bajo: verifica peso y altura para interpretar correctamente el resultado.")

    if weight is not None and weight < 40:
        add("WeightKg", weight, "atipico_bajo", "Peso muy bajo para adulto: verifica el dato ingresado.")
    if height is not None and (height < 140 or height > 210):
        add("HeightCm", height, "atipico", "Altura fuera de rango habitual: verifica que este en centimetros.")
    if waist is not None and waist < 55:
        add("WaistCm", waist, "atipico_bajo", "Cintura muy baja: verifica la medicion a la altura del ombligo.")
    if ica is not None and ica < 0.35:
        add("ICA", ica, "atipico_bajo", "Indice cintura-altura muy bajo: verifica altura y cintura.")
    if bmi >= 40 and ica is not None and ica < 0.50:
        add("BMI_ICA", {"BMI": round(bmi, 2), "ICA": ica}, "inconsistente", "IMC muy alto con ICA bajo: revisa peso, altura y cintura antes de interpretar.")

    if data.BP < 90:
        add("BP", data.BP, "atipico_bajo", "Presion sistolica baja: verifica la medicion y considera orientacion si hay sintomas.")
    if data.LDL < 40:
        add("LDL", data.LDL, "atipico_bajo", "LDL muy bajo: verifica unidades o resultado de laboratorio.")
    if data.HDL > 100:
        add("HDL", data.HDL, "atipico_alto", "HDL muy alto: verifica unidades o resultado de laboratorio.")
    if data.TG < 40:
        add("TG", data.TG, "atipico_bajo", "Trigliceridos muy bajos: verifica unidades o resultado de laboratorio.")

    return alertas


def obtener_criterio_obesidad(data, ica: float | None = None) -> str:
    if ica is None:
        ica = calcular_ica(getattr(data, "WaistCm", None), getattr(data, "HeightCm", None))
    if data.BMI >= 40:
        return "IMC >= 40: obesidad severa"
    if data.BMI >= 30:
        return "IMC >= 30"
    if ica is not None and ica >= 0.60:
        return "ICA >= 0.60"
    if ica is not None and data.BMI >= 25 and ica >= 0.50:
        return "IMC >= 25 e ICA >= 0.50"
    if int(data.Obesity) == 1:
        return "Obesity informado por formulario"
    return "sin criterio de obesidad para el modelo"


def calcular_indice_lipidico(ldl: float, hdl: float, tg: float, dlp: int) -> float:
    """Calcula indice lipidico (0-10)."""
    score = 0.0

    # LDL elevado
    if ldl >= 130:
        score += 2.5
    if ldl >= 160:
        score += 1.5
    if ldl >= 190:
        score += 1.0

    # HDL bajo (factor protector reducido)
    if hdl < 40:
        score += 2.0

    # Trigliceridos elevados
    if tg >= 150:
        score += 2.0
    if tg >= 500:
        score += 2.0

    # Dislipidemia diagnosticada
    if dlp == 1:
        score += 2.0

    return min(10.0, max(0.0, round(score, 2)))


def calcular_indice_metabolico(dm: int, obesity: int, fbs: int, bmi: float, ica: float | None = None) -> float:
    """Calcula indice metabolico (0-10)."""
    score = 0.0

    # Diabetes
    if dm == 1:
        score += 3.0

    # Obesidad
    if obesity == 1:
        score += 2.0
    if ica is not None and ica >= 0.60:
        score += 1.0

    # Glucosa en ayunas elevada
    if fbs == 1:
        score += 2.0

    # IMC elevado
    if bmi >= 30:
        score += 1.5
    if bmi >= 35:
        score += 1.5

    return min(10.0, max(0.0, round(score, 2)))


def calcular_indice_cardiovascular(htn: int, bp: float, fh: int, smoker: int) -> float:
    """Calcula indice cardiovascular (0-10)."""
    score = 0.0

    # Hipertension diagnosticada
    if htn == 1:
        score += 2.5

    # Presion arterial elevada
    if bp >= 130:
        score += 1.0
    if bp >= 140:
        score += 2.0
    if bp >= 160:
        score += 1.5
    if bp >= 180:
        score += 1.5

    # Antecedente familiar
    if fh == 1:
        score += 2.0

    # Fumador
    if smoker == 1:
        score += 2.0

    return min(10.0, max(0.0, round(score, 2)))


def calcular_todos_indices(data) -> Dict[str, float]:
    """Calcula todos los indices clinicos."""
    ica = calcular_ica(getattr(data, "WaistCm", None), getattr(data, "HeightCm", None))
    idx_lipidico = calcular_indice_lipidico(
        data.LDL, data.HDL, data.TG, data.DLP
    )
    idx_metabolico = calcular_indice_metabolico(
        data.DM, data.Obesity, data.FBS, data.BMI, ica
    )
    idx_cv = calcular_indice_cardiovascular(
        data.HTN, data.BP, data.FH, data.Current_Smoker
    )

    return {
        "cardiovascular": idx_cv,
        "lipidico": idx_lipidico,
        "metabolico": idx_metabolico
    }


def obtener_dominios_resumen(indices: Dict[str, float]) -> Dict[str, Dict]:
    """Genera resumen de dominios con niveles preventivos."""
    resumen = {}
    for dominio, score in indices.items():
        resumen[dominio] = {
            "nivelPreventivo": obtener_nivel_preventivo(score),
            "score": score
        }
    return resumen
