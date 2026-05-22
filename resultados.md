# Resultados de Pruebas - Backend de Riesgo Coronario

**Fecha de ejecucion:** 2026-04-29 01:03:40
**Endpoint:** http://127.0.0.1:8000/recommend
**Total de pruebas:** 20

---

## Resumen de Pruebas

| # | Caso | Probabilidad | Nivel | Recomendaciones |
|---|------|--------------|-------|-----------------|
| 1 | Joven Sano | 0.4% | Bajo | 11 |
| 2 | Joven con Sobrepeso | 0.2% | Bajo | 13 |
| 3 | Fumador Joven | 3.0% | Bajo | 11 |
| 4 | Mujer Joven Sana | 0.4% | Bajo | 11 |
| 5 | Adulto Hipertenso | 16.5% | Bajo | 13 |
| 6 | Diabético Tipo 2 | 14.1% | Bajo | 13 |
| 7 | Antecedentes Familiares | 5.5% | Bajo | 12 |
| 8 | Síndrome Metabólico | 27.5% | Bajo | 13 |
| 9 | Adulto Mayor Sano | 43.0% | Mod | 11 |
| 10 | Alto Riesgo Múltiple | 96.5% | Alto | 13 |
| 11 | Mujer Postmenopáusica | 10.5% | Bajo | 13 |
| 12 | Universitario Estresado | 0.2% | Bajo | 13 |
| 13 | Deportista Activo | 1.4% | Bajo | 11 |
| 14 | Obesidad Severa | 24.1% | Bajo | 13 |
| 15 | Fumador con Antecedentes | 26.6% | Bajo | 13 |
| 16 | Mujer con DM Gestacional Previa | 1.4% | Bajo | 13 |
| 17 | Adulto Joven Límite | 0.8% | Bajo | 12 |
| 18 | Hipertensión Severa | 63.0% | Alto | 13 |
| 19 | Mujer Joven Fumadora | 2.1% | Bajo | 11 |
| 20 | Prediabetes | 4.0% | Bajo | 13 |

---

## Detalle de Pruebas

### Joven Sano
**Descripcion:** Universitario de 22 años sin factores de riesgo

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 22 | Edad (años) |
| BMI | 22.5 | IMC (kg/m²) |
| BP | 115 | Presion Arterial (mmHg) |
| LDL | 90 | Colesterol LDL (mg/dL) |
| HDL | 55 | Colesterol HDL (mg/dL) |
| TG | 100 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 0.4%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.285
   - Dominio: cardiovascular

**2. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.270
   - Dominio: metabolico

**3. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.261
   - Dominio: cardiovascular

**4. Aumento del colesterol protector HDL**
   - Accion: Realiza al menos 20 minutos de actividad fisica moderada (caminar rapido, subir escaleras) 4 dias esta semana. El ejercicio aumenta el HDL naturalmente.
   - Justificacion: El colesterol HDL es protector cardiovascular. Niveles bajos reducen esta proteccion. El ejercicio regular es la forma mas efectiva de aumentarlo.
   - Prioridad: 0.254
   - Dominio: lipidico

**5. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.249
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Joven con Sobrepeso
**Descripcion:** Estudiante de 25 años con sobrepeso y sedentarismo

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 25 | Edad (años) |
| BMI | 28.5 | IMC (kg/m²) |
| BP | 125 | Presion Arterial (mmHg) |
| LDL | 130 | Colesterol LDL (mg/dL) |
| HDL | 40 | Colesterol HDL (mg/dL) |
| TG | 180 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | Si | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 0.2%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 4.00
- **Indice Metabolico:** 2.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.495
   - Dominio: metabolico

**2. Reduccion de comida rapida**
   - Accion: Limita la comida rapida a maximo 1 vez por semana. Prepara snacks saludables (frutas, frutos secos) para llevar a la universidad.
   - Justificacion: La comida rapida es alta en sodio, grasas saturadas y calorias, contribuyendo a multiples factores de riesgo.
   - Prioridad: 0.495
   - Dominio: metabolico

**3. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.332
   - Dominio: lipidico

**4. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.324
   - Dominio: lipidico

**5. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.321
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Fumador Joven
**Descripcion:** Joven de 28 años fumador activo

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 28 | Edad (años) |
| BMI | 24.0 | IMC (kg/m²) |
| BP | 130 | Presion Arterial (mmHg) |
| LDL | 120 | Colesterol LDL (mg/dL) |
| HDL | 45 | Colesterol HDL (mg/dL) |
| TG | 140 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | Si | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 3.0%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 2.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.328
   - Dominio: cardiovascular

