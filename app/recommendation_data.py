# app/recommendation_data.py - Base de conocimiento de recomendaciones preventivas
# Cada recomendacion incluye referenciaId que mapea a docs/referencias_cientificas.link.md

from typing import Dict, Any

# Mapeo de variables a dominios
VARIABLE_DOMINIO = {
    "HTN": "cardiovascular",
    "BP": "cardiovascular",
    "FH": "cardiovascular",
    "Current Smoker": "cardiovascular",
    "LDL": "lipidico",
    "HDL": "lipidico",
    "TG": "lipidico",
    "DLP_Y": "lipidico",
    "DM": "metabolico",
    "FBS": "metabolico",
    "Obesity_Y": "metabolico",
    "BMI": "metabolico",
    "Age": "no_modificable",
    "Sex_Male": "no_modificable"
}

# Mapeo de variables a modificabilidad
VARIABLE_MODIFICABILIDAD = {
    "HTN": "moderada",
    "BP": "moderada",
    "FH": "no_modificable",
    "Current Smoker": "dificil",
    "LDL": "moderada",
    "HDL": "moderada",
    "TG": "moderada",
    "DLP_Y": "moderada",
    "DM": "moderada",
    "FBS": "moderada",
    "Obesity_Y": "moderada",
    "BMI": "moderada",
    "Age": "no_modificable",
    "Sex_Male": "no_modificable"
}

# Valores de modificabilidad para formula
MODIFICABILIDAD_SCORE = {
    "facil": 1.0,
    "moderada": 0.6,
    "dificil": 0.3,
    "no_modificable": 0.0
}

# Pesos de dominios para formula
DOMINIO_PESO = {
    "cardiovascular": 1.0,
    "lipidico": 0.8,
    "metabolico": 0.7,
    "no_modificable": 0.0
}

