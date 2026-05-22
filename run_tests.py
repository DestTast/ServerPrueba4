#!/usr/bin/env python3
"""Script para ejecutar 20 pruebas del backend de riesgo coronario."""

import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:8000"

# 20 casos de prueba con diferentes perfiles
TEST_CASES = [
    # Caso 1: Joven sano
    {"nombre": "Joven Sano", "descripcion": "Universitario de 22 años sin factores de riesgo",
     "data": {"Age": 22, "BMI": 22.5, "BP": 115, "LDL": 90, "HDL": 55, "TG": 100,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 0}},

    # Caso 2: Joven con sobrepeso
    {"nombre": "Joven con Sobrepeso", "descripcion": "Estudiante de 25 años con sobrepeso y sedentarismo",
     "data": {"Age": 25, "BMI": 28.5, "BP": 125, "LDL": 130, "HDL": 40, "TG": 180,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 1, "Obesity": 1, "DLP": 1}},

    # Caso 3: Fumador joven
    {"nombre": "Fumador Joven", "descripcion": "Joven de 28 años fumador activo",
     "data": {"Age": 28, "BMI": 24.0, "BP": 130, "LDL": 120, "HDL": 45, "TG": 140,
              "DM": 0, "HTN": 0, "Current_Smoker": 1, "FH": 0, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 0}},

    # Caso 4: Mujer joven sana
    {"nombre": "Mujer Joven Sana", "descripcion": "Mujer de 24 años sin factores de riesgo",
     "data": {"Age": 24, "BMI": 21.0, "BP": 110, "LDL": 85, "HDL": 65, "TG": 90,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 0, "Obesity": 0, "DLP": 0}},

    # Caso 5: Adulto con hipertensión
    {"nombre": "Adulto Hipertenso", "descripcion": "Hombre de 45 años con hipertensión controlada",
     "data": {"Age": 45, "BMI": 27.0, "BP": 145, "LDL": 140, "HDL": 42, "TG": 160,
              "DM": 0, "HTN": 1, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 0}},

    # Caso 6: Diabético tipo 2
    {"nombre": "Diabético Tipo 2", "descripcion": "Hombre de 50 años con diabetes tipo 2",
     "data": {"Age": 50, "BMI": 30.5, "BP": 135, "LDL": 150, "HDL": 38, "TG": 220,
              "DM": 1, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 1, "Sex": 1, "Obesity": 1, "DLP": 1}},

    # Caso 7: Antecedentes familiares
    {"nombre": "Antecedentes Familiares", "descripcion": "Hombre de 35 años con historial familiar coronario",
     "data": {"Age": 35, "BMI": 25.5, "BP": 125, "LDL": 145, "HDL": 48, "TG": 150,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 1, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 0}},

    # Caso 8: Síndrome metabólico
    {"nombre": "Síndrome Metabólico", "descripcion": "Mujer de 48 años con síndrome metabólico",
     "data": {"Age": 48, "BMI": 33.0, "BP": 140, "LDL": 160, "HDL": 35, "TG": 280,
              "DM": 1, "HTN": 1, "Current_Smoker": 0, "FH": 0, "FBS": 1, "Sex": 0, "Obesity": 1, "DLP": 1}},

    # Caso 9: Adulto mayor sano
    {"nombre": "Adulto Mayor Sano", "descripcion": "Hombre de 65 años con buenos hábitos",
     "data": {"Age": 65, "BMI": 24.0, "BP": 130, "LDL": 110, "HDL": 55, "TG": 120,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 0}},

    # Caso 10: Alto riesgo múltiple
    {"nombre": "Alto Riesgo Múltiple", "descripcion": "Hombre de 55 años con múltiples factores de riesgo",
     "data": {"Age": 55, "BMI": 32.0, "BP": 160, "LDL": 180, "HDL": 32, "TG": 300,
              "DM": 1, "HTN": 1, "Current_Smoker": 1, "FH": 1, "FBS": 1, "Sex": 1, "Obesity": 1, "DLP": 1}},

    # Caso 11: Mujer postmenopáusica
    {"nombre": "Mujer Postmenopáusica", "descripcion": "Mujer de 58 años con dislipidemia",
     "data": {"Age": 58, "BMI": 26.5, "BP": 135, "LDL": 155, "HDL": 52, "TG": 170,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 0, "Obesity": 0, "DLP": 1}},

    # Caso 12: Universitario estresado
    {"nombre": "Universitario Estresado", "descripcion": "Estudiante de 23 años con malos hábitos alimenticios",
     "data": {"Age": 23, "BMI": 26.0, "BP": 128, "LDL": 125, "HDL": 42, "TG": 165,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 1}},

    # Caso 13: Deportista
    {"nombre": "Deportista Activo", "descripcion": "Hombre de 30 años muy activo físicamente",
     "data": {"Age": 30, "BMI": 23.0, "BP": 118, "LDL": 80, "HDL": 70, "TG": 75,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 0}},

    # Caso 14: Obeso mórbido
    {"nombre": "Obesidad Severa", "descripcion": "Hombre de 40 años con obesidad severa",
     "data": {"Age": 40, "BMI": 42.0, "BP": 150, "LDL": 170, "HDL": 30, "TG": 350,
              "DM": 1, "HTN": 1, "Current_Smoker": 0, "FH": 0, "FBS": 1, "Sex": 1, "Obesity": 1, "DLP": 1}},

    # Caso 15: Fumador con antecedentes
    {"nombre": "Fumador con Antecedentes", "descripcion": "Hombre de 42 años fumador con historial familiar",
     "data": {"Age": 42, "BMI": 27.5, "BP": 138, "LDL": 155, "HDL": 40, "TG": 190,
              "DM": 0, "HTN": 0, "Current_Smoker": 1, "FH": 1, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 1}},

    # Caso 16: Mujer con diabetes gestacional previa
    {"nombre": "Mujer con DM Gestacional Previa", "descripcion": "Mujer de 38 años con antecedente de diabetes gestacional",
     "data": {"Age": 38, "BMI": 28.0, "BP": 125, "LDL": 130, "HDL": 48, "TG": 145,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 1, "Sex": 0, "Obesity": 0, "DLP": 0}},

    # Caso 17: Adolescente límite
    {"nombre": "Adulto Joven Límite", "descripcion": "Joven de 19 años con sobrepeso inicial",
     "data": {"Age": 19, "BMI": 26.5, "BP": 120, "LDL": 115, "HDL": 45, "TG": 130,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 1, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 0}},

    # Caso 18: Hipertensión severa
    {"nombre": "Hipertensión Severa", "descripcion": "Hombre de 52 años con hipertensión severa",
     "data": {"Age": 52, "BMI": 29.0, "BP": 175, "LDL": 145, "HDL": 38, "TG": 200,
              "DM": 0, "HTN": 1, "Current_Smoker": 0, "FH": 1, "FBS": 0, "Sex": 1, "Obesity": 0, "DLP": 1}},

    # Caso 19: Mujer joven fumadora
    {"nombre": "Mujer Joven Fumadora", "descripcion": "Mujer de 29 años fumadora con anticonceptivos",
     "data": {"Age": 29, "BMI": 22.5, "BP": 122, "LDL": 105, "HDL": 50, "TG": 110,
              "DM": 0, "HTN": 0, "Current_Smoker": 1, "FH": 0, "FBS": 0, "Sex": 0, "Obesity": 0, "DLP": 0}},

    # Caso 20: Prediabetes
    {"nombre": "Prediabetes", "descripcion": "Hombre de 47 años con prediabetes y sobrepeso",
     "data": {"Age": 47, "BMI": 29.5, "BP": 132, "LDL": 140, "HDL": 40, "TG": 195,
              "DM": 0, "HTN": 0, "Current_Smoker": 0, "FH": 0, "FBS": 1, "Sex": 1, "Obesity": 0, "DLP": 1}},
]

