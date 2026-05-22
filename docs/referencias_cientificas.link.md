# Referencias cientificas seleccionadas - Recomendaciones preventivas

Este archivo contiene la seleccion final de referencias usadas por el backend para respaldar las recomendaciones preventivas de la app. La app no muestra citas academicas al estudiante; solo usa `referenciaId` y `referenciaIds` para trazabilidad interna y defensa de tesis.

Tema de tesis: aplicacion movil basada en machine learning para la deteccion temprana de enfermedad coronaria en estudiantes universitarios con mal estilo de vida.

## Criterio de seleccion

De la lista amplia inicial se dejo una seleccion mas defendible y manejable:

- Total de referencias usadas por backend: 30.
- Prioridad: guias clinicas, declaraciones cientificas, revisiones sistematicas, metaanalisis y estudios mHealth recientes.
- Se retiraron referencias redundantes, antiguas o demasiado indirectas.
- Cuando una fuente completa no fue accesible libremente, se uso la ficha oficial, resumen PubMed, DOI o pagina de la revista para verificar pertinencia.
- Las recomendaciones se redactaron para estudiantes: accion corta, concreta, medible y sin frases tipo "segun X estudio".

## Matriz variable - recomendacion - evidencia

| Variable o habito | Dominio | Uso en recomendacion | Referencias usadas |
|---|---|---|---|
| HTN | Cardiovascular | Medir presion y reducir sodio/ultraprocesados | REF_HTN_001, REF_HTN_003, REF_LE8_001 |
| BP | Cardiovascular | Registro preventivo de presion arterial | REF_HTN_001, REF_HTN_003 |
| Current Smoker | Cardiovascular | Reducir tabaco/vapeo con metas concretas | REF_VAPE_001, REF_SMOKE_001, REF_LE8_001 |
| FH | Cardiovascular | Contexto no modificable y refuerzo de prevencion | REF_CCS_001, REF_LE8_001 |
| LDL | Lipidico | Reducir grasas saturadas/ultraprocesados y aumentar fibra | REF_LDL_003, REF_DLP_001, REF_LE8_001 |
| HDL | Lipidico | Aumentar actividad fisica regular | REF_LE8_001, REF_PA_002, REF_UNIV_PA_001 |
| TG | Lipidico | Reducir bebidas azucaradas y alcohol | REF_TG_002, REF_SSB_001, REF_ALCOHOL_001 |
| DLP_Y | Lipidico | Manejo integral de dislipidemia | REF_DLP_001, REF_LDL_003, REF_UPF_001 |
| DM | Metabolico | Control glucemico preventivo | REF_DM_001, REF_DM_002, REF_DM_003 |
| FBS | Metabolico | Reducir carga glucemica nocturna | REF_DM_004, REF_SSB_001, REF_LE8_001 |
| Obesity_Y | Metabolico | Meta gradual de peso y habitos sostenibles | REF_OB_001, REF_OB_003, REF_LE8_001 |
| BMI | Metabolico | Actividad aerobica + fuerza basica | REF_OB_003, REF_PA_002, REF_UNIV_PA_001 |
| Age | No modificable | Prevencion temprana y continuidad de seguimiento | REF_LE8_001, REF_MHEALTH_001, REF_MHEALTH_002 |
| Sex_Male | No modificable | Contexto de riesgo, sin accion alarmista | REF_CCS_001, REF_LE8_001 |
| Sedentarismo | Habito universitario | Pausas activas durante estudio | REF_SED_001, REF_APP_PA_001, REF_UNIV_PA_001 |
| Bebidas energizantes | Habito universitario | Limitar uso en estudio/desvelo | REF_ENERGY_001, REF_HTN_001 |
| Sueno irregular | Habito universitario | Regularizar horario de dormir | REF_SLEEP_002, REF_SLEEP_003, REF_LE8_001 |
| Estres academico | Habito universitario | Respiracion/planificacion breve | REF_STRESS_001, REF_MHEALTH_002 |
| Alcohol social | Habito universitario | Alternar con agua y evitar mezclas azucaradas | REF_ALCOHOL_001, REF_TG_002 |
| Comida rapida | Habito universitario | Reducir ultraprocesados y mejorar calidad de dieta | REF_UPF_001, REF_UPF_002, REF_DIET_APP_001 |
| Bebidas azucaradas | Habito universitario | Cambiar una bebida por agua | REF_SSB_001, REF_DM_004, REF_LE8_001 |

