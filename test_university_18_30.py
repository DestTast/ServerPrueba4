from fastapi.testclient import TestClient
import main


client = TestClient(main.app)

scenarios = {
    "01 Mujer sana activa": dict(Age=18, BMI=20.8, BP=108, LDL=82, HDL=68, TG=75, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=0, Obesity=0, DLP=0),
    "02 Hombre sano": dict(Age=20, BMI=22.0, BP=112, LDL=90, HDL=58, TG=95, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=0, DLP=0),
    "03 Sedentarismo sobrepeso": dict(Age=21, BMI=28.0, BP=122, LDL=125, HDL=42, TG=165, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=1, DLP=1),
    "04 Vapeo/tabaco leve": dict(Age=22, BMI=23.5, BP=120, LDL=105, HDL=48, TG=130, DM=0, HTN=0, Current_Smoker=1, FH=0, FBS=0, Sex=1, Obesity=0, DLP=0),
    "05 Presion limite": dict(Age=23, BMI=24.8, BP=134, LDL=110, HDL=50, TG=145, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=0, DLP=0),
    "06 Dislipidemia aislada": dict(Age=24, BMI=24.5, BP=118, LDL=155, HDL=38, TG=210, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=0, DLP=1),
    "07 Antecedente familiar": dict(Age=25, BMI=23.8, BP=118, LDL=115, HDL=52, TG=120, DM=0, HTN=0, Current_Smoker=0, FH=1, FBS=0, Sex=1, Obesity=0, DLP=0),
    "08 Mujer fumadora": dict(Age=25, BMI=22.5, BP=118, LDL=100, HDL=55, TG=105, DM=0, HTN=0, Current_Smoker=1, FH=0, FBS=0, Sex=0, Obesity=0, DLP=0),
    "09 Obesidad joven": dict(Age=26, BMI=32.5, BP=128, LDL=135, HDL=40, TG=190, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=1, DLP=1),
    "10 Glucosa elevada": dict(Age=27, BMI=29.0, BP=126, LDL=125, HDL=43, TG=175, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=1, Sex=1, Obesity=0, DLP=1),
    "11 Hipertension joven": dict(Age=28, BMI=27.0, BP=145, LDL=130, HDL=42, TG=160, DM=0, HTN=1, Current_Smoker=0, FH=0, FBS=0, Sex=1, Obesity=0, DLP=1),
    "12 Fumador + dislipidemia": dict(Age=29, BMI=27.5, BP=132, LDL=160, HDL=35, TG=230, DM=0, HTN=0, Current_Smoker=1, FH=0, FBS=0, Sex=1, Obesity=0, DLP=1),
    "13 Mujer obesidad + FBS": dict(Age=29, BMI=34.0, BP=132, LDL=145, HDL=38, TG=220, DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=1, Sex=0, Obesity=1, DLP=1),
    "14 Multiple moderado": dict(Age=30, BMI=31.0, BP=140, LDL=150, HDL=36, TG=240, DM=0, HTN=1, Current_Smoker=1, FH=1, FBS=1, Sex=1, Obesity=1, DLP=1),
    "15 Diabetes joven": dict(Age=30, BMI=30.0, BP=136, LDL=145, HDL=39, TG=210, DM=1, HTN=0, Current_Smoker=0, FH=0, FBS=1, Sex=1, Obesity=1, DLP=1),
}


rows = []
for name, payload in scenarios.items():
    response = client.post("/recommend", json=payload)
    response.raise_for_status()
    data = response.json()
    resultado = data["resultado"]
    rows.append(
        {
            "case": name,
            "prob": resultado["probabilidad"] * 100,
            "level": resultado["nivelPreventivo"],
            "cv": resultado["indices"]["cardiovascular"],
            "lip": resultado["indices"]["lipidico"],
            "met": resultado["indices"]["metabolico"],
            "recs": len(data["recomendaciones"]),
            "top1": data["recomendaciones"][0]["titulo"] if data["recomendaciones"] else "",
        }
    )

print("| Caso | Probabilidad | Nivel | IDX_CV | IDX_Lip | IDX_Met | Recs | Top recomendacion |")
print("|---|---:|---|---:|---:|---:|---:|---|")
for row in rows:
    print(
        f"| {row['case']} | {row['prob']:.2f}% | {row['level']} | "
        f"{row['cv']:.1f} | {row['lip']:.1f} | {row['met']:.1f} | {row['recs']} | {row['top1']} |"
    )

print("\nOrden por probabilidad:")
for row in sorted(rows, key=lambda r: r["prob"], reverse=True):
    print(f"{row['case']:28s} {row['prob']:6.2f}% {row['level']}")