**2. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.290
   - Dominio: cardiovascular

**3. Reduccion de tabaco o vapeo**
   - Accion: Si fumas o vapeas, intenta reducir el consumo en un 25% esta semana. Identifica los momentos de mayor consumo (estres academico, reuniones sociales) y busca alternativas.
   - Justificacion: El consumo de tabaco o vapeo incrementa significativamente el riesgo cardiovascular. Reducirlo o eliminarlo es una de las acciones mas efectivas para tu salud.
   - Prioridad: 0.281
   - Dominio: cardiovascular

**4. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.274
   - Dominio: metabolico

**5. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.242
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Mujer Joven Sana
**Descripcion:** Mujer de 24 años sin factores de riesgo

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 24 | Edad (años) |
| BMI | 21.0 | IMC (kg/m²) |
| BP | 110 | Presion Arterial (mmHg) |
| LDL | 85 | Colesterol LDL (mg/dL) |
| HDL | 65 | Colesterol HDL (mg/dL) |
| TG | 90 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Femenino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 0.4%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.284
   - Dominio: cardiovascular

**2. Aumento del colesterol protector HDL**
   - Accion: Realiza al menos 20 minutos de actividad fisica moderada (caminar rapido, subir escaleras) 4 dias esta semana. El ejercicio aumenta el HDL naturalmente.
   - Justificacion: El colesterol HDL es protector cardiovascular. Niveles bajos reducen esta proteccion. El ejercicio regular es la forma mas efectiva de aumentarlo.
   - Prioridad: 0.269
   - Dominio: lipidico

**3. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.268
   - Dominio: metabolico

**4. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.264
   - Dominio: cardiovascular

**5. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.253
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Adulto Hipertenso
**Descripcion:** Hombre de 45 años con hipertensión controlada

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 45 | Edad (años) |
| BMI | 27.0 | IMC (kg/m²) |
| BP | 145 | Presion Arterial (mmHg) |
| LDL | 140 | Colesterol LDL (mg/dL) |
| HDL | 42 | Colesterol HDL (mg/dL) |
| TG | 160 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | Si | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 16.5%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 4.50
- **Indice Lipidico:** 4.50
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.455
   - Dominio: metabolico

**2. Reduccion de comida rapida**
   - Accion: Limita la comida rapida a maximo 1 vez por semana. Prepara snacks saludables (frutas, frutos secos) para llevar a la universidad.
   - Justificacion: La comida rapida es alta en sodio, grasas saturadas y calorias, contribuyendo a multiples factores de riesgo.
   - Prioridad: 0.455
   - Dominio: metabolico

**3. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.384
   - Dominio: cardiovascular

**4. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.360
   - Dominio: cardiovascular

**5. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.342
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Diabético Tipo 2
**Descripcion:** Hombre de 50 años con diabetes tipo 2

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 50 | Edad (años) |
| BMI | 30.5 | IMC (kg/m²) |
| BP | 135 | Presion Arterial (mmHg) |
| LDL | 150 | Colesterol LDL (mg/dL) |
| HDL | 38 | Colesterol HDL (mg/dL) |
| TG | 220 | Trigliceridos (mg/dL) |
| DM | Si | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | Si | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | Si | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 14.1%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 8.50
- **Indice Metabolico:** 8.50

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.625
   - Dominio: metabolico

**2. Reduccion de bebidas azucaradas**
   - Accion: Sustituye 1 bebida azucarada diaria por agua. Lleva una botella de agua a clases para mantenerte hidratado.
   - Justificacion: Las bebidas azucaradas son una fuente principal de azucar anadida y se asocian con mayor riesgo cardiometabolico.
   - Prioridad: 0.625
   - Dominio: metabolico

**3. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.466
   - Dominio: metabolico

**4. Control glucemico preventivo**
   - Accion: Distribuye tus comidas en 4-5 porciones pequenas al dia, evitando ayunos prolongados. Reduce carbohidratos refinados (pan blanco, arroz blanco) y prioriza integrales.
   - Justificacion: La diabetes es un factor de riesgo cardiovascular importante. El control glucemico mediante alimentacion y actividad fisica es fundamental.
   - Prioridad: 0.453
   - Dominio: metabolico