# Base de conocimiento de recomendaciones
# Adaptadas a estudiantes universitarios con metas SMART
RECOMENDACIONES_DATA: Dict[str, Dict[str, Any]] = {
    "HTN": {
        "titulo": "Cuida tu presion arterial",
        "accion": "Esta semana mide tu presion arterial y reduce comida muy salada o ultraprocesada. Si puedes, haz 2 mediciones en dias distintos.",
        "justificacion": "La presion arterial influyo en tu resultado preventivo. Vigilarla temprano ayuda a detectar cambios antes de que se vuelvan un problema sostenido.",
        "tipoIntervencion": "habito",
        "referenciaId": "REF_HTN_001",
        "referenciaIds": ["REF_HTN_001", "REF_HTN_003", "REF_LE8_001"]
    },
    "BP": {
        "titulo": "Registra tu presion esta semana",
        "accion": "Toma tu presion en reposo, anota el valor y evita medirla justo despues de cafe, ejercicio o estres intenso.",
        "justificacion": "Una sola medicion puede variar por cansancio, cafeina o estres. Registrar valores ayuda a interpretar mejor tu resultado.",
        "tipoIntervencion": "seguimiento_preventivo",
        "referenciaId": "REF_HTN_001",
        "referenciaIds": ["REF_HTN_001", "REF_HTN_003"]
    },
    "Current Smoker": {
        "titulo": "Reduce consumo de tabaco",
        "accion": "Elige 2 momentos de la semana en los que normalmente fumas y reemplazalos por una pausa corta, agua o caminata de 5 minutos.",
        "justificacion": "El tabaco afecta la salud cardiovascular. Reducir momentos concretos de consumo es un primer paso mas realista que intentar cambiar todo de golpe.",
        "tipoIntervencion": "habito",
        "referenciaId": "REF_VAPE_001",
        "referenciaIds": ["REF_VAPE_001", "REF_SMOKE_001", "REF_LE8_001"]
    },
    "FH": {
        "titulo": "Contexto de antecedentes familiares",
        "accion": "Dado tu historial familiar, es especialmente importante mantener habitos saludables y realizar chequeos preventivos periodicos.",
        "justificacion": "Los antecedentes familiares de enfermedad coronaria son un factor de contexto importante. Aunque no es modificable, aumenta la importancia de controlar los factores que si puedes cambiar.",
        "tipoIntervencion": "seguimiento_preventivo",
        "referenciaId": "REF_CCS_001",
        "referenciaIds": ["REF_CCS_001", "REF_LE8_001"]
    },
    "LDL": {
        "titulo": "Mejora tu colesterol LDL",
        "accion": "Esta semana cambia una fritura, embutido o comida rapida por una opcion con fibra: avena, menestras, fruta o verduras.",
        "justificacion": "El LDL elevado se relaciona con riesgo coronario. Pequeños cambios en grasas y fibra ayudan a mejorar el perfil lipidico con el tiempo.",
        "tipoIntervencion": "alimentacion",
        "referenciaId": "REF_LDL_003",
        "referenciaIds": ["REF_LDL_003", "REF_DLP_001", "REF_LE8_001"]
    },
    "HDL": {
        "titulo": "Activa tu colesterol protector",
        "accion": "Haz 20 minutos de caminata rapida o sube escaleras 4 dias esta semana.",
        "justificacion": "El HDL forma parte del perfil protector cardiovascular. La actividad fisica regular es una de las formas mas practicas de apoyarlo.",
        "tipoIntervencion": "actividad_fisica",
        "referenciaId": "REF_LE8_001",
        "referenciaIds": ["REF_LE8_001", "REF_PA_002", "REF_UNIV_PA_001"]
    },
    "TG": {
        "titulo": "Baja la carga de azucar",
        "accion": "Cambia una bebida azucarada por agua durante 5 dias. Si tomas alcohol, evita mezclarlo con bebidas azucaradas.",
        "justificacion": "Los trigliceridos suelen responder a cambios en azucar, alcohol y calidad de la dieta. Es una de las areas mas modificables desde los habitos diarios.",
        "tipoIntervencion": "alimentacion",
        "referenciaId": "REF_TG_002",
        "referenciaIds": ["REF_TG_002", "REF_SSB_001", "REF_ALCOHOL_001"]
    },
    "DLP_Y": {
        "titulo": "Ordena tu perfil lipidico",
        "accion": "Durante esta semana, reduce comida rapida y agrega una porcion diaria de fruta, verduras o menestras.",
        "justificacion": "La dislipidemia mejora cuando se trabaja el patron completo: menos ultraprocesados, mejor calidad de grasas y mas fibra.",
        "tipoIntervencion": "alimentacion",
        "referenciaId": "REF_DLP_001",
        "referenciaIds": ["REF_DLP_001", "REF_LDL_003", "REF_UPF_001"]
    },
    "DM": {
        "titulo": "Cuida tu glucosa diaria",
        "accion": "Esta semana evita bebidas azucaradas y acompaña tus comidas principales con proteina o fibra.",
        "justificacion": "La diabetes aumenta el riesgo cardiovascular. En la vida universitaria, controlar bebidas azucaradas y comidas muy refinadas es un punto de partida concreto.",
        "tipoIntervencion": "alimentacion",
        "referenciaId": "REF_DM_001",
        "referenciaIds": ["REF_DM_001", "REF_DM_002", "REF_DM_003"]
    },
    "FBS": {
        "titulo": "Regula tu glucosa en ayunas",
        "accion": "Evita bebidas azucaradas en la noche y procura cenar mas temprano al menos 4 dias esta semana.",
        "justificacion": "La glucosa elevada puede ser una señal temprana de alteracion metabolica. Cambios pequeños en horario y calidad de comida ayudan a reducir carga glucemica.",
        "tipoIntervencion": "alimentacion",
        "referenciaId": "REF_DM_004",
        "referenciaIds": ["REF_DM_004", "REF_SSB_001", "REF_LE8_001"]
    },
    "Obesity_Y": {
        "titulo": "Empieza con una meta de peso realista",
        "accion": "Esta semana elige una accion diaria: caminar 20-30 minutos, reducir una porcion grande o cambiar un snack ultraprocesado por fruta o frutos secos.",
        "justificacion": "La obesidad se relaciona con riesgo cardiometabolico. Para estudiantes, las metas pequeñas y sostenibles suelen ser mas realistas que cambios extremos.",
        "tipoIntervencion": "habito",
        "referenciaId": "REF_OB_001",
        "referenciaIds": ["REF_OB_001", "REF_OB_003", "REF_LE8_001"]
    },
    "BMI": {
        "titulo": "Mejora tu composicion corporal",
        "accion": "Combina 2 caminatas rapidas con 2 sesiones cortas de fuerza esta semana: sentadillas, plancha o flexiones adaptadas.",
        "justificacion": "El IMC elevado orienta sobre exceso de peso, pero el objetivo practico es mejorar habitos, fuerza y alimentacion de forma progresiva.",
        "tipoIntervencion": "actividad_fisica",
        "referenciaId": "REF_OB_003",
        "referenciaIds": ["REF_OB_003", "REF_PA_002", "REF_UNIV_PA_001"]
    },
    "Age": {
        "titulo": "Contexto de edad",
        "accion": "Tu edad es un factor de contexto. Aprovecha la juventud para establecer habitos saludables que te protejan a largo plazo.",
        "justificacion": "La edad es un factor no modificable, pero la prevencion temprana tiene mayor impacto en la salud futura.",
        "tipoIntervencion": "seguimiento_preventivo",
        "referenciaId": "REF_LE8_001",
        "referenciaIds": ["REF_LE8_001", "REF_MHEALTH_001", "REF_MHEALTH_002"]
    },
    "Sex_Male": {
        "titulo": "Contexto de sexo biologico",
        "accion": "El sexo masculino tiene estadisticamente mayor riesgo cardiovascular temprano. Esto hace mas importante mantener los factores modificables bajo control.",
        "justificacion": "El sexo es un factor de contexto no modificable que influye en el perfil de riesgo general.",
        "tipoIntervencion": "seguimiento_preventivo",
        "referenciaId": "REF_CCS_001",
        "referenciaIds": ["REF_CCS_001", "REF_LE8_001"]
    }
}