---

## Referencias seleccionadas

### REF_HTN_001
- Cita: McEvoy, J. W., McCarthy, C. P., Bruno, R. M., et al. (2024). 2024 ESC Guidelines for the management of elevated blood pressure and hypertension. European Heart Journal, 45(38), 3912-4018.
- DOI: 10.1093/eurheartj/ehae178
- URL: https://academic.oup.com/eurheartj/article/45/38/3912/7741010
- Respalda: medicion, seguimiento y manejo preventivo de presion arterial elevada e hipertension.
- Traduccion a app: medir presion esta semana y reducir exposicion a sodio/ultraprocesados.

### REF_HTN_003
- Cita: Mancia, G., Kreutz, R., Brunström, M., Burnier, M., Grassi, G., Januszewicz, A., et al. (2023). 2023 ESH Guidelines for the management of arterial hypertension. Journal of Hypertension, 41(12), 1874-2071.
- DOI: 10.1097/HJH.0000000000003480
- URL: https://journals.lww.com/jhypertension/fulltext/2023/12000/2023_esh_guidelines_for_the_management_of_arterial.2.aspx
- Respalda: medicion correcta de PA, evaluacion de riesgo y cambios de estilo de vida.
- Traduccion a app: registro preventivo de presion sin lenguaje alarmista.

### REF_LE8_001
- Cita: Lloyd-Jones, D. M., Allen, N. B., Anderson, C. A. M., et al. (2022). Life's Essential 8: Updating and enhancing the American Heart Association's construct of cardiovascular health. Circulation, 146(5), e18-e43.
- DOI: 10.1161/CIR.0000000000001078
- URL: https://www.ahajournals.org/doi/10.1161/CIR.0000000000001078
- Respalda: marco integral de dieta, actividad fisica, nicotina, sueno, peso, lipidos, glucosa y presion arterial.
- Traduccion a app: estructura general de recomendaciones preventivas por habitos modificables.

### REF_VAPE_001
- Cita: Rose, J. J., Krishnan-Sarin, S., Exil, V. J., et al. (2023). Cardiopulmonary impact of electronic cigarettes and vaping products: A scientific statement from the American Heart Association. Circulation, 148(8), 703-728.
- DOI: 10.1161/CIR.0000000000001160
- URL: https://pubmed.ncbi.nlm.nih.gov/37458106/
- Respalda: impacto cardiopulmonar del vapeo, especialmente relevante en jovenes.
- Traduccion a app: reducir vapeo con metas concretas semanales.

### REF_SMOKE_001
- Cita: Bhatnagar, A., Creamer, M. R., Henderson, K. J., et al. (2023). E-cigarettes and cardiovascular disease: A path forward for science and policy. Circulation, 147(9), 741-756.
- DOI: 10.1161/CIRCULATIONAHA.122.063017
- URL: https://www.ahajournals.org/doi/10.1161/CIRCULATIONAHA.122.063017
- Respalda: evidencia biologica y epidemiologica sobre e-cigarettes y salud cardiovascular.
- Traduccion a app: no presentar vapeo como alternativa inocua.

### REF_CCS_001
- Cita: Vrints, C., Andreotti, F., Koskinas, K. C., et al. (2024). 2024 ESC Guidelines for the management of chronic coronary syndromes. European Heart Journal, 45(36), 3415-3537.
- DOI: 10.1093/eurheartj/ehae177
- URL: https://academic.oup.com/eurheartj/article/45/36/3415/7743115
- Respalda: enfoque preventivo, estratificacion de riesgo y control de factores asociados a enfermedad coronaria.
- Traduccion a app: mantener lenguaje de orientacion preventiva, no diagnostica.

### REF_LDL_003
- Cita: Lloyd-Jones, D. M., Morris, P. B., Ballantyne, C. M., et al. (2022). 2022 ACC Expert Consensus Decision Pathway on nonstatin therapies for LDL-cholesterol lowering in ASCVD risk management. Journal of the American College of Cardiology, 80(14), 1366-1418.
- DOI: 10.1016/j.jacc.2022.07.006
- URL: https://www.jacc.org/doi/10.1016/j.jacc.2022.07.006
- Respalda: LDL-C como marcador central en riesgo aterosclerotico.
- Traduccion a app: recomendar fibra y menor consumo de frituras/embutidos/comida rapida.

