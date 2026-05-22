# app/recommendation_service.py - Servicio de generacion de recomendaciones preventivas

from typing import List, Dict, Any
import uuid
from .explain_service import obtener_explicaciones
from .clinical_indices import (
    calcular_todos_indices,
    obtener_nivel_preventivo,
    calcular_ica,
    detectar_valores_atipicos,
)
from .recommendation_data import (
    obtener_datos_recomendacion,
    obtener_dominio,
    obtener_modificabilidad,
    obtener_peso_modificabilidad,
    obtener_peso_dominio,
    RECOMENDACIONES_HABITOS_UNIVERSITARIOS
)

# Pesos de la formula de prioridad
# R_i = 0.45*P_i + 0.25*M_i + 0.20*S_i + 0.10*D_i
PESO_IMPACTO = 0.45
PESO_MODIFICABILIDAD = 0.25
PESO_SEVERIDAD = 0.20
PESO_DOMINIO = 0.10


MAX_RECOMENDACIONES_BAJO_SANO = 3
NIVEL_PREVENTIVO_MUY_ALTO = "prioridad_preventiva_muy_alta"
NIVEL_PREVENTIVO_CRITICO = "prioridad_preventiva_critica"


def obtener_nivel_por_probabilidad(proba: float) -> str:
    """Nivel preventivo sensible para poblacion joven/universitaria."""
    pct = proba * 100
    if pct < 10:
        return "nivel_preventivo_bajo"
    if pct < 25:
        return "nivel_preventivo_medio"
    if pct < 40:
        return "prioridad_preventiva_alta"
    if pct < 60:
        return NIVEL_PREVENTIVO_MUY_ALTO
    return NIVEL_PREVENTIVO_CRITICO


def clasificar_nivel_dato(variable: str, data) -> str:
    """Clasifica la severidad interna del dato: bajo, medio, alto o critico."""
    ica = calcular_ica(getattr(data, "WaistCm", None), getattr(data, "HeightCm", None))

    if variable in {"BP", "HTN"}:
        if data.BP >= 180:
            return "critico"
        if data.BP >= 140 or data.HTN == 1:
            return "alto"
        if data.BP >= 120:
            return "medio"
        return "bajo"

    if variable == "LDL":
        if data.LDL >= 190:
            return "critico"
        if data.LDL >= 130:
            return "alto"
        if data.LDL >= 100:
            return "medio"
        return "bajo"

    if variable == "TG":
        if data.TG >= 500:
            return "critico"
        if data.TG >= 200:
            return "alto"
        if data.TG >= 150:
            return "medio"
        return "bajo"

    if variable == "HDL":
        if data.HDL < 30:
            return "critico"
        if data.HDL < 40:
            return "alto"
        if data.HDL < 50:
            return "medio"
        return "bajo"

    if variable in {"BMI", "Obesity_Y"}:
        if data.BMI >= 40 or (ica is not None and ica >= 0.60):
            return "critico"
        if data.BMI >= 30 or int(data.Obesity) == 1:
            return "alto"
        if data.BMI >= 25 or (ica is not None and ica >= 0.50):
            return "medio"
        return "bajo"

    if variable == "FBS":
        return "alto" if data.FBS == 1 else "bajo"

    if variable == "DM":
        return "critico" if data.DM == 1 else "bajo"

    if variable == "Current Smoker":
        return "critico" if data.Current_Smoker == 1 else "bajo"

    if variable == "FH":
        return "alto" if data.FH == 1 else "bajo"

    if variable == "DLP_Y":
        if data.DLP == 1 and (data.LDL >= 190 or data.TG >= 500 or data.HDL < 30):
            return "critico"
        if data.DLP == 1:
            return "alto"
        return "bajo"

    return "bajo"


def _nivel_rank(nivel: str) -> int:
    orden = {
        "nivel_preventivo_bajo": 0,
        "nivel_preventivo_medio": 1,
        "nivel_preventivo_moderado": 2,
        "prioridad_preventiva_alta": 3,
        NIVEL_PREVENTIVO_MUY_ALTO: 4,
        NIVEL_PREVENTIVO_CRITICO: 5,
    }
    return orden.get(nivel, 0)