**5. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.443
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Antecedentes Familiares
**Descripcion:** Hombre de 35 años con historial familiar coronario

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 35 | Edad (años) |
| BMI | 25.5 | IMC (kg/m²) |
| BP | 125 | Presion Arterial (mmHg) |
| LDL | 145 | Colesterol LDL (mg/dL) |
| HDL | 48 | Colesterol HDL (mg/dL) |
| TG | 150 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | Si | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 5.5%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 2.00
- **Indice Lipidico:** 2.50
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.455
   - Dominio: metabolico

**2. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.331
   - Dominio: cardiovascular

**3. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.298
   - Dominio: lipidico

**4. Aumento del colesterol protector HDL**
   - Accion: Realiza al menos 20 minutos de actividad fisica moderada (caminar rapido, subir escaleras) 4 dias esta semana. El ejercicio aumenta el HDL naturalmente.
   - Justificacion: El colesterol HDL es protector cardiovascular. Niveles bajos reducen esta proteccion. El ejercicio regular es la forma mas efectiva de aumentarlo.
   - Prioridad: 0.295
   - Dominio: lipidico

**5. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.294
   - Dominio: cardiovascular

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Síndrome Metabólico
**Descripcion:** Mujer de 48 años con síndrome metabólico

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 48 | Edad (años) |
| BMI | 33.0 | IMC (kg/m²) |
| BP | 140 | Presion Arterial (mmHg) |
| LDL | 160 | Colesterol LDL (mg/dL) |
| HDL | 35 | Colesterol HDL (mg/dL) |
| TG | 280 | Trigliceridos (mg/dL) |
| DM | Si | Diabetes |
| HTN | Si | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | Si | Glucosa Elevada |
| Sex | Femenino | Sexo (0=F, 1=M) |
| Obesity | Si | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 27.5%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 2.50
- **Indice Lipidico:** 8.50
- **Indice Metabolico:** 8.50

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.625
   - Dominio: metabolico

**2. Reduccion de bebidas azucaradas**
   - Accion: Sustituye 1 bebida azucarada diaria por agua. Lleva una botella de agua a clases para mantenerte hidratado.
   - Justificacion: Las bebidas azucaradas son una fuente principal de azucar anadida y se asocian con mayor riesgo cardiometabolico.
   - Prioridad: 0.625
   - Dominio: metabolico

**3. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.469
   - Dominio: lipidico

**4. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.456
   - Dominio: metabolico

**5. Control glucemico preventivo**
   - Accion: Distribuye tus comidas en 4-5 porciones pequenas al dia, evitando ayunos prolongados. Reduce carbohidratos refinados (pan blanco, arroz blanco) y prioriza integrales.
   - Justificacion: La diabetes es un factor de riesgo cardiovascular importante. El control glucemico mediante alimentacion y actividad fisica es fundamental.
   - Prioridad: 0.444
   - Dominio: metabolico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Adulto Mayor Sano
**Descripcion:** Hombre de 65 años con buenos hábitos

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 65 | Edad (años) |
| BMI | 24.0 | IMC (kg/m²) |
| BP | 130 | Presion Arterial (mmHg) |
| LDL | 110 | Colesterol LDL (mg/dL) |
| HDL | 55 | Colesterol HDL (mg/dL) |
| TG | 120 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 43.0%
- **Nivel Preventivo:** Moderado
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.317
   - Dominio: cardiovascular

**2. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.314
   - Dominio: metabolico

**3. Aumento del colesterol protector HDL**
   - Accion: Realiza al menos 20 minutos de actividad fisica moderada (caminar rapido, subir escaleras) 4 dias esta semana. El ejercicio aumenta el HDL naturalmente.
   - Justificacion: El colesterol HDL es protector cardiovascular. Niveles bajos reducen esta proteccion. El ejercicio regular es la forma mas efectiva de aumentarlo.
   - Prioridad: 0.276
   - Dominio: lipidico

**4. Control glucemico preventivo**
   - Accion: Distribuye tus comidas en 4-5 porciones pequenas al dia, evitando ayunos prolongados. Reduce carbohidratos refinados (pan blanco, arroz blanco) y prioriza integrales.
   - Justificacion: La diabetes es un factor de riesgo cardiovascular importante. El control glucemico mediante alimentacion y actividad fisica es fundamental.
   - Prioridad: 0.256
   - Dominio: metabolico

