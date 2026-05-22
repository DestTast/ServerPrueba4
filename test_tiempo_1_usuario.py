from time import perf_counter
import json
import sys

import requests
from fastapi.testclient import TestClient

import main


RENDER_URL = "https://serverprueba-j5iw.onrender.com"
ENDPOINTS = ["/predict", "/explain", "/recommend"]

# Usuario de prueba predefinido.
# Puedes cambiar estos valores por los datos de cualquier formulario.
USUARIO_PRUEBA = {
    "Age": 22,
    "BMI": 26.5,
    "BP": 125,
    "LDL": 135,
    "HDL": 42,
    "TG": 180,
    "DM": 0,
    "HTN": 0,
    "Current_Smoker": 0,
    "FH": 1,
    "FBS": 0,
    "Sex": 1,
    "Obesity": 1,
    "DLP": 1,
}


def medir_local(endpoint: str):
    client = TestClient(main.app)
    inicio = perf_counter()
    response = client.post(endpoint, json=USUARIO_PRUEBA)
    segundos = perf_counter() - inicio

    return {
        "ambiente": "local",
        "endpoint": endpoint,
        "status": response.status_code,
        "segundos": round(segundos, 4),
        "milisegundos": round(segundos * 1000, 1),
        "respuesta": response.json() if response.status_code == 200 else response.text,
    }


def medir_render(endpoint: str):
    url = f"{RENDER_URL}{endpoint}"
    inicio = perf_counter()
    response = requests.post(url, json=USUARIO_PRUEBA, timeout=60)
    segundos = perf_counter() - inicio

    return {
        "ambiente": "render",
        "endpoint": endpoint,
        "status": response.status_code,
        "segundos": round(segundos, 4),
        "milisegundos": round(segundos * 1000, 1),
        "respuesta": response.json() if response.status_code == 200 else response.text,
    }


def resumen_respuesta(data):
    respuesta = data.get("respuesta")
    if not isinstance(respuesta, dict):
        return None

    if data["endpoint"] == "/recommend":
        resultado = respuesta.get("resultado", {})
        return {
            "probabilidad": resultado.get("probabilidad"),
            "nivelPreventivo": resultado.get("nivelPreventivo"),
            "recomendaciones": len(respuesta.get("recomendaciones", [])),
        }

    return {
        "probabilidad": respuesta.get("probabilidad"),
        "nivelPreventivo": respuesta.get("nivelPreventivo")
        or respuesta.get("nivel_riesgo"),
    }


def imprimir_resultado(data):
    print(f"\n{data['ambiente'].upper()} {data['endpoint']}")
    print(f"Status: {data['status']}")
    print(f"Tiempo: {data['segundos']} segundos ({data['milisegundos']} ms)")

    resumen = resumen_respuesta(data)
    if resumen:
        print("Resumen:")
        print(json.dumps(resumen, ensure_ascii=False, indent=2))


def main_script():
    print("Prueba de tiempo con 1 usuario")
    print("=" * 60)
    print("Usuario enviado:")
    print(json.dumps(USUARIO_PRUEBA, ensure_ascii=False, indent=2))

    resultados = []

    for endpoint in ENDPOINTS:
        resultados.append(medir_local(endpoint))

    for endpoint in ENDPOINTS:
        resultados.append(medir_render(endpoint))

    for resultado in resultados:
        imprimir_resultado(resultado)

    print("\nTabla resumen")
    print("-" * 60)
    print(f"{'Ambiente':<10} {'Endpoint':<12} {'Segundos':>10} {'Ms':>10} {'Status':>8}")
    for r in resultados:
        print(
            f"{r['ambiente']:<10} {r['endpoint']:<12} "
            f"{r['segundos']:>10.4f} {r['milisegundos']:>10.1f} {r['status']:>8}"
        )


if __name__ == "__main__":
    try:
        main_script()
    except Exception as exc:
        print(f"Error ejecutando la prueba: {exc}", file=sys.stderr)
        sys.exit(1)