def ejecutar_prueba(caso):
    """Ejecuta una prueba contra el endpoint /recommend."""
    try:
        response = requests.post(f"{BASE_URL}/recommend", json=caso["data"], timeout=30)
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"HTTP {response.status_code}: {response.text}"}
    except Exception as e:
        return {"error": str(e)}

def formatear_resultado(caso, resultado):
    """Formatea el resultado de una prueba."""
    output = []
    output.append(f"### {caso['nombre']}")
    output.append(f"**Descripcion:** {caso['descripcion']}\n")

    # Datos de entrada
    output.append("#### Datos del Formulario")
    output.append("| Variable | Valor | Descripcion |")
    output.append("|----------|-------|-------------|")

    descripciones = {
        "Age": "Edad (años)", "BMI": "IMC (kg/m²)", "BP": "Presion Arterial (mmHg)",
        "LDL": "Colesterol LDL (mg/dL)", "HDL": "Colesterol HDL (mg/dL)", "TG": "Trigliceridos (mg/dL)",
        "DM": "Diabetes", "HTN": "Hipertension", "Current_Smoker": "Fumador Actual",
        "FH": "Antecedentes Familiares", "FBS": "Glucosa Elevada", "Sex": "Sexo (0=F, 1=M)",
        "Obesity": "Obesidad", "DLP": "Dislipidemia"
    }

    for var, valor in caso["data"].items():
        desc = descripciones.get(var, var)
        if var in ["DM", "HTN", "Current_Smoker", "FH", "FBS", "Obesity", "DLP"]:
            valor_str = "Si" if valor == 1 else "No"
        elif var == "Sex":
            valor_str = "Masculino" if valor == 1 else "Femenino"
        else:
            valor_str = str(valor)
        output.append(f"| {var} | {valor_str} | {desc} |")

    output.append("")

    if "error" in resultado:
        output.append(f"**ERROR:** {resultado['error']}\n")
        return "\n".join(output)

    # Resultado del analisis
    output.append("#### Analisis de Riesgo")
    res = resultado.get("resultado", {})
    prob = res.get("probabilidad", 0) * 100
    nivel = res.get("nivelPreventivo", "desconocido")

    nivel_display = {
        "nivel_preventivo_bajo": "Bajo",
        "nivel_preventivo_moderado": "Moderado",
        "prioridad_preventiva_alta": "Alto"
    }.get(nivel, nivel)

    output.append(f"- **Probabilidad de Riesgo:** {prob:.1f}%")
    output.append(f"- **Nivel Preventivo:** {nivel_display}")

    indices = res.get("indices", {})
    if indices:
        output.append(f"- **Indice Cardiovascular:** {indices.get('cardiovascular', 0):.2f}")
        output.append(f"- **Indice Lipidico:** {indices.get('lipidico', 0):.2f}")
        output.append(f"- **Indice Metabolico:** {indices.get('metabolico', 0):.2f}")

    output.append("")

    # Recomendaciones principales
    recomendaciones = resultado.get("recomendaciones", [])
    if recomendaciones:
        output.append("#### Recomendaciones Principales")
        for i, rec in enumerate(recomendaciones[:5], 1):
            output.append(f"**{i}. {rec.get('titulo', 'Sin titulo')}**")
            output.append(f"   - Accion: {rec.get('accion', 'N/A')}")
            output.append(f"   - Justificacion: {rec.get('justificacion', 'N/A')}")
            output.append(f"   - Prioridad: {rec.get('scorePrioridad', 0):.3f}")
            output.append(f"   - Dominio: {rec.get('dominio', 'N/A')}")
            output.append("")

    # Plan semanal resumen
    plan = resultado.get("plan_semanal", [])
    if plan:
        output.append("#### Plan Semanal (Resumen)")
        for semana in plan[:4]:
            output.append(f"- **Semana {semana.get('semana', '?')}:** {semana.get('descripcion', 'N/A')}")
        output.append("")

    output.append("---\n")
    return "\n".join(output)

