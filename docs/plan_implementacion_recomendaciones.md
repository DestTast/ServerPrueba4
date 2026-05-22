# Plan de Implementacion: Mejoras App Riesgo Coronario

## Contexto

Esta aplicacion movil basada en machine learning detecta tempranamente el riesgo de enfermedad coronaria en estudiantes universitarios con mal estilo de vida. El modelo actual (Logistic Regression, ROC-AUC 0.8359) predice riesgo y genera explicaciones con feature importance.

**Problema actual:**
- Las recomendaciones se generan en Flutter (recommendation_utils.dart), no en backend
- No hay estructura de dominios de riesgo ni priorizacion formal
- Falta plan semanal para mejor adherencia
- Lenguaje alarmista ("riesgo critico")
- Sin disclaimer medico
- Referencias cientificas no documentadas

**Objetivo:** Migrar logica de recomendaciones al backend, implementar plan semanal progresivo, y documentar respaldo cientifico para tesis.

---

## Decisiones de Diseno

| Aspecto | Decision |
|---------|----------|
| Recomendaciones | Migracion completa al backend (endpoint /recommend) |
| Plan semanal | Mixto progresivo: facil -> moderado -> dificil |
| Referencias | Solo referenciaId en app, citas completas en referencias_cientificas.link.md |
| Seguimiento | Basico: estados por recomendacion, progreso semanal |
| Multiples analisis | Un solo plan activo a la vez |
| Notificaciones | Desactivadas por defecto, 1 semanal general + 1 cierre opcional |
| Disclaimer | Completo al inicio + banner en resultados |
| Lenguaje | Preventivo, sin terminos alarmistas |

---

## Arquitectura Backend

### Estructura de archivos

```
backend/
├── main.py                        # Endpoints (modificar)
├── app/
│   ├── schemas.py                # NUEVO: Pydantic models
│   ├── model_service.py          # NUEVO: Logica de prediccion
│   ├── explain_service.py        # NUEVO: Explicabilidad
│   ├── clinical_indices.py       # NUEVO: Calculo de indices (extraer de main.py)
│   ├── recommendation_data.py    # NUEVO: Base de conocimiento + referenciaId
│   ├── recommendation_service.py # NUEVO: Generacion de recomendaciones
│   └── plan_service.py           # NUEVO: Distribucion en plan semanal
```

### Nuevo endpoint POST /recommend

**IMPORTANTE:** Este endpoint genera recomendaciones preventivas y educativas, NO diagnosticos medicos ni indicaciones clinicas.

**Input:** UserData (14 variables del modelo)

**Output:**
```json
{
  "metadata": {
    "modelVersion": "3.0",
    "threshold": 0.5,
    "explainer": "LinearExplainer",
    "generatedAt": "2024-01-15T10:30:00Z"
  },
  "resultado": {
    "probabilidad": 0.78,
    "nivelPreventivo": "prioridad_preventiva_alta",
    "indices": {
      "cardiovascular": 7.5,
      "lipidico": 4.2,
      "metabolico": 3.0
    }
  },
  "scoring": {
    "formula": "R_i = 0.45*P_i + 0.25*M_i + 0.20*S_i + 0.10*D_i",
    "weights": {
      "impacto_explicativo": 0.45,
      "modificabilidad": 0.25,
      "severidad": 0.20,
      "dominio": 0.10
    }
  },
  "recomendaciones": [
    {
      "id": "rec_001",
      "titulo": "Control preventivo de presion arterial",
      "accion": "Registra tu presion arterial y reduce el consumo de sodio esta semana.",
      "justificacion": "La presion arterial fue un factor relevante en tu resultado preventivo.",
      "variable": "HTN",
      "dominio": "cardiovascular",
      "nivelPreventivo": "prioridad_preventiva_alta",
      "tipoIntervencion": "habito",
      "modificabilidad": "moderada",
      "scorePrioridad": 0.69,
      "referenciaId": "REF_HTN_001",
      "valorPaciente": 1,
      "impactoExplicativo": 0.32,
      "porcentajeExplicativo": 42.6
    }
  ],
  "plan_semanal": [
    {
      "semana": 1,
      "descripcion": "Inicio gradual",
      "recomendacionIds": ["rec_003"]
    },
    {
      "semana": 2,
      "descripcion": "Consolidacion",
      "recomendacionIds": ["rec_001", "rec_002"]
    }
  ],
  "dominios_resumen": {
    "cardiovascular": {"nivelPreventivo": "prioridad_preventiva_alta", "score": 7.5},
    "lipidico": {"nivelPreventivo": "nivel_preventivo_moderado", "score": 4.2},
    "metabolico": {"nivelPreventivo": "nivel_preventivo_bajo", "score": 3.0}
  }
}
```

