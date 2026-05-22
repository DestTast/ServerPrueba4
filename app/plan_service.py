# app/plan_service.py - Servicio de generacion de plan semanal

from typing import List, Dict, Any


def generar_plan_semanal(recomendaciones: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Genera un plan semanal progresivo basado en las recomendaciones.

    Logica:
    1. Filtrar variables no modificables
    2. Ordenar por scorePrioridad descendente
    3. Agrupar por modificabilidad
    4. Distribuir progresivamente:
       - Semana 1: 1 facil (generar momentum)
       - Semanas 2-3: 2 moderadas por semana
       - Semanas siguientes: 1 dificil por semana
    """
    # Filtrar variables no modificables
    modificables = [
        r for r in recomendaciones
        if r.get("modificabilidad") != "no_modificable"
    ]

    if not modificables:
        return []

    # Ya vienen ordenadas por scorePrioridad, pero reordenamos por seguridad
    ordenadas = sorted(modificables, key=lambda r: r["scorePrioridad"], reverse=True)

    # Agrupar por modificabilidad
    faciles = [r for r in ordenadas if r.get("modificabilidad") == "facil"]
    moderadas = [r for r in ordenadas if r.get("modificabilidad") == "moderada"]
    dificiles = [r for r in ordenadas if r.get("modificabilidad") == "dificil"]

    plan = []
    semana = 1

    # Semana 1: 1 facil (generar momentum)
    # Si no hay faciles, tomar la primera moderada
    if faciles:
        plan.append({
            "semana": semana,
            "descripcion": "Inicio gradual - habitos sencillos",
            "recomendacionIds": [faciles[0]["id"]]
        })
        faciles = faciles[1:]  # Remover la usada
        semana += 1
    elif moderadas:
        # Si no hay faciles, iniciar con una moderada de menor impacto
        plan.append({
            "semana": semana,
            "descripcion": "Inicio gradual",
            "recomendacionIds": [moderadas[-1]["id"]]  # Menor prioridad
        })
        moderadas = moderadas[:-1]
        semana += 1

    # Semanas siguientes: 2 moderadas por semana
    i = 0
    while i < len(moderadas):
        batch = moderadas[i:i + 2]
        if batch:
            plan.append({
                "semana": semana,
                "descripcion": "Consolidacion de habitos",
                "recomendacionIds": [r["id"] for r in batch]
            })
            semana += 1
        i += 2

    # Semanas finales: 1 dificil por semana
    for rec in dificiles:
        plan.append({
            "semana": semana,
            "descripcion": "Cambios de mayor compromiso",
            "recomendacionIds": [rec["id"]]
        })
        semana += 1

    # Agregar faciles restantes como refuerzo si quedan
    if faciles:
        for rec in faciles:
            # Agregar a semanas existentes si hay espacio
            for p in plan:
                if len(p["recomendacionIds"]) < 3:
                    p["recomendacionIds"].append(rec["id"])
                    break

    return plan


def validar_plan(plan: List[Dict], recomendaciones: List[Dict]) -> bool:
    """Valida que el plan contenga IDs validos de recomendaciones."""
    ids_validos = {r["id"] for r in recomendaciones}
    for semana in plan:
        for rec_id in semana.get("recomendacionIds", []):
            if rec_id not in ids_validos:
                return False
    return True


def obtener_resumen_plan(plan: List[Dict]) -> Dict[str, Any]:
    """Genera un resumen del plan semanal."""
    total_recomendaciones = sum(
        len(s.get("recomendacionIds", [])) for s in plan
    )
    return {
        "total_semanas": len(plan),
        "total_recomendaciones": total_recomendaciones,
        "estructura": [
            {
                "semana": s["semana"],
                "descripcion": s["descripcion"],
                "num_recomendaciones": len(s.get("recomendacionIds", []))
            }
            for s in plan
        ]
    }