# Variantes por severidad del dato. Permiten que la recomendacion no sea igual
# para un valor limite que para un valor clinicamente muy alterado.
RECOMENDACIONES_POR_SEVERIDAD: Dict[str, Dict[str, Dict[str, Any]]] = {
    "BP": {
        "medio": {
            "titulo": "Observa tu presion arterial",
            "recomendacion": "Mide tu presion 2 veces esta semana, en reposo, y registra los valores. Evita tomar cafe, bebidas energizantes o hacer ejercicio justo antes de medirla.",
            "importancia": "Es importante porque una presion apenas elevada puede aparecer por estres, cafeina o cansancio. Confirmar el patron ayuda a saber si solo fue algo puntual o si conviene hacer seguimiento.",
            "tipoIntervencion": "seguimiento_preventivo",
            "referenciaId": "REF_HTN_001",
            "referenciaIds": ["REF_HTN_001", "REF_HTN_003"]
        },
        "alto": {
            "titulo": "Reduce carga de presion esta semana",
            "recomendacion": "Registra tu presion en 2 dias distintos. Reduce comida muy salada, sopas instantaneas, snacks salados y ultraprocesados. Evita bebidas energizantes durante esta semana.",
            "importancia": "Es importante porque la presion alta sostenida aumenta la carga del corazon y puede avanzar sin sintomas. En estudiantes suele mezclarse con estres, falta de sueno y cafeina.",
            "tipoIntervencion": "seguimiento_preventivo",
            "referenciaId": "REF_HTN_001",
            "referenciaIds": ["REF_HTN_001", "REF_HTN_003", "REF_LE8_001"]
        },
        "critico": {
            "titulo": "Solicita evaluacion por presion muy alta",
            "recomendacion": "Repite la medicion en reposo. Si el valor sigue muy alto o aparece dolor de pecho, falta de aire, dolor de cabeza intenso, mareos o vision borrosa, busca atencion medica.",
            "importancia": "Es importante porque valores muy elevados de presion no deben manejarse solo con consejos de habitos. Necesitan confirmacion y orientacion profesional.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_HTN_001",
            "referenciaIds": ["REF_HTN_001", "REF_HTN_003"]
        }
    },
    "LDL": {
        "medio": {
            "titulo": "Cuida tu colesterol LDL",
            "recomendacion": "Cambia una fritura, embutido o comida rapida por una opcion con fibra como avena, menestras, fruta o verduras al menos 4 dias esta semana.",
            "importancia": "Es importante porque el LDL puede empezar a elevarse por el patron de comida diaria. Actuar temprano evita que el problema se vuelva sostenido.",
            "tipoIntervencion": "alimentacion",
            "referenciaId": "REF_LDL_003",
            "referenciaIds": ["REF_LDL_003", "REF_DLP_001", "REF_LE8_001"]
        },
        "alto": {
            "titulo": "Prioriza mejorar tu LDL",
            "recomendacion": "Evita frituras, embutidos, comida rapida y productos con muchas grasas saturadas esta semana. Agrega una porcion diaria de fibra soluble como avena, menestras o fruta.",
            "importancia": "Es importante porque el LDL alto se relaciona directamente con acumulacion de placa en arterias. No se trata de una dieta extrema, sino de bajar la frecuencia de alimentos que mas lo elevan.",
            "tipoIntervencion": "alimentacion",
            "referenciaId": "REF_LDL_003",
            "referenciaIds": ["REF_LDL_003", "REF_DLP_001", "REF_LE8_001"]
        },
        "critico": {
            "titulo": "Consulta por LDL muy elevado",
            "recomendacion": "Agenda evaluacion con personal de salud para confirmar el resultado y recibir orientacion. Mientras tanto, reduce comida frita, embutidos, comida rapida y ultraprocesados.",
            "importancia": "Es importante porque un LDL muy elevado puede requerir manejo profesional ademas de cambios de alimentacion. La app no reemplaza esa evaluacion.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_LDL_003",
            "referenciaIds": ["REF_LDL_003", "REF_DLP_001"]
        }
    },
    "TG": {
        "medio": {
            "titulo": "Baja azucar liquida",
            "recomendacion": "Cambia una bebida azucarada por agua durante 5 dias. Evita mezclar alcohol con gaseosas, jugos azucarados o bebidas energizantes.",
            "importancia": "Es importante porque los trigliceridos suben con frecuencia por azucar liquida, alcohol y exceso de calorias. Es uno de los factores que mejor responde a cambios simples.",
            "tipoIntervencion": "alimentacion",
            "referenciaId": "REF_TG_002",
            "referenciaIds": ["REF_TG_002", "REF_SSB_001", "REF_ALCOHOL_001"]
        },
        "alto": {
            "titulo": "Reduce trigliceridos con prioridad",
            "recomendacion": "Evita bebidas azucaradas y alcohol esta semana. Prioriza agua, comidas caseras y porciones moderadas de arroz, pan, dulces y otros carbohidratos refinados.",
            "importancia": "Es importante porque los trigliceridos altos pueden reflejar exceso de azucar, alcohol o alteracion metabolica. Si se corrigen temprano, suelen mejorar con habitos sostenibles.",
            "tipoIntervencion": "alimentacion",
            "referenciaId": "REF_TG_002",
            "referenciaIds": ["REF_TG_002", "REF_SSB_001", "REF_ALCOHOL_001"]
        },
        "critico": {
            "titulo": "Busca orientacion por trigliceridos muy altos",
            "recomendacion": "Solicita evaluacion medica para confirmar el valor. Evita alcohol, bebidas azucaradas y comidas muy cargadas en azucar mientras recibes orientacion profesional.",
            "importancia": "Es importante porque trigliceridos muy elevados no son solo un tema de habitos: pueden requerir seguimiento profesional por riesgo metabolico y pancreatico.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_TG_002",
            "referenciaIds": ["REF_TG_002", "REF_ALCOHOL_001"]
        }
    },
    "HDL": {
        "medio": {
            "titulo": "Activa tu HDL",
            "recomendacion": "Haz 20 minutos de caminata rapida o sube escaleras 4 dias esta semana. Si ya haces ejercicio, agrega 2 sesiones cortas de fuerza.",
            "importancia": "Es importante porque el HDL participa en la proteccion cardiovascular. La actividad fisica regular ayuda mas que soluciones rapidas.",
            "tipoIntervencion": "actividad_fisica",
            "referenciaId": "REF_LE8_001",
            "referenciaIds": ["REF_LE8_001", "REF_PA_002", "REF_UNIV_PA_001"]
        },
        "alto": {
            "titulo": "Refuerza actividad para HDL bajo",
            "recomendacion": "Combina 4 caminatas rapidas con 2 sesiones cortas de fuerza esta semana. Reduce tabaco si aplica y evita reemplazar comidas con ultraprocesados.",
            "importancia": "Es importante porque un HDL bajo reduce parte de la proteccion cardiovascular. En universitarios suele mejorar con movimiento constante, mejor sueno y menos tabaco.",
            "tipoIntervencion": "actividad_fisica",
            "referenciaId": "REF_LE8_001",
            "referenciaIds": ["REF_LE8_001", "REF_PA_002", "REF_UNIV_PA_001"]
        },
        "critico": {
            "titulo": "Revisa HDL muy bajo con profesional",
            "recomendacion": "Mantén actividad fisica progresiva y solicita orientacion para interpretar tu perfil lipidico completo, sobre todo si tambien tienes TG o LDL alterados.",
            "importancia": "Es importante porque un HDL muy bajo junto con otros lipidos alterados puede indicar mayor carga cardiometabolica y requiere mirar el perfil completo.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_DLP_001",
            "referenciaIds": ["REF_DLP_001", "REF_LE8_001"]
        }
    },
    "BMI": {
        "medio": {
            "titulo": "Mejora composicion corporal sin extremos",
            "recomendacion": "Elige 2 caminatas rapidas y 2 sesiones cortas de fuerza esta semana. Evita dietas extremas y empieza reduciendo una comida ultraprocesada frecuente.",
            "importancia": "Es importante porque el IMC por si solo no siempre distingue grasa de masa muscular. Por eso se interpreta junto con la cintura y el ICA.",
            "tipoIntervencion": "actividad_fisica",
            "referenciaId": "REF_OB_003",
            "referenciaIds": ["REF_OB_003", "REF_PA_002", "REF_UNIV_PA_001"]
        },
        "alto": {
            "titulo": "Trabaja peso y cintura de forma progresiva",
            "recomendacion": "Esta semana combina caminata, fuerza corta y una mejora alimentaria diaria: menos frituras, menos bebidas azucaradas, mas fibra o porciones mas ordenadas.",
            "importancia": "Es importante porque el exceso de peso junto con cintura elevada aumenta la carga cardiometabolica. Las metas pequenas suelen funcionar mejor que cambios bruscos.",
            "tipoIntervencion": "habito",
            "referenciaId": "REF_OB_001",
            "referenciaIds": ["REF_OB_001", "REF_OB_003", "REF_LE8_001"]
        },
        "critico": {
            "titulo": "Solicita apoyo para obesidad severa",
            "recomendacion": "Busca orientacion profesional para un plan seguro. Inicia con caminatas suaves y cambios pequenos de alimentacion; evita dietas extremas o rutinas intensas sin supervision.",
            "importancia": "Es importante porque la obesidad severa requiere acompanamiento para reducir riesgo cardiometabolico sin lesiones, frustracion o abandono.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_OB_001",
            "referenciaIds": ["REF_OB_001", "REF_OB_003"]
        }
    },
    "Obesity_Y": {
        "medio": {
            "titulo": "Controla tu peso corporal",
            "recomendacion": "Registra peso y cintura una vez al mes. Esta semana cambia un snack ultraprocesado por fruta, yogurt natural o frutos secos.",
            "importancia": "Es importante porque el peso se interpreta mejor junto con la cintura. Esto evita depender solo del IMC, que puede confundirse en personas con mas masa muscular.",
            "tipoIntervencion": "habito",
            "referenciaId": "REF_OB_001",
            "referenciaIds": ["REF_OB_001", "REF_OB_003", "REF_LE8_001"]
        },
        "alto": {
            "titulo": "Prioriza manejo de obesidad",
            "recomendacion": "Suma 20-30 minutos de caminata 4 dias esta semana y ordena tus porciones. Evita cambios extremos; empieza con una meta pequena y sostenible.",
            "importancia": "Es importante porque la obesidad se relaciona con mayor carga cardiometabolica incluso en personas jovenes. El objetivo es reducir riesgo de forma progresiva.",
            "tipoIntervencion": "habito",
            "referenciaId": "REF_OB_001",
            "referenciaIds": ["REF_OB_001", "REF_OB_003", "REF_LE8_001"]
        },
        "critico": {
            "titulo": "Busca apoyo para obesidad severa",
            "recomendacion": "Solicita orientacion profesional para evaluar peso, glucosa y lipidos. Empieza con cambios seguros y graduales, sin dietas extremas.",
            "importancia": "Es importante porque la obesidad severa puede acelerar alteraciones metabolicas y conviene abordarla con apoyo profesional.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_OB_001",
            "referenciaIds": ["REF_OB_001", "REF_OB_003"]
        }
    },
    "FBS": {
        "alto": {
            "titulo": "Regula tu glucosa en ayunas",
            "recomendacion": "Evita bebidas azucaradas en la noche y procura cenar mas temprano al menos 4 dias esta semana. Incluye proteina o fibra en comidas principales.",
            "importancia": "Es importante porque la glucosa elevada puede ser una senal temprana de alteracion metabolica. Cambios pequenos ayudan a reducir la carga glucemica diaria.",
            "tipoIntervencion": "alimentacion",
            "referenciaId": "REF_DM_004",
            "referenciaIds": ["REF_DM_004", "REF_SSB_001", "REF_LE8_001"]
        },
        "critico": {
            "titulo": "Confirma tu glucosa elevada",
            "recomendacion": "Solicita evaluacion para confirmar glucosa en ayunas y recibir orientacion. Desde esta semana reduce bebidas azucaradas, dulces frecuentes y cenas muy tardias.",
            "importancia": "Es importante porque la glucosa elevada sostenida requiere seguimiento y se asocia con riesgo metabolico y cardiovascular.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_DM_004",
            "referenciaIds": ["REF_DM_004", "REF_DM_001"]
        }
    },
    "DM": {
        "critico": {
            "titulo": "Da seguimiento a tu diabetes",
            "recomendacion": "Mantén controles indicados por personal de salud. Esta semana evita bebidas azucaradas y prioriza fibra o proteina en comidas principales.",
            "importancia": "Es importante porque la diabetes es un factor cardiovascular fuerte. El seguimiento profesional y los habitos sostenibles reducen complicaciones.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_DM_001",
            "referenciaIds": ["REF_DM_001", "REF_DM_002", "REF_DM_003"]
        }
    },
    "Current Smoker": {
        "alto": {
            "titulo": "Reduce consumo de tabaco",
            "recomendacion": "Identifica 2 momentos de consumo y reemplazalos por una pausa corta, agua o caminata de 5 minutos. Evita fumar al estudiar.",
            "importancia": "Es importante porque el tabaco eleva la carga cardiovascular. Reducir momentos concretos es mas realista que intentar cambiar todo en un dia.",
            "tipoIntervencion": "habito",
            "referenciaId": "REF_VAPE_001",
            "referenciaIds": ["REF_VAPE_001", "REF_SMOKE_001", "REF_LE8_001"]
        },
        "critico": {
            "titulo": "Busca apoyo para dejar el tabaco",
            "recomendacion": "Considera apoyo profesional o consejeria. Esta semana elimina al menos un momento fijo de consumo y evita fumar al despertar o al estudiar.",
            "importancia": "Es importante porque el tabaco aumenta el riesgo cardiovascular y dejarlo suele requerir apoyo, seguimiento y estrategias concretas.",
            "tipoIntervencion": "seguimiento_clinico",
            "referenciaId": "REF_SMOKE_001",
            "referenciaIds": ["REF_SMOKE_001", "REF_VAPE_001", "REF_LE8_001"]
        }
    }
}