### Dominios de riesgo

| Dominio | Variables relacionadas |
|---------|----------------------|
| cardiovascular | HTN, BP, FH, Current_Smoker |
| lipidico | LDL, HDL, TG, DLP |
| metabolico | DM, FBS, Obesity, BMI |

### Niveles por dominio (escala 0-10)

| Score | Nivel |
|-------|-------|
| 0.0 - 2.9 | nivel_preventivo_bajo |
| 3.0 - 5.9 | nivel_preventivo_moderado |
| 6.0 - 7.9 | prioridad_preventiva_alta |
| 8.0 - 10.0 | atencion_prioritaria |

### Clasificacion de modificabilidad

| Categoria | Variables | Descripcion |
|-----------|-----------|-------------|
| facil | Bebidas azucaradas, subir escaleras, hidratacion | Cambios pequenos de habito |
| moderada | Ejercicio regular, sueno, dieta DASH, LDL, HDL, TG | Requieren constancia |
| dificil | Current_Smoker, consulta medica, medicacion | Adicciones o accion externa |
| no_modificable | Age, Sex, FH | Solo contexto, sin accion directa |

### Formula de prioridad

```
R_i = 0.45 * P_i + 0.25 * M_i + 0.20 * S_i + 0.10 * D_i

Donde:
- P_i = Impacto explicativo (porcentaje SHAP normalizado)
- M_i = Modificabilidad (facil=1.0, moderada=0.6, dificil=0.3)
- S_i = Severidad clinica del dominio (score normalizado 0-1)
- D_i = Peso del dominio (cardiovascular=1.0, lipidico=0.8, metabolico=0.7)
```

### Logica del plan semanal (plan_service.py)

```python
def generar_plan_semanal(recomendaciones):
    # 1. Filtrar variables no modificables
    modificables = [r for r in recomendaciones if r.modificabilidad != "no_modificable"]
    
    # 2. Ordenar por scorePrioridad descendente
    ordenadas = sorted(modificables, key=lambda r: r.scorePrioridad, reverse=True)
    
    # 3. Agrupar por modificabilidad
    faciles = [r for r in ordenadas if r.modificabilidad == "facil"]
    moderadas = [r for r in ordenadas if r.modificabilidad == "moderada"]
    dificiles = [r for r in ordenadas if r.modificabilidad == "dificil"]
    
    # 4. Distribuir progresivamente
    plan = []
    semana = 1
    
    # Semana 1: 1 facil (generar momentum)
    if faciles:
        plan.append({"semana": semana, "recomendacionIds": [faciles[0].id]})
        semana += 1
    
    # Semana 2-3: 2 moderadas por semana
    for i in range(0, len(moderadas), 2):
        batch = moderadas[i:i+2]
        plan.append({"semana": semana, "recomendacionIds": [r.id for r in batch]})
        semana += 1
    
    # Semanas siguientes: dificiles (1 por semana)
    for r in dificiles:
        plan.append({"semana": semana, "recomendacionIds": [r.id]})
        semana += 1
    
    return plan
```

---

## Arquitectura Frontend Flutter

### Estructura de archivos

```
lib/
├── models/
│   ├── recomendacion_model.dart  # MODIFICAR: campos nuevos
│   └── plan_model.dart           # NUEVO
├── screens/
│   ├── planes_screen.dart        # NUEVO: lista planes
│   ├── plan_detalle_screen.dart  # NUEVO: ver plan activo
│   ├── disclaimer_screen.dart    # NUEVO: disclaimer inicial
│   └── perfil_usuario_screen.dart # MODIFICAR: toggle notificaciones
├── services/
│   ├── api_service.dart          # MODIFICAR: /recommend
│   ├── firestore_service.dart    # MODIFICAR: planes
│   └── notification_service.dart # MODIFICAR: simplificado
├── state/
│   └── active_plan_provider.dart # NUEVO
├── widgets/
│   ├── disclaimer_banner.dart    # NUEVO
│   ├── plan_card.dart            # NUEVO
│   └── plan_week_card.dart       # NUEVO
└── utils/
    └── recommendation_utils.dart # DEPRECAR (mantener temporalmente)
```