**5. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.252
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Alto Riesgo Múltiple
**Descripcion:** Hombre de 55 años con múltiples factores de riesgo

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 55 | Edad (años) |
| BMI | 32.0 | IMC (kg/m²) |
| BP | 160 | Presion Arterial (mmHg) |
| LDL | 180 | Colesterol LDL (mg/dL) |
| HDL | 32 | Colesterol HDL (mg/dL) |
| TG | 300 | Trigliceridos (mg/dL) |
| DM | Si | Diabetes |
| HTN | Si | Hipertension |
| Current_Smoker | Si | Fumador Actual |
| FH | Si | Antecedentes Familiares |
| FBS | Si | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | Si | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 96.5%
- **Nivel Preventivo:** Alto
- **Indice Cardiovascular:** 8.50
- **Indice Lipidico:** 10.00
- **Indice Metabolico:** 8.50

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.625
   - Dominio: metabolico

**2. Reduccion de bebidas azucaradas**
   - Accion: Sustituye 1 bebida azucarada diaria por agua. Lleva una botella de agua a clases para mantenerte hidratado.
   - Justificacion: Las bebidas azucaradas son una fuente principal de azucar anadida y se asocian con mayor riesgo cardiometabolico.
   - Prioridad: 0.625
   - Dominio: metabolico

**3. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.494
   - Dominio: lipidico

**4. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.460
   - Dominio: lipidico

**5. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.451
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Mujer Postmenopáusica
**Descripcion:** Mujer de 58 años con dislipidemia

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 58 | Edad (años) |
| BMI | 26.5 | IMC (kg/m²) |
| BP | 135 | Presion Arterial (mmHg) |
| LDL | 155 | Colesterol LDL (mg/dL) |
| HDL | 52 | Colesterol HDL (mg/dL) |
| TG | 170 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Femenino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 10.5%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 6.50
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.455
   - Dominio: metabolico

**2. Reduccion de comida rapida**
   - Accion: Limita la comida rapida a maximo 1 vez por semana. Prepara snacks saludables (frutas, frutos secos) para llevar a la universidad.
   - Justificacion: La comida rapida es alta en sodio, grasas saturadas y calorias, contribuyendo a multiples factores de riesgo.
   - Prioridad: 0.455
   - Dominio: metabolico

**3. Aumento del colesterol protector HDL**
   - Accion: Realiza al menos 20 minutos de actividad fisica moderada (caminar rapido, subir escaleras) 4 dias esta semana. El ejercicio aumenta el HDL naturalmente.
   - Justificacion: El colesterol HDL es protector cardiovascular. Niveles bajos reducen esta proteccion. El ejercicio regular es la forma mas efectiva de aumentarlo.
   - Prioridad: 0.399
   - Dominio: lipidico

**4. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.399
   - Dominio: lipidico

**5. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.398
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Universitario Estresado
**Descripcion:** Estudiante de 23 años con malos hábitos alimenticios

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 23 | Edad (años) |
| BMI | 26.0 | IMC (kg/m²) |
| BP | 128 | Presion Arterial (mmHg) |
| LDL | 125 | Colesterol LDL (mg/dL) |
| HDL | 42 | Colesterol HDL (mg/dL) |
| TG | 165 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 0.2%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 4.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.455
   - Dominio: metabolico

**2. Reduccion de comida rapida**
   - Accion: Limita la comida rapida a maximo 1 vez por semana. Prepara snacks saludables (frutas, frutos secos) para llevar a la universidad.
   - Justificacion: La comida rapida es alta en sodio, grasas saturadas y calorias, contribuyendo a multiples factores de riesgo.
   - Prioridad: 0.455
   - Dominio: metabolico

**3. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.332
   - Dominio: lipidico

**4. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.318
   - Dominio: lipidico

**5. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.317
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Deportista Activo
**Descripcion:** Hombre de 30 años muy activo físicamente

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 30 | Edad (años) |
| BMI | 23.0 | IMC (kg/m²) |
| BP | 118 | Presion Arterial (mmHg) |
| LDL | 80 | Colesterol LDL (mg/dL) |
| HDL | 70 | Colesterol HDL (mg/dL) |
| TG | 75 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 1.4%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.287
   - Dominio: cardiovascular

**2. Aumento del colesterol protector HDL**
   - Accion: Realiza al menos 20 minutos de actividad fisica moderada (caminar rapido, subir escaleras) 4 dias esta semana. El ejercicio aumenta el HDL naturalmente.
   - Justificacion: El colesterol HDL es protector cardiovascular. Niveles bajos reducen esta proteccion. El ejercicio regular es la forma mas efectiva de aumentarlo.
   - Prioridad: 0.281
   - Dominio: lipidico