def _rank_nivel(rank: int) -> str:
    niveles = [
        "nivel_preventivo_bajo",
        "nivel_preventivo_medio",
        "nivel_preventivo_moderado",
        "prioridad_preventiva_alta",
        NIVEL_PREVENTIVO_MUY_ALTO,
        NIVEL_PREVENTIVO_CRITICO,
    ]
    return niveles[max(0, min(rank, len(niveles) - 1))]


def calcular_nivel_preventivo_final(proba: float, indices: Dict[str, float]) -> str:
    """
    Combina probabilidad del modelo e indices clinicos.

    En estudiantes jovenes la probabilidad absoluta puede ser baja por edad, por
    eso los dominios clinicos alterados elevan el nivel preventivo final.
    """
    nivel_modelo = obtener_nivel_por_probabilidad(proba)
    max_indice = max(indices.values()) if indices else 0.0
    nivel_indices = obtener_nivel_preventivo(max_indice)
    return _rank_nivel(max(_nivel_rank(nivel_modelo), _nivel_rank(nivel_indices)))


def es_perfil_sano(data, indices: Dict[str, float], proba: float) -> bool:
    return (
        proba < 0.05
        and max(indices.values()) < 3.0
        and data.BMI < 25
        and data.BP < 130
        and data.LDL < 130
        and data.HDL >= 40
        and data.TG < 150
        and data.DM == 0
        and data.HTN == 0
        and data.Current_Smoker == 0
        and data.FH == 0
        and data.FBS == 0
        and data.Obesity == 0
        and data.DLP == 0
    )


def variable_requiere_recomendacion(variable: str, data, indices: Dict[str, float]) -> bool:
    """Filtra recomendaciones correctivas solo cuando el valor/dominio lo justifica."""
    if variable == "HTN":
        return data.HTN == 1
    if variable == "BP":
        return data.BP >= 130 or data.HTN == 1
    if variable == "Current Smoker":
        return data.Current_Smoker == 1
    if variable == "FH":
        return data.FH == 1
    if variable == "LDL":
        return data.LDL >= 130 or data.DLP == 1
    if variable == "HDL":
        return data.HDL < 40
    if variable == "TG":
        return data.TG >= 150 or data.DLP == 1
    if variable == "DLP_Y":
        return data.DLP == 1 or indices.get("lipidico", 0) >= 6
    if variable == "DM":
        return data.DM == 1
    if variable == "FBS":
        return data.FBS == 1
    if variable == "Obesity_Y":
        ica = calcular_ica(getattr(data, "WaistCm", None), getattr(data, "HeightCm", None))
        return data.Obesity == 1 or data.BMI >= 30 or (ica is not None and ica >= 0.50)
    if variable == "BMI":
        return data.BMI >= 25
    return False


def _es_recomendacion_critica(rec: Dict[str, Any], data) -> bool:
    """Prioriza factores clinicos accionables cuando estan presentes."""
    if rec.get("nivelDato") in {"critico", "atipico"}:
        return True
    variable = rec.get("variable")
    if variable == "Current Smoker" and data.Current_Smoker == 1:
        return True
    if variable in {"HTN", "BP"} and (data.HTN == 1 or data.BP >= 140):
        return True
    if variable in {"DM", "FBS"} and (data.DM == 1 or data.FBS == 1):
        return True
    return False


def _rank_nivel_dato(rec: Dict[str, Any]) -> int:
    """Ordena recomendaciones por gravedad del dato antes que por score."""
    nivel_dato = rec.get("nivelDato")
    if nivel_dato == "atipico":
        return 6
    if nivel_dato == "critico":
        return 5

    nivel = rec.get("nivelPreventivo", "")
    return _nivel_rank(nivel)


def _grupo_recomendacion(rec: Dict[str, Any]) -> str:
    """
    Agrupa recomendaciones equivalentes para no repetir el mismo mensaje clinico.

    Ejemplo: IMC y Obesity_Y pueden generar dos textos de obesidad severa; se
    conserva el de mayor prioridad y se evita duplicar la misma accion.
    """
    variable = rec.get("variable", "")
    nivel_dato = rec.get("nivelDato", "")

    if nivel_dato == "atipico":
        return f"atipico:{variable}"
    if variable in {"BMI", "Obesity_Y"}:
        return "antropometria_obesidad"
    if variable in {"BP", "HTN"}:
        return "presion_arterial"
    return variable or f"{rec.get('titulo', '')}:{rec.get('dominio', '')}"