### Modelo recomendacion_model.dart

```dart
class RecomendacionModel {
  String id;
  String resultadoId;
  String titulo;
  String accion;
  String justificacion;
  String variable;
  String dominio;
  String nivelPreventivo;
  String tipoIntervencion;
  double scorePrioridad;
  String referenciaId;
  String estado; // pendiente, en_progreso, completada
  DateTime fecha;
}
```

### Modelo plan_model.dart

```dart
class PlanModel {
  String id;
  String resultadoId;
  String estado; // activo, pausado, completado
  List<SemanaPlan> semanas;
  DateTime fechaInicio;
  DateTime? fechaFin;
  int semanaActual;
  double progresoGlobal;
}

class SemanaPlan {
  int numeroSemana;
  List<String> recomendacionIds;
  String estado; // pendiente, en_progreso, completada
}
```

### Notificaciones simplificadas

```dart
class NotificationService {
  // Solo 2 notificaciones, desactivadas por defecto
  
  Future<void> scheduleWeeklyReminder() async {
    // "Revisa tu plan preventivo semanal"
    // Configurable por usuario (dia/hora)
  }
  
  Future<void> scheduleWeeklyProgress() async {
    // "Registra tu avance de la semana" (opcional)
  }
}
```

---

## Estructura Firestore

```
users/{uid}/
├── perfil/
│   ├── nombre: String
│   ├── edad: int
│   ├── sexo: int
│   ├── notificationsEnabled: false
│   ├── acceptedDisclaimer: false
│   ├── acceptedDisclaimerAt: timestamp?
│   └── disclaimerVersion: "1.0"
│
├── resultados/{resultadoId}/
│   ├── fecha: timestamp
│   ├── variables: Map
│   ├── probabilidad: double
│   ├── nivelPreventivo: String
│   ├── indices: Map
│   ├── modelVersion: String
│   ├── threshold: double
│   └── explainer: String
│
├── recomendaciones/{recomendacionId}/
│   ├── resultadoId: String
│   ├── titulo: String
│   ├── accion: String
│   ├── justificacion: String
│   ├── dominio: String
│   ├── nivelPreventivo: String
│   ├── scorePrioridad: double
│   ├── referenciaId: String
│   ├── estado: String (pendiente|en_progreso|completada)
│   └── fecha: timestamp
│
└── planes/{planId}/
    ├── resultadoId: String
    ├── estado: String (activo|pausado|completado)
    ├── fechaInicio: timestamp
    ├── fechaFin: timestamp?
    ├── semanaActual: int
    ├── progresoGlobal: double
    └── semanas: Array[{numeroSemana, recomendacionIds, estado}]
```

**Regla:** Solo un plan puede tener `estado: "activo"` a la vez.

---

## Disclaimer Medico

### Texto inicial (disclaimer_screen.dart)

> Esta aplicacion brinda una estimacion preventiva del riesgo coronario y recomendaciones educativas basadas en habitos modificables. No realiza diagnostico medico, no reemplaza una consulta profesional y no debe utilizarse para tomar decisiones clinicas sin orientacion de personal de salud.

### Banner en resultados (disclaimer_banner.dart)

> Orientacion preventiva. Esta app no reemplaza una evaluacion medica profesional.

### Persistencia

- `acceptedDisclaimer: true` en perfil del usuario
- `acceptedDisclaimerAt: timestamp`
- `disclaimerVersion: "1.0"` (para mostrar de nuevo si cambia)

---

## Cambios de Lenguaje

| Antes | Despues |
|-------|---------|
| Riesgo critico | Prioridad preventiva alta |
| Accion urgente | Requiere seguimiento |
| Peligro | Area de atencion |
| Riesgo alto | Nivel preventivo alto |
| Riesgo bajo | Nivel preventivo bajo |

---

## Referencias Cientificas

### En la app (Firebase)

Solo guardar:
```json
{
  "referenciaId": "REF_HTN_001"
}
```

### En docs/referencias_cientificas.link.md

Estructura organizada por variable con citas completas, DOI, URLs y respaldo academico.