**3. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.272
   - Dominio: metabolico

**4. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.260
   - Dominio: lipidico

**5. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.259
   - Dominio: cardiovascular

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Obesidad Severa
**Descripcion:** Hombre de 40 años con obesidad severa

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 40 | Edad (años) |
| BMI | 42.0 | IMC (kg/m²) |
| BP | 150 | Presion Arterial (mmHg) |
| LDL | 170 | Colesterol LDL (mg/dL) |
| HDL | 30 | Colesterol HDL (mg/dL) |
| TG | 350 | Trigliceridos (mg/dL) |
| DM | Si | Diabetes |
| HTN | Si | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | Si | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | Si | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 24.1%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 4.50
- **Indice Lipidico:** 10.00
- **Indice Metabolico:** 10.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.655
   - Dominio: metabolico

**2. Reduccion de bebidas azucaradas**
   - Accion: Sustituye 1 bebida azucarada diaria por agua. Lleva una botella de agua a clases para mantenerte hidratado.
   - Justificacion: Las bebidas azucaradas son una fuente principal de azucar anadida y se asocian con mayor riesgo cardiometabolico.
   - Prioridad: 0.655
   - Dominio: metabolico

**3. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.512
   - Dominio: lipidico

**4. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.471
   - Dominio: metabolico

**5. Control glucemico preventivo**
   - Accion: Distribuye tus comidas en 4-5 porciones pequenas al dia, evitando ayunos prolongados. Reduce carbohidratos refinados (pan blanco, arroz blanco) y prioriza integrales.
   - Justificacion: La diabetes es un factor de riesgo cardiovascular importante. El control glucemico mediante alimentacion y actividad fisica es fundamental.
   - Prioridad: 0.462
   - Dominio: metabolico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Fumador con Antecedentes
**Descripcion:** Hombre de 42 años fumador con historial familiar

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 42 | Edad (años) |
| BMI | 27.5 | IMC (kg/m²) |
| BP | 138 | Presion Arterial (mmHg) |
| LDL | 155 | Colesterol LDL (mg/dL) |
| HDL | 40 | Colesterol HDL (mg/dL) |
| TG | 190 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | Si | Fumador Actual |
| FH | Si | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 26.6%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 4.00
- **Indice Lipidico:** 6.50
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.455
   - Dominio: metabolico

**2. Reduccion de comida rapida**
   - Accion: Limita la comida rapida a maximo 1 vez por semana. Prepara snacks saludables (frutas, frutos secos) para llevar a la universidad.
   - Justificacion: La comida rapida es alta en sodio, grasas saturadas y calorias, contribuyendo a multiples factores de riesgo.
   - Prioridad: 0.455
   - Dominio: metabolico

**3. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.381
   - Dominio: lipidico

**4. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.381
   - Dominio: lipidico

**5. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.378
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Mujer con DM Gestacional Previa
**Descripcion:** Mujer de 38 años con antecedente de diabetes gestacional

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 38 | Edad (años) |
| BMI | 28.0 | IMC (kg/m²) |
| BP | 125 | Presion Arterial (mmHg) |
| LDL | 130 | Colesterol LDL (mg/dL) |
| HDL | 48 | Colesterol HDL (mg/dL) |
| TG | 145 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | Si | Glucosa Elevada |
| Sex | Femenino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 1.4%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 2.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.495
   - Dominio: metabolico

**2. Reduccion de bebidas azucaradas**
   - Accion: Sustituye 1 bebida azucarada diaria por agua. Lleva una botella de agua a clases para mantenerte hidratado.
   - Justificacion: Las bebidas azucaradas son una fuente principal de azucar anadida y se asocian con mayor riesgo cardiometabolico.
   - Prioridad: 0.495
   - Dominio: metabolico

**3. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.330
   - Dominio: metabolico

**4. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.300
   - Dominio: cardiovascular

**5. Control glucemico preventivo**
   - Accion: Distribuye tus comidas en 4-5 porciones pequenas al dia, evitando ayunos prolongados. Reduce carbohidratos refinados (pan blanco, arroz blanco) y prioriza integrales.
   - Justificacion: La diabetes es un factor de riesgo cardiovascular importante. El control glucemico mediante alimentacion y actividad fisica es fundamental.
   - Prioridad: 0.287
   - Dominio: metabolico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Adulto Joven Límite