# Recomendaciones adicionales para habitos universitarios especificos
RECOMENDACIONES_HABITOS_UNIVERSITARIOS = {
    "sedentarismo": {
        "titulo": "Corta el sedentarismo de estudio",
        "accion": "Por cada hora de estudio, levantate 3-5 minutos. Puedes caminar, estirar o subir escaleras.",
        "justificacion": "Estar sentado muchas horas se asocia con peor salud cardiovascular. Las pausas cortas son faciles de integrar en la rutina universitaria.",
        "tipoIntervencion": "actividad_fisica",
        "modificabilidad": "facil",
        "referenciaId": "REF_SED_001",
        "referenciaIds": ["REF_SED_001", "REF_APP_PA_001", "REF_UNIV_PA_001"]
    },
    "bebidas_energizantes": {
        "titulo": "Limita bebidas energizantes",
        "accion": "Si usas bebidas energizantes para estudiar, baja a maximo 1 esta semana y evita mezclarlas con alcohol.",
        "justificacion": "Las bebidas energizantes pueden elevar parametros cardiovasculares de forma aguda. En epocas de examenes conviene reducir su uso.",
        "tipoIntervencion": "alimentacion",
        "modificabilidad": "facil",
        "referenciaId": "REF_ENERGY_001",
        "referenciaIds": ["REF_ENERGY_001", "REF_HTN_001"]
    },
    "sueno_irregular": {
        "titulo": "Regulariza tu sueno",
        "accion": "Elige una hora objetivo para dormir y repitela 4 noches esta semana. Reduce pantallas 30 minutos antes.",
        "justificacion": "Dormir poco o de forma irregular afecta metabolismo, presion arterial y energia diaria. Una meta simple es mas sostenible durante clases.",
        "tipoIntervencion": "habito",
        "modificabilidad": "moderada",
        "referenciaId": "REF_SLEEP_002",
        "referenciaIds": ["REF_SLEEP_002", "REF_SLEEP_003", "REF_LE8_001"]
    },
    "estres_academico": {
        "titulo": "Reduce picos de estres academico",
        "accion": "Antes de dormir, dedica 10 minutos a respiracion lenta o planifica tus pendientes del dia siguiente.",
        "justificacion": "El estres sostenido puede influir en presion arterial, sueño y habitos alimentarios. Manejarlo ayuda a que otras recomendaciones sean mas faciles.",
        "tipoIntervencion": "habito",
        "modificabilidad": "moderada",
        "referenciaId": "REF_STRESS_001",
        "referenciaIds": ["REF_STRESS_001", "REF_MHEALTH_002"]
    },
    "alcohol_social": {
        "titulo": "Modera el alcohol social",
        "accion": "Si sales esta semana, alterna cada bebida alcoholica con agua y evita bebidas alcoholicas azucaradas.",
        "justificacion": "El consumo frecuente de alcohol puede afectar trigliceridos, presion arterial y calidad de sueño.",
        "tipoIntervencion": "habito",
        "modificabilidad": "moderada",
        "referenciaId": "REF_ALCOHOL_001",
        "referenciaIds": ["REF_ALCOHOL_001", "REF_TG_002"]
    },
    "comida_rapida": {
        "titulo": "Reduce comida rapida",
        "accion": "Cambia una comida rapida de esta semana por una opcion simple: arroz o menestras con proteina, fruta, yogurt natural o frutos secos.",
        "justificacion": "La comida rapida y ultraprocesada suele concentrar sodio, grasas y azucares. Reducir una ocasion semanal ya es un cambio medible.",
        "tipoIntervencion": "alimentacion",
        "modificabilidad": "facil",
        "referenciaId": "REF_UPF_001",
        "referenciaIds": ["REF_UPF_001", "REF_UPF_002", "REF_DIET_APP_001"]
    },
    "bebidas_azucaradas": {
        "titulo": "Cambia bebidas azucaradas por agua",
        "accion": "Durante 5 dias, cambia una gaseosa, jugo azucarado o bebida energizante por agua.",
        "justificacion": "Las bebidas azucaradas elevan la carga de azucar diaria y se relacionan con riesgo cardiometabolico. Es un cambio facil de medir.",
        "tipoIntervencion": "alimentacion",
        "modificabilidad": "facil",
        "referenciaId": "REF_SSB_001",
        "referenciaIds": ["REF_SSB_001", "REF_DM_004", "REF_LE8_001"]
    }
}