def main():
    """Ejecuta todas las pruebas y genera el reporte."""
    print("Iniciando 20 pruebas del backend de riesgo coronario...")

    # Encabezado del reporte
    reporte = []
    reporte.append("# Resultados de Pruebas - Backend de Riesgo Coronario")
    reporte.append(f"\n**Fecha de ejecucion:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    reporte.append(f"**Endpoint:** {BASE_URL}/recommend")
    reporte.append(f"**Total de pruebas:** {len(TEST_CASES)}")
    reporte.append("\n---\n")

    reporte.append("## Resumen de Pruebas\n")
    reporte.append("| # | Caso | Probabilidad | Nivel | Recomendaciones |")
    reporte.append("|---|------|--------------|-------|-----------------|")

    resultados_detalle = []
    resumen_data = []

    for i, caso in enumerate(TEST_CASES, 1):
        print(f"Ejecutando prueba {i}/20: {caso['nombre']}...")
        resultado = ejecutar_prueba(caso)

        # Resumen
        if "error" not in resultado:
            res = resultado.get("resultado", {})
            prob = res.get("probabilidad", 0) * 100
            nivel = res.get("nivelPreventivo", "?")
            nivel_short = {"nivel_preventivo_bajo": "Bajo", "nivel_preventivo_moderado": "Mod",
                          "prioridad_preventiva_alta": "Alto"}.get(nivel, nivel[:3])
            n_recs = len(resultado.get("recomendaciones", []))
            resumen_data.append((i, caso["nombre"], f"{prob:.1f}%", nivel_short, n_recs))
        else:
            resumen_data.append((i, caso["nombre"], "ERROR", "-", 0))

        # Detalle
        resultados_detalle.append(formatear_resultado(caso, resultado))

    # Agregar resumen
    for row in resumen_data:
        reporte.append(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} |")

    reporte.append("\n---\n")
    reporte.append("## Detalle de Pruebas\n")

    for detalle in resultados_detalle:
        reporte.append(detalle)

    # Estadisticas finales
    reporte.append("## Estadisticas Finales\n")

    exitosos = sum(1 for r in resumen_data if r[2] != "ERROR")
    errores = len(resumen_data) - exitosos

    probs = [float(r[2].replace("%", "")) for r in resumen_data if r[2] != "ERROR"]
    if probs:
        reporte.append(f"- **Pruebas exitosas:** {exitosos}/{len(TEST_CASES)}")
        reporte.append(f"- **Pruebas con error:** {errores}")
        reporte.append(f"- **Probabilidad promedio:** {sum(probs)/len(probs):.1f}%")
        reporte.append(f"- **Probabilidad maxima:** {max(probs):.1f}%")
        reporte.append(f"- **Probabilidad minima:** {min(probs):.1f}%")

        niveles = {"Bajo": 0, "Mod": 0, "Alto": 0}
        for r in resumen_data:
            if r[3] in niveles:
                niveles[r[3]] += 1
        reporte.append(f"- **Distribucion de niveles:** Bajo={niveles['Bajo']}, Moderado={niveles['Mod']}, Alto={niveles['Alto']}")

    reporte.append("\n---\n")
    reporte.append("*Nota: Este sistema genera recomendaciones preventivas y educativas, NO diagnosticos medicos.*\n")

    # Guardar reporte
    reporte_final = "\n".join(reporte)
    with open("resultados.md", "w", encoding="utf-8") as f:
        f.write(reporte_final)

    print(f"\nReporte guardado en: resultados.md")
    print(f"Pruebas completadas: {exitosos}/{len(TEST_CASES)}")

if __name__ == "__main__":
    main()