### REF_DLP_001
- Cita: Virani, S. S., Newby, L. K., Arnold, S. V., et al. (2023). 2023 AHA/ACC/ACCP/ASPC/NLA/PCNA Guideline for chronic coronary disease. Circulation, 148(24), e364-e410.
- DOI: 10.1161/CIR.0000000000001168
- URL: https://www.ahajournals.org/doi/10.1161/CIR.0000000000001168
- Respalda: control de factores lipidicos y estilo de vida en enfermedad coronaria cronica.
- Traduccion a app: manejo integral del perfil lipidico.

### REF_TG_002
- Cita: Xu, D., Xie, L., Cheng, C., Xue, F., & Sun, C. (2024). Triglyceride-rich lipoproteins and cardiovascular diseases. Frontiers in Endocrinology, 15, 1409653.
- DOI: 10.3389/fendo.2024.1409653
- URL: https://www.frontiersin.org/articles/10.3389/fendo.2024.1409653/full
- Respalda: relacion entre lipoproteinas ricas en trigliceridos, aterosclerosis y enfermedad cardiovascular.
- Traduccion a app: reducir carga de azucar y alcohol cuando TG esta elevado.

### REF_DM_001
- Cita: American Diabetes Association Professional Practice Committee. (2024). Standards of Care in Diabetes-2024. Diabetes Care, 47(Suppl. 1), S1-S321.
- DOI: 10.2337/dc24-SINT
- URL: https://diabetesjournals.org/care/issue/47/Supplement_1
- Respalda: recomendaciones integrales para diabetes, riesgo cardiovascular y prevencion de complicaciones.
- Traduccion a app: control glucemico preventivo y seguimiento educativo.

### REF_DM_002
- Cita: Marx, N., Federici, M., Schütt, K., et al. (2023). 2023 ESC Guidelines for cardiovascular disease in patients with diabetes. European Heart Journal, 44(39), 4043-4140.
- DOI: 10.1093/eurheartj/ehad192
- URL: https://academic.oup.com/eurheartj/article/44/39/4043/7238227
- Respalda: integracion del riesgo cardiovascular y metabolico en diabetes.
- Traduccion a app: elevar prioridad preventiva cuando DM aparece en perfil joven.

### REF_DM_003
- Cita: Sperling, L. S., Mechanick, J. I., Neeland, I. J., et al. (2022). Comprehensive management of cardiovascular risk factors for adults with type 2 diabetes. Circulation, 145(9), e722-e759.
- DOI: 10.1161/CIR.0000000000001040
- URL: https://www.ahajournals.org/doi/10.1161/CIR.0000000000001040
- Respalda: control integral de glucosa, presion, lipidos, peso y estilo de vida.
- Traduccion a app: priorizar glucosa y habitos cardiometabolicos.

### REF_DM_004
- Cita: American Diabetes Association Professional Practice Committee. (2024). Prevention or delay of diabetes and associated comorbidities: Standards of Care in Diabetes-2024. Diabetes Care, 47(Suppl. 1), S43-S51.
- DOI: 10.2337/dc24-S003
- URL: https://pubmed.ncbi.nlm.nih.gov/38078581/
- Respalda: prevencion o retraso de diabetes tipo 2 mediante cambios de estilo de vida.
- Traduccion a app: glucosa en ayunas elevada como oportunidad preventiva.

### REF_OB_001
- Cita: Lingvay, I., Sumithran, P., Cohen, R. V., & le Roux, C. W. (2022). Obesity management as a primary treatment goal for type 2 diabetes. The Lancet, 399(10322), 394-405.
- DOI: 10.1016/S0140-6736(21)01919-X
- URL: https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(21)01919-X/fulltext
- Respalda: manejo del peso como objetivo cardiometabolico.
- Traduccion a app: metas graduales, no dietas extremas.

### REF_OB_003
- Cita: Ndumele, C. E., Neeland, I. J., Tuttle, K. R., et al. (2023). Cardiovascular-kidney-metabolic health: A presidential advisory from the American Heart Association. Circulation, 148(20), 1606-1635.
- DOI: 10.1161/CIR.0000000000001184
- URL: https://www.ahajournals.org/doi/10.1161/CIR.0000000000001184
- Respalda: relacion integrada entre adiposidad, metabolismo y salud cardiovascular.
- Traduccion a app: dominios metabolico y cardiovascular integrados.