def obtener_datos_recomendacion(variable: str, nivel_dato: str | None = None) -> Dict[str, Any]:
    """Obtiene los datos de recomendacion para una variable."""
    variable_variantes = "BP" if variable == "HTN" else variable
    if nivel_dato and variable_variantes in RECOMENDACIONES_POR_SEVERIDAD:
        variantes = RECOMENDACIONES_POR_SEVERIDAD[variable_variantes]
        if nivel_dato in variantes:
            return variantes[nivel_dato]
        if nivel_dato == "critico" and "alto" in variantes:
            return variantes["alto"]
        if nivel_dato == "alto" and "medio" in variantes:
            return variantes["medio"]
    if variable in RECOMENDACIONES_DATA:
        return RECOMENDACIONES_DATA[variable]
    return None


def obtener_dominio(variable: str) -> str:
    """Obtiene el dominio de una variable."""
    return VARIABLE_DOMINIO.get(variable, "no_modificable")


def obtener_modificabilidad(variable: str) -> str:
    """Obtiene la modificabilidad de una variable."""
    return VARIABLE_MODIFICABILIDAD.get(variable, "no_modificable")


def obtener_peso_modificabilidad(modificabilidad: str) -> float:
    """Obtiene el peso numerico de la modificabilidad."""
    return MODIFICABILIDAD_SCORE.get(modificabilidad, 0.0)


def obtener_peso_dominio(dominio: str) -> float:
    """Obtiene el peso del dominio."""
    return DOMINIO_PESO.get(dominio, 0.0)
