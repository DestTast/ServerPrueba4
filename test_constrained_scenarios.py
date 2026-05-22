from fastapi.testclient import TestClient
import main


client = TestClient(main.app)

scenarios = {
    "Joven Sano": dict(Age=22, BMI=22.5, BP=115, LDL=90, HDL=55, TG=100, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=0, DLP=0),
    "Joven con Sobrepeso": dict(Age=25, BMI=28.5, BP=125, LDL=130, HDL=40, TG=180, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=1, DLP=1),
    "Fumador Joven": dict(Age=28, BMI=24.0, BP=130, LDL=120, HDL=45, TG=140, DM=0, HTN=0, Current_Smoker=1, FH=0, FBS=0, Sex=1, Obesity=0, DLP=0),
    "Diabetico Tipo 2": dict(Age=50, BMI=30.5, BP=135, LDL=150, HDL=38, TG=220, DM=1, HTN=0, Current_Smoker=0, FH=0, FBS=1, Sex=1, Obesity=1, DLP=1),
    "Sindrome Metabolico": dict(Age=48, BMI=33.0, BP=140, LDL=160, HDL=35, TG=280, DM=1, HTN=1, Current_Smoker=0, FH=0, FBS=1, Sex=0, Obesity=1, DLP=1),
    "Adulto Mayor Sano": dict(Age=65, BMI=24.0, BP=130, LDL=110, HDL=55, TG=120, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=0, DLP=0),
    "Alto Riesgo Multiple": dict(Age=55, BMI=32.0, BP=160, LDL=180, HDL=32, TG=300, DM=1, HTN=1, Current_Smoker=1, FH=1, FBS=1, Sex=1, Obesity=1, DLP=1),
    "Obesidad Severa": dict(Age=40, BMI=42.0, BP=150, LDL=170, HDL=30, TG=350, DM=1, HTN=1, Current_Smoker=0, FH=0, FBS=1, Sex=1, Obesity=1, DLP=1),
    "Hipertension Severa": dict(Age=52, BMI=29.0, BP=175, LDL=145, HDL=38, TG=200, DM=0, HTN=1, Current_Smoker=0, FH=1, FBS=0, Sex=1, Obesity=0, DLP=1),
    "Prediabetes": dict(Age=47, BMI=29.5, BP=132, LDL=140, HDL=40, TG=195, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=1, Sex=1, Obesity=0, DLP=1),
}


for name, payload in scenarios.items():
    response = client.post("/recommend", json=payload)
    response.raise_for_status()
    data = response.json()
    resultado = data["resultado"]
    print(
        f"{name:24s} {resultado['probabilidad'] * 100:6.2f}% "
        f"{resultado['nivelPreventivo']:30s} recs={len(data['recomendaciones'])}"
    )