### REF_PA_002
- Cita: Lloyd-Jones, D. M., Allen, N. B., Anderson, C. A. M., et al. (2022). Life's Essential 8. Circulation, 146(5), e18-e43.
- DOI: 10.1161/CIR.0000000000001078
- URL: https://www.ahajournals.org/doi/10.1161/CIR.0000000000001078
- Respalda: actividad fisica como componente esencial de salud cardiovascular.
- Traduccion a app: caminatas cortas y actividad moderada semanal.

### REF_UNIV_PA_001
- Cita: Biber, D. D., Stoepker, P., Davis, A., & Ha, T. (2022). College student physical activity: A systematic review. Journal of Health, Sports, and Kinesiology, 3(2), 4-13.
- DOI: 10.47544/johsk.2022.3.2.4
- URL: https://doi.org/10.47544/johsk.2022.3.2.4
- Respalda: intervenciones de actividad fisica en universitarios.
- Traduccion a app: metas compatibles con clases y estudio.

### REF_SED_001
- Cita: Wu, J., Yang, L., Jing, Y., Ran, L., Xu, Y., & Zhou, N. (2022). Sedentary time and its association with risk of cardiovascular diseases. BMC Public Health, 22, 286.
- DOI: 10.1186/s12889-022-12728-6
- URL: https://bmcpublichealth.biomedcentral.com/articles/10.1186/s12889-022-12728-6
- Respalda: tiempo sedentario y pantalla asociados con salud cardiovascular.
- Traduccion a app: pausas activas durante estudio prolongado.

### REF_SLEEP_002
- Cita: Makarem, N., Alcántara, C., Williams, N., et al. (2022). Sleep and cardiovascular health: Evidence, mechanisms, and future directions. Current Atherosclerosis Reports, 24, 867-883.
- DOI: 10.1007/s11883-022-01071-7
- URL: https://link.springer.com/article/10.1007/s11883-022-01071-7
- Respalda: sueño como factor de salud cardiovascular.
- Traduccion a app: regularidad de sueño como habito preventivo.

### REF_SLEEP_003
- Cita: Pan, Y., Zhou, Y., Shi, X., He, S., & Lai, W. (2023). The association between sleep deprivation and the risk of cardiovascular diseases: A systematic meta-analysis. Biomedical Reports, 19(5), 78.
- DOI: 10.3892/br.2023.1660
- URL: https://www.spandidos-publications.com/10.3892/br.2023.1660
- Respalda: privacion de sueño asociada con mayor riesgo cardiovascular.
- Traduccion a app: metas concretas de horario de dormir.

### REF_STRESS_001
- Cita: Steptoe, A., & Kivimäki, M. (2022). Stress and cardiovascular disease: An update on current knowledge. Annual Review of Public Health, 43, 57-74.
- DOI: 10.1146/annurev-publhealth-052020-110927
- URL: https://www.annualreviews.org/doi/10.1146/annurev-publhealth-052020-110927
- Respalda: estres cronico como factor relacionado con riesgo cardiovascular.
- Traduccion a app: respiracion/planificacion como accion de baja carga.

### REF_SSB_001
- Cita: Malik, V. S., Li, Y., Pan, A., et al. (2022). Long-term consumption of sugar-sweetened and artificially sweetened beverages and risk of mortality. Circulation, 145(16), 1163-1175.
- DOI: 10.1161/CIRCULATIONAHA.121.057430
- URL: https://www.ahajournals.org/doi/10.1161/CIRCULATIONAHA.121.057430
- Respalda: bebidas azucaradas y riesgo cardiometabolico.
- Traduccion a app: cambiar una bebida por agua.

### REF_ALCOHOL_001
- Cita: Biddinger, K. J., Emdin, C. A., Haas, M. E., et al. (2022). Association of habitual alcohol intake with risk of cardiovascular disease. JAMA Network Open, 5(3), e223849.
- DOI: 10.1001/jamanetworkopen.2022.3849
- URL: https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2790520
- Respalda: asociacion entre consumo habitual de alcohol y riesgo cardiovascular.
- Traduccion a app: moderar alcohol social, evitar combinaciones azucaradas.

### REF_ENERGY_001
- Cita: Gualberto, P. I. B., Benvindo, V. V., Waclawovsky, G., & Deresz, L. F. (2024). Acute effects of energy drink consumption on cardiovascular parameters in healthy adults. Nutrition Reviews, 82(8), 1028-1045.
- DOI: 10.1093/nutrit/nuad112
- URL: https://academic.oup.com/nutritionreviews/article/82/8/1028/7275419
- Respalda: efectos agudos de bebidas energizantes en parametros cardiovasculares.
- Traduccion a app: limitar energizantes en periodos de estudio/desvelo.