**Descripcion:** Joven de 19 años con sobrepeso inicial

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 19 | Edad (años) |
| BMI | 26.5 | IMC (kg/m²) |
| BP | 120 | Presion Arterial (mmHg) |
| LDL | 115 | Colesterol LDL (mg/dL) |
| HDL | 45 | Colesterol HDL (mg/dL) |
| TG | 130 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | Si | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 0.8%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 2.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.455
   - Dominio: metabolico

**2. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.323
   - Dominio: cardiovascular

**3. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.297
   - Dominio: cardiovascular

**4. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.267
   - Dominio: metabolico

**5. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.241
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Hipertensión Severa
**Descripcion:** Hombre de 52 años con hipertensión severa

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 52 | Edad (años) |
| BMI | 29.0 | IMC (kg/m²) |
| BP | 175 | Presion Arterial (mmHg) |
| LDL | 145 | Colesterol LDL (mg/dL) |
| HDL | 38 | Colesterol HDL (mg/dL) |
| TG | 200 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | Si | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | Si | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 63.0%
- **Nivel Preventivo:** Alto
- **Indice Cardiovascular:** 8.00
- **Indice Lipidico:** 8.50
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.459
   - Dominio: cardiovascular

**2. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.455
   - Dominio: metabolico

**3. Reduccion de comida rapida**
   - Accion: Limita la comida rapida a maximo 1 vez por semana. Prepara snacks saludables (frutas, frutos secos) para llevar a la universidad.
   - Justificacion: La comida rapida es alta en sodio, grasas saturadas y calorias, contribuyendo a multiples factores de riesgo.
   - Prioridad: 0.455
   - Dominio: metabolico

**4. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.447
   - Dominio: cardiovascular

**5. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.428
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Mujer Joven Fumadora
**Descripcion:** Mujer de 29 años fumadora con anticonceptivos

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 29 | Edad (años) |
| BMI | 22.5 | IMC (kg/m²) |
| BP | 122 | Presion Arterial (mmHg) |
| LDL | 105 | Colesterol LDL (mg/dL) |
| HDL | 50 | Colesterol HDL (mg/dL) |
| TG | 110 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | Si | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | No | Glucosa Elevada |
| Sex | Femenino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | No | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 2.1%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 2.00
- **Indice Lipidico:** 0.00
- **Indice Metabolico:** 0.00

#### Recomendaciones Principales
**1. Control preventivo de presion arterial**
   - Accion: Reduce el consumo de sodio a menos de 2300 mg diarios y evita alimentos ultraprocesados esta semana. Considera medir tu presion arterial en la enfermeria de tu universidad.
   - Justificacion: La presion arterial elevada fue un factor relevante en tu resultado preventivo. El control temprano puede reducir significativamente el riesgo cardiovascular a largo plazo.
   - Prioridad: 0.327
   - Dominio: cardiovascular

**2. Monitoreo de presion arterial**
   - Accion: Mide tu presion arterial al menos una vez esta semana en la enfermeria universitaria o farmacia. Anota los valores para seguimiento.
   - Justificacion: Tu nivel de presion arterial indica que seria beneficioso un seguimiento preventivo regular.
   - Prioridad: 0.296
   - Dominio: cardiovascular

**3. Reduccion de tabaco o vapeo**
   - Accion: Si fumas o vapeas, intenta reducir el consumo en un 25% esta semana. Identifica los momentos de mayor consumo (estres academico, reuniones sociales) y busca alternativas.
   - Justificacion: El consumo de tabaco o vapeo incrementa significativamente el riesgo cardiovascular. Reducirlo o eliminarlo es una de las acciones mas efectivas para tu salud.
   - Prioridad: 0.279
   - Dominio: cardiovascular

**4. Regulacion de glucosa en ayunas**
   - Accion: Evita cenar tarde y reduce el consumo de carbohidratos simples en la noche. Incluye proteina en cada comida para estabilizar la glucosa.
   - Justificacion: La glucosa elevada en ayunas indica resistencia a la insulina temprana. Cambios en alimentacion y horarios pueden normalizarla.
   - Prioridad: 0.272
   - Dominio: metabolico