**Requisitos:**
- Fuentes reales y verificables
- Publicaciones de 2022 en adelante
- Cada recomendacion debe tener su referenciaId mapeado

---

## Archivos Criticos a Modificar

### Backend
1. `main.py` - Agregar endpoint /recommend, refactorizar
2. `app/schemas.py` - CREAR: Pydantic models
3. `app/model_service.py` - CREAR: extraer logica de prediccion
4. `app/explain_service.py` - CREAR: extraer explicabilidad
5. `app/clinical_indices.py` - CREAR: extraer calculo de indices
6. `app/recommendation_data.py` - CREAR: base de conocimiento
7. `app/recommendation_service.py` - CREAR: generacion de recomendaciones
8. `app/plan_service.py` - CREAR: logica de plan semanal

### Frontend
1. `lib/services/api_service.dart` - Agregar llamada a /recommend
2. `lib/models/recomendacion_model.dart` - Actualizar campos
3. `lib/models/plan_model.dart` - CREAR
4. `lib/screens/planes_screen.dart` - CREAR
5. `lib/screens/plan_detalle_screen.dart` - CREAR
6. `lib/screens/disclaimer_screen.dart` - CREAR
7. `lib/screens/perfil_usuario_screen.dart` - Agregar toggle notificaciones
8. `lib/services/firestore_service.dart` - Agregar CRUD planes
9. `lib/services/notification_service.dart` - Simplificar
10. `lib/state/active_plan_provider.dart` - CREAR
11. `lib/widgets/disclaimer_banner.dart` - CREAR
12. `lib/widgets/plan_card.dart` - CREAR
13. `lib/widgets/plan_week_card.dart` - CREAR
14. `lib/screens/analysis_screen.dart` - Usar /recommend
15. `lib/utils/recommendation_utils.dart` - DEPRECAR

### Documentacion
1. `docs/referencias_cientificas.link.md` - CREAR

---

## Verificacion

1. **Backend:**
   - Ejecutar `uvicorn main:app --reload`
   - Probar POST /recommend con datos de prueba
   - Verificar que genera plan semanal ordenado por modificabilidad
   - Verificar formula de prioridad aplicada correctamente

2. **Frontend:**
   - Completar analisis en la app
   - Verificar llamada a /recommend (no /predict + /explain separados)
   - Verificar guardado correcto en Firestore
   - Probar pantalla de planes (activar/pausar)
   - Probar marcar recomendaciones como completadas
   - Verificar disclaimer aparece al primer uso
   - Probar toggle de notificaciones en perfil

3. **Integracion:**
   - Crear analisis -> genera recomendaciones -> crea plan
   - Activar plan -> verificar solo 1 activo
   - Completar recomendacion -> verificar progreso actualizado
   - Activar notificaciones -> verificar se programan

4. **Documentacion:**
   - Verificar cada referenciaId tiene entrada en referencias_cientificas.link.md
   - Verificar fuentes son 2022+

---

## Orden de Implementacion Sugerido

### Fase 1: Backend (base)
1. Crear schemas.py
2. Extraer model_service.py de main.py
3. Extraer explain_service.py
4. Extraer clinical_indices.py
5. Crear recommendation_data.py con base de conocimiento
6. Crear recommendation_service.py
7. Crear plan_service.py
8. Implementar endpoint /recommend en main.py
9. Probar con curl/Postman

### Fase 2: Frontend (modelos y servicios)
1. Actualizar recomendacion_model.dart
2. Crear plan_model.dart
3. Actualizar api_service.dart con /recommend
4. Actualizar firestore_service.dart
5. Crear active_plan_provider.dart

### Fase 3: Frontend (pantallas)
1. Crear disclaimer_screen.dart
2. Crear disclaimer_banner.dart
3. Crear plan_card.dart y plan_week_card.dart
4. Crear planes_screen.dart
5. Crear plan_detalle_screen.dart
6. Modificar perfil_usuario_screen.dart
7. Modificar analysis_screen.dart para usar /recommend
8. Simplificar notification_service.dart

### Fase 4: Documentacion y limpieza
1. Crear docs/referencias_cientificas.link.md
2. Poblar con referencias 2022+
3. Deprecar recommendation_utils.dart
4. Corregir encoding (caracteres rotos)
5. Pruebas integrales