### REF_UPF_001
- Cita: Lane, M. M., Gamage, E., Du, S., et al. (2024). Ultra-processed food exposure and adverse health outcomes: Umbrella review of epidemiological meta-analyses. BMJ, 384, e077310.
- DOI: 10.1136/bmj-2023-077310
- URL: https://www.bmj.com/content/384/bmj-2023-077310
- Respalda: ultraprocesados asociados con resultados adversos, especialmente cardiometabolicos.
- Traduccion a app: reducir comida rapida y snacks ultraprocesados.

### REF_UPF_002
- Cita: Mendoza, K., Smith-Warner, S. A., Rossato, S. L., Khandpur, N., Manson, J. E., Qi, L., et al. (2024). Ultra-processed foods and cardiovascular disease: Analysis of three large US prospective cohorts and a systematic review/meta-analysis. The Lancet Regional Health - Americas, 37, 100859.
- DOI: 10.1016/j.lana.2024.100859
- URL: https://pubmed.ncbi.nlm.nih.gov/39286398/
- Respalda: asociacion entre ultraprocesados y riesgo cardiovascular/coronario.
- Traduccion a app: reemplazar comida rapida por opciones simples.

### REF_DIET_APP_001
- Cita: Jackson, R. A., Stotz, S. A., Sijercic, I., et al. (2023). Impact of mHealth interventions on supporting dietary adherence in cardiovascular disease: A systematic review. Journal of Nutrition Education and Behavior, 55(6), 419-436.
- DOI: 10.1016/j.jneb.2023.03.008
- URL: https://www.jneb.org/article/S1499-4046(23)00058-1/fulltext
- Respalda: mHealth puede apoyar adherencia alimentaria en riesgo cardiovascular.
- Traduccion a app: recomendaciones alimentarias simples y seguimiento semanal.

### REF_MHEALTH_001
- Cita: Devani, R. N., Kirubakaran, A., & Molokhia, M. (2022). Digital health RCT interventions for cardiovascular disease risk reduction: A systematic review and meta-analysis. Health and Technology, 12, 687-700.
- DOI: 10.1007/s12553-022-00651-0
- URL: https://link.springer.com/article/10.1007/s12553-022-00651-0
- Respalda: intervenciones digitales para reduccion de riesgo cardiovascular.
- Traduccion a app: plan preventivo y seguimiento basico.

### REF_MHEALTH_002
- Cita: Chavez-Ecos, F. A., Chavez-Ecos, R., Vergara Sanchez, C., Chavez-Gutarra, M. A., Agarwala, A., & Camacho-Caballero, K. (2024). Mobile health apps for cardiovascular risk assessment: A systematic review. Frontiers in Cardiovascular Medicine, 11, 1420274.
- DOI: 10.3389/fcvm.2024.1420274
- URL: https://www.frontiersin.org/articles/10.3389/fcvm.2024.1420274/full
- Respalda: necesidad de calidad, funcionalidad y trazabilidad en apps de evaluacion cardiovascular.
- Traduccion a app: justificar endpoint /recommend, referencias internas y lenguaje preventivo.

### REF_APP_PA_001
- Cita: Direito, A., Walsh, D., Hinbarji, M., et al. (2022). Behaviour change techniques in cardiovascular disease smartphone apps to improve physical activity and sedentary behaviour. International Journal of Behavioral Nutrition and Physical Activity, 19, 81.
- DOI: 10.1186/s12966-022-01319-8
- URL: https://ijbnpa.biomedcentral.com/articles/10.1186/s12966-022-01319-8
- Respalda: tecnicas de cambio de comportamiento en apps para actividad fisica y sedentarismo.
- Traduccion a app: plan semanal simple y estados de progreso.

## Nota metodologica

Estas referencias respaldan recomendaciones educativas y preventivas, no diagnosticos medicos. La logica de priorizacion del backend combina explicabilidad del modelo, dominios clinicos, modificabilidad y severidad preventiva. Las citas justifican la base cientifica de cada familia de recomendacion, mientras que el texto mostrado al estudiante se mantiene breve y accionable.

Ultima actualizacion: Abril 2026.