**5. Aumento del colesterol protector HDL**
   - Accion: Realiza al menos 20 minutos de actividad fisica moderada (caminar rapido, subir escaleras) 4 dias esta semana. El ejercicio aumenta el HDL naturalmente.
   - Justificacion: El colesterol HDL es protector cardiovascular. Niveles bajos reducen esta proteccion. El ejercicio regular es la forma mas efectiva de aumentarlo.
   - Prioridad: 0.247
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

### Prediabetes
**Descripcion:** Hombre de 47 años con prediabetes y sobrepeso

#### Datos del Formulario
| Variable | Valor | Descripcion |
|----------|-------|-------------|
| Age | 47 | Edad (años) |
| BMI | 29.5 | IMC (kg/m²) |
| BP | 132 | Presion Arterial (mmHg) |
| LDL | 140 | Colesterol LDL (mg/dL) |
| HDL | 40 | Colesterol HDL (mg/dL) |
| TG | 195 | Trigliceridos (mg/dL) |
| DM | No | Diabetes |
| HTN | No | Hipertension |
| Current_Smoker | No | Fumador Actual |
| FH | No | Antecedentes Familiares |
| FBS | Si | Glucosa Elevada |
| Sex | Masculino | Sexo (0=F, 1=M) |
| Obesity | No | Obesidad |
| DLP | Si | Dislipidemia |

#### Analisis de Riesgo
- **Probabilidad de Riesgo:** 4.0%
- **Nivel Preventivo:** Bajo
- **Indice Cardiovascular:** 0.00
- **Indice Lipidico:** 6.50
- **Indice Metabolico:** 2.00

#### Recomendaciones Principales
**1. Reduccion del sedentarismo academico**
   - Accion: Cada hora de estudio, levantate y camina 5 minutos. Usa escaleras en lugar de ascensor. Considera estudiar de pie parte del tiempo.
   - Justificacion: El sedentarismo prolongado por estudio es comun en universitarios y aumenta el riesgo cardiometabolico.
   - Prioridad: 0.495
   - Dominio: metabolico

**2. Reduccion de bebidas azucaradas**
   - Accion: Sustituye 1 bebida azucarada diaria por agua. Lleva una botella de agua a clases para mantenerte hidratado.
   - Justificacion: Las bebidas azucaradas son una fuente principal de azucar anadida y se asocian con mayor riesgo cardiometabolico.
   - Prioridad: 0.495
   - Dominio: metabolico

**3. Manejo integral de dislipidemia**
   - Accion: Adopta un patron alimentario tipo mediterraneo: mas frutas, verduras, legumbres, pescado y aceite de oliva. Menos carnes rojas, procesados y azucares.
   - Justificacion: La dislipidemia diagnosticada requiere atencion a la alimentacion como base del manejo. La dieta mediterranea tiene evidencia solida en prevencion cardiovascular.
   - Prioridad: 0.392
   - Dominio: lipidico

**4. Reduccion de trigliceridos**
   - Accion: Reduce el consumo de bebidas azucaradas y alcohol esta semana. Sustituye refrescos por agua o te sin azucar. Limita el alcohol a maximo 2 ocasiones semanales.
   - Justificacion: Los trigliceridos elevados se relacionan principalmente con el consumo de azucares simples y alcohol. Son altamente modificables con cambios de habitos.
   - Prioridad: 0.390
   - Dominio: lipidico

**5. Mejora del perfil lipidico - Colesterol LDL**
   - Accion: Reduce el consumo de grasas saturadas esta semana: evita frituras, embutidos y comida rapida. Incluye al menos una porcion de fibra soluble (avena, legumbres) al dia.
   - Justificacion: Tu nivel de colesterol LDL puede mejorarse con cambios alimentarios. La dieta es la primera linea de intervencion en prevencion cardiovascular.
   - Prioridad: 0.382
   - Dominio: lipidico

#### Plan Semanal (Resumen)
- **Semana 1:** Inicio gradual - habitos sencillos
- **Semana 2:** Consolidacion de habitos
- **Semana 3:** Consolidacion de habitos
- **Semana 4:** Consolidacion de habitos

---

## Estadisticas Finales

- **Pruebas exitosas:** 20/20
- **Pruebas con error:** 0
- **Probabilidad promedio:** 17.1%
- **Probabilidad maxima:** 96.5%
- **Probabilidad minima:** 0.2%
- **Distribucion de niveles:** Bajo=17, Moderado=1, Alto=2

---

*Nota: Este sistema genera recomendaciones preventivas y educativas, NO diagnosticos medicos.*