def _deduplicar_recomendaciones(recomendaciones: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Elimina duplicados conservando la recomendacion mas prioritaria."""
    por_grupo: Dict[str, Dict[str, Any]] = {}

    for rec in recomendaciones:
        grupo = _grupo_recomendacion(rec)
        actual = por_grupo.get(grupo)
        if actual is None:
            por_grupo[grupo] = rec
            continue

        nuevo_peso = (_rank_nivel_dato(rec), rec.get("scorePrioridad", 0.0))
        actual_peso = (_rank_nivel_dato(actual), actual.get("scorePrioridad", 0.0))
        if nuevo_peso > actual_peso:
            por_grupo[grupo] = rec

    return list(por_grupo.values())


def priorizar_recomendaciones_criticas(
    recomendaciones: List[Dict[str, Any]],
    data,
) -> List[Dict[str, Any]]:
    """
    Mantiene el score como trazabilidad, pero ordena por gravedad del dato y
    evita recomendaciones repetidas para el mismo grupo clinico.
    """
    unicas = _deduplicar_recomendaciones(recomendaciones)

    prioridad_clinica = {
        "BMI_ICA": -1,
        "BP": 0,
        "HTN": 0,
        "Current Smoker": 1,
        "DM": 2,
        "FBS": 3,
        "LDL": 4,
        "TG": 5,
        "HDL": 6,
        "Obesity_Y": 7,
        "BMI": 8,
        "DLP_Y": 9,
        "FH": 10,
    }

    unicas.sort(
        key=lambda x: (
            -_rank_nivel_dato(x),
            prioridad_clinica.get(x.get("variable"), 99),
            -x.get("scorePrioridad", 0.0),
        )
    )
    return unicas


def enriquecer_textos_recomendacion(datos_rec: Dict[str, Any]) -> Dict[str, Any]:
    """Normaliza textos para UI: recomendacion + importancia."""
    datos = dict(datos_rec)
    datos["recomendacion"] = datos.get("recomendacion", datos.get("accion", ""))
    datos["importancia"] = datos.get("importancia", datos.get("justificacion", ""))
    datos["accion"] = datos["recomendacion"]
    datos["justificacion"] = datos["importancia"]
    return datos


def _make_recomendacion_habito(
    clave: str,
    indices: Dict[str, float],
    dominio: str = "metabolico",
    impacto: float = 0.15,
) -> Dict[str, Any]:
    datos = enriquecer_textos_recomendacion(RECOMENDACIONES_HABITOS_UNIVERSITARIOS[clave])
    score = calcular_score_prioridad(
        impacto,
        datos.get("modificabilidad", "facil"),
        indices.get(dominio, 0.0),
        dominio,
    )
    return {
        "id": f"rec_{uuid.uuid4().hex[:8]}",
        "titulo": datos["titulo"],
        "accion": datos["accion"],
        "justificacion": datos["justificacion"],
        "recomendacion": datos["recomendacion"],
        "importancia": datos["importancia"],
        "variable": clave,
        "dominio": dominio,
        "nivelPreventivo": "nivel_preventivo_bajo" if score < 0.3 else "nivel_preventivo_moderado",
        "tipoIntervencion": datos["tipoIntervencion"],
        "modificabilidad": datos.get("modificabilidad", "facil"),
        "scorePrioridad": score,
        "referenciaId": datos["referenciaId"],
        "referenciaIds": datos.get("referenciaIds", [datos["referenciaId"]]),
        "valorPaciente": 1,
        "impactoExplicativo": 0.0,
        "porcentajeExplicativo": 0.0,
    }


def generar_recomendaciones_mantenimiento(data, indices: Dict[str, float]) -> List[Dict[str, Any]]:
    """Recomendaciones breves para perfiles sanos/de bajo riesgo."""
    recomendaciones = [
        _make_recomendacion_habito("sedentarismo", indices, "metabolico", 0.08),
        _make_recomendacion_habito("bebidas_azucaradas", indices, "metabolico", 0.08),
        _make_recomendacion_habito("sueno_irregular", indices, "metabolico", 0.08),
    ]
    recomendaciones.sort(key=lambda x: x["scorePrioridad"], reverse=True)
    return recomendaciones[:MAX_RECOMENDACIONES_BAJO_SANO]


def _make_recomendacion_manual(
    *,
    variable: str,
    titulo: str,
    accion: str,
    justificacion: str,
    dominio: str,
    nivel_preventivo: str = "nivel_preventivo_bajo",
    tipo_intervencion: str = "mantenimiento",
    modificabilidad: str = "facil",
    score: float = 0.2,
    referencia_id: str = "REF_LE8_001",
    valor=0.0,
    nivel_dato: str = "bajo",
) -> Dict[str, Any]:
    return {
        "id": f"rec_{uuid.uuid4().hex[:8]}",
        "titulo": titulo,
        "accion": accion,
        "justificacion": justificacion,
        "recomendacion": accion,
        "importancia": justificacion,
        "variable": variable,
        "dominio": dominio,
        "nivelPreventivo": nivel_preventivo,
        "tipoIntervencion": tipo_intervencion,
        "modificabilidad": modificabilidad,
        "nivelDato": nivel_dato,
        "scorePrioridad": round(score, 4),
        "referenciaId": referencia_id,
        "referenciaIds": [referencia_id],
        "valorPaciente": valor,
        "impactoExplicativo": 0.0,
        "porcentajeExplicativo": 0.0,
    }


def generar_recomendaciones_atipicas(data, indices: Dict[str, float]) -> List[Dict[str, Any]]:
    """Convierte alertas de datos atipicos en recomendaciones de verificacion."""
    alertas = detectar_valores_atipicos(data)
    recomendaciones = []
    for alerta in alertas:
        variable = str(alerta.get("variable", "dato_atipico"))
        mensaje = str(alerta.get("mensaje", "Verifica el dato ingresado antes de interpretar."))
        recomendaciones.append(_make_recomendacion_manual(
            variable=variable,
            titulo="Verifica un dato atipico",
            accion=mensaje,
            justificacion="Es importante porque un dato extremo o inconsistente puede alterar el resultado preventivo. La app no diagnostica; primero confirma que el registro sea correcto.",
            dominio="metabolico",
            nivel_preventivo=NIVEL_PREVENTIVO_CRITICO,
            tipo_intervencion="verificacion_dato",
            modificabilidad="facil",
            score=0.98,
            referencia_id="REF_LE8_001",
            valor=0.0,
            nivel_dato="atipico",
        ))
    return recomendaciones


def generar_recomendaciones_favorables(data, indices: Dict[str, float]) -> List[Dict[str, Any]]:
    """Mensajes de mantenimiento para variables en rango favorable."""
    favorables = []
    ica = calcular_ica(getattr(data, "WaistCm", None), getattr(data, "HeightCm", None))

    if data.BP < 120 and data.HTN == 0:
        favorables.append(_make_recomendacion_manual(
            variable="BP",
            titulo="Mantén tu presion en rango favorable",
            accion="Tu presion esta en un rango favorable. Mantén descanso adecuado, actividad fisica y consumo moderado de sal.",
            justificacion="Es importante porque conservar una presion saludable reduce carga cardiovascular a largo plazo.",
            dominio="cardiovascular",
            valor=data.BP,
        ))
    if data.LDL < 100 and data.DLP == 0:
        favorables.append(_make_recomendacion_manual(
            variable="LDL",
            titulo="Conserva tu LDL en buen rango",
            accion="Tu LDL esta en rango favorable. Mantén fibra, frutas, verduras y baja frecuencia de frituras.",
            justificacion="Es importante porque el LDL bajo ayuda a prevenir acumulacion de placa en arterias.",
            dominio="lipidico",
            valor=data.LDL,
        ))
    if data.HDL >= 50:
        favorables.append(_make_recomendacion_manual(
            variable="HDL",
            titulo="Mantén tu HDL protector",
            accion="Tu HDL esta en rango favorable. Mantén actividad fisica regular y evita el tabaco.",
            justificacion="Es importante porque el HDL forma parte del perfil protector cardiovascular.",
            dominio="lipidico",
            valor=data.HDL,
        ))
    if data.TG < 150 and data.DLP == 0:
        favorables.append(_make_recomendacion_manual(
            variable="TG",
            titulo="Mantén trigliceridos en rango saludable",
            accion="Tus trigliceridos estan en rango favorable. Mantén bajo el exceso de azucar liquida y alcohol.",
            justificacion="Es importante porque los trigliceridos suelen responder a habitos diarios.",
            dominio="lipidico",
            valor=data.TG,
        ))
    if 18.5 <= data.BMI < 25 and (ica is None or ica < 0.50):
        favorables.append(_make_recomendacion_manual(
            variable="BMI",
            titulo="Mantén composicion corporal saludable",
            accion="Tu IMC y cintura/altura se ven favorables. Mantén actividad fisica, sueño y alimentacion regular.",
            justificacion="Es importante porque peso y cintura ayudan a vigilar riesgo cardiometabolico preventivo.",
            dominio="metabolico",
            valor=data.BMI,
        ))
    if data.DM == 0:
        favorables.append(_make_recomendacion_manual(
            variable="DM",
            titulo="Mantén prevencion metabolica",
            accion="No registras diabetes. Mantén controles preventivos si tienes antecedentes o cambios de peso importantes.",
            justificacion="Es importante porque la prevencion metabolica reduce riesgo cardiovascular futuro.",
            dominio="metabolico",
            valor=data.DM,
        ))
    if data.Current_Smoker == 0:
        favorables.append(_make_recomendacion_manual(
            variable="Current Smoker",
            titulo="Mantén cero tabaco",
            accion="No fumar es un factor protector. Mantén esa conducta, especialmente en periodos de estres academico.",
            justificacion="Es importante porque evitar tabaco reduce carga cardiovascular.",
            dominio="cardiovascular",
            valor=data.Current_Smoker,
        ))

    return favorables


def calcular_score_prioridad(
    impacto_normalizado: float,
    modificabilidad: str,
    severidad_dominio: float,
    dominio: str
) -> float:
    """
    Calcula el score de prioridad usando la formula:
    R_i = 0.45*P_i + 0.25*M_i + 0.20*S_i + 0.10*D_i

    Donde:
    - P_i = Impacto explicativo normalizado (0-1)
    - M_i = Modificabilidad (facil=1.0, moderada=0.6, dificil=0.3)
    - S_i = Severidad clinica del dominio normalizada (0-1)
    - D_i = Peso del dominio (cardiovascular=1.0, lipidico=0.8, metabolico=0.7)
    """
    p_i = min(1.0, max(0.0, impacto_normalizado))
    m_i = obtener_peso_modificabilidad(modificabilidad)
    s_i = min(1.0, max(0.0, severidad_dominio / 10.0))  # Normalizar de 0-10 a 0-1
    d_i = obtener_peso_dominio(dominio)

    score = (
        PESO_IMPACTO * p_i +
        PESO_MODIFICABILIDAD * m_i +
        PESO_SEVERIDAD * s_i +
        PESO_DOMINIO * d_i
    )

    return round(score, 4)


def generar_recomendaciones(data) -> List[Dict[str, Any]]:
    """
    Genera recomendaciones preventivas basadas en las explicaciones del modelo.
    """
    # Obtener explicaciones del modelo
    explicaciones = obtener_explicaciones(data)

    # Obtener indices clinicos para severidad
    indices = calcular_todos_indices(data)
    recomendaciones_atipicas = generar_recomendaciones_atipicas(data, indices)

    if es_perfil_sano(data, indices, proba=0.0):
        recomendaciones = recomendaciones_atipicas + generar_recomendaciones_favorables(data, indices)
        if recomendaciones:
            return recomendaciones
        return generar_recomendaciones_mantenimiento(data, indices)

    # Generar recomendaciones para cada variable explicativa
    recomendaciones = []

    for exp in explicaciones:
        variable = exp["variable"]
        dominio = obtener_dominio(variable)
        modificabilidad = obtener_modificabilidad(variable)

        # Saltar variables no modificables
        if modificabilidad == "no_modificable" and variable != "FH":
            continue

        if not variable_requiere_recomendacion(variable, data, indices):
            continue

        # Obtener datos de recomendacion segun severidad del dato
        nivel_dato = clasificar_nivel_dato(variable, data)
        datos_rec = obtener_datos_recomendacion(variable, nivel_dato)
        if datos_rec is None:
            continue
        datos_rec = enriquecer_textos_recomendacion(datos_rec)

        # Obtener severidad del dominio
        severidad_dominio = indices.get(dominio, 0.0)

        # Calcular score de prioridad
        impacto_normalizado = exp["porcentaje"] / 100.0
        score_prioridad = calcular_score_prioridad(
            impacto_normalizado,
            modificabilidad,
            severidad_dominio,
            dominio
        )

        # Determinar nivel preventivo basado en score y severidad del dato
        if nivel_dato == "critico":
            nivel_preventivo = NIVEL_PREVENTIVO_CRITICO
        elif score_prioridad >= 0.6 or nivel_dato == "alto":
            nivel_preventivo = "prioridad_preventiva_alta"
        elif score_prioridad >= 0.3:
            nivel_preventivo = "nivel_preventivo_moderado"
        else:
            nivel_preventivo = "nivel_preventivo_bajo"

        recomendacion = {
            "id": f"rec_{uuid.uuid4().hex[:8]}",
            "titulo": datos_rec["titulo"],
            "accion": datos_rec["accion"],
            "justificacion": datos_rec["justificacion"],
            "recomendacion": datos_rec["recomendacion"],
            "importancia": datos_rec["importancia"],
            "variable": variable,
            "dominio": dominio,
            "nivelPreventivo": nivel_preventivo,
            "tipoIntervencion": datos_rec["tipoIntervencion"],
            "modificabilidad": modificabilidad,
            "nivelDato": nivel_dato,
            "scorePrioridad": score_prioridad,
            "referenciaId": datos_rec["referenciaId"],
            "referenciaIds": datos_rec.get("referenciaIds", [datos_rec["referenciaId"]]),
            "valorPaciente": exp["valor"],
            "impactoExplicativo": exp["impactoExplicativo"],
            "porcentajeExplicativo": exp["porcentaje"]
        }

        recomendaciones.append(recomendacion)

    # Ordenar por score de prioridad descendente
    recomendaciones.sort(key=lambda x: x["scorePrioridad"], reverse=True)

    # Agregar recomendaciones de habitos universitarios si aplica
    recomendaciones = agregar_recomendaciones_universitarias(data, recomendaciones, indices)

    existentes = {r["variable"] for r in recomendaciones}
    for rec in generar_recomendaciones_favorables(data, indices):
        if rec["variable"] in existentes:
            continue
        recomendaciones.append(rec)
        existentes.add(rec["variable"])

    if not recomendaciones:
        recomendaciones = generar_recomendaciones_mantenimiento(data, indices)

    recomendaciones = recomendaciones_atipicas + recomendaciones
    recomendaciones = priorizar_recomendaciones_criticas(recomendaciones, data)

    return recomendaciones


def agregar_recomendaciones_universitarias(
    data,
    recomendaciones: List[Dict],
    indices: Dict[str, float]
) -> List[Dict]:
    """
    Conservado por compatibilidad.

    No se agregan habitos inferidos automaticamente porque el formulario no
    pregunta sedentarismo, comida rapida, estres ni bebidas azucaradas. Las
    recomendaciones deben corresponder a variables registradas o derivadas.
    """
    return recomendaciones


def obtener_scoring_info() -> Dict[str, Any]:
    """Retorna informacion de la formula de scoring."""
    return {
        "formula": "R_i = 0.45*P_i + 0.25*M_i + 0.20*S_i + 0.10*D_i",
        "weights": {
            "impacto_explicativo": PESO_IMPACTO,
            "modificabilidad": PESO_MODIFICABILIDAD,
            "severidad": PESO_SEVERIDAD,
            "dominio": PESO_DOMINIO
        }
    }
