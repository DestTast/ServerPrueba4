from collections import Counter

from fastapi.testclient import TestClient
import main


client = TestClient(main.app)


def p(**kwargs):
    base = dict(
        Age=22, BMI=22.0, BP=115, LDL=95, HDL=55, TG=100,
        DM=0, HTN=0, Current_Smoker=0, FH=0, FBS=0,
        Sex=1, Obesity=0, DLP=0,
    )
    base.update(kwargs)
    return base


scenarios = {
    "01 mujer sana activa": p(Age=18, Sex=0, BMI=20.5, BP=106, LDL=82, HDL=70, TG=70),
    "02 hombre sano": p(Age=19, BMI=22.0, BP=112, LDL=88, HDL=58, TG=92),
    "03 mujer normal sueño irregular": p(Age=20, Sex=0, BMI=22.8, BP=116, LDL=100, HDL=52, TG=115),
    "04 sobrepeso leve": p(Age=21, BMI=26.2, BP=120, LDL=118, HDL=45, TG=140),
    "05 sobrepeso + TG": p(Age=22, BMI=27.8, BP=124, LDL=125, HDL=42, TG=178, Obesity=1, DLP=1),
    "06 fumador masculino": p(Age=22, BMI=23.5, BP=120, LDL=105, HDL=48, TG=130, Current_Smoker=1),
    "07 fumadora mujer": p(Age=23, Sex=0, BMI=22.0, BP=118, LDL=100, HDL=55, TG=110, Current_Smoker=1),
    "08 antecedente familiar": p(Age=23, BMI=23.8, BP=118, LDL=105, HDL=52, TG=115, FH=1),
    "09 presion limite": p(Age=24, BMI=24.8, BP=134, LDL=110, HDL=50, TG=145),
    "10 LDL alto aislado": p(Age=24, BMI=24.2, BP=116, LDL=160, HDL=52, TG=120, DLP=1),
    "11 HDL bajo": p(Age=25, BMI=24.5, BP=118, LDL=115, HDL=34, TG=140, DLP=1),
    "12 TG alto": p(Age=25, BMI=25.5, BP=122, LDL=120, HDL=42, TG=240, DLP=1),
    "13 dislipidemia mixta": p(Age=26, BMI=27.5, BP=126, LDL=155, HDL=36, TG=230, DLP=1),
    "14 obesidad grado I": p(Age=26, BMI=31.5, BP=128, LDL=132, HDL=40, TG=185, Obesity=1, DLP=1),
    "15 obesidad mujer": p(Age=26, Sex=0, BMI=32.0, BP=126, LDL=135, HDL=42, TG=190, Obesity=1, DLP=1),
    "16 glucosa elevada": p(Age=27, BMI=27.0, BP=124, LDL=120, HDL=44, TG=165, FBS=1, DLP=1),
    "17 prediabetes + obesidad": p(Age=27, BMI=33.0, BP=130, LDL=140, HDL=39, TG=210, FBS=1, Obesity=1, DLP=1),
    "18 diabetes joven": p(Age=28, BMI=30.0, BP=132, LDL=145, HDL=38, TG=220, DM=1, FBS=1, Obesity=1, DLP=1),
    "19 HTN diagnosticada": p(Age=28, BMI=27.5, BP=142, LDL=130, HDL=42, TG=160, HTN=1, DLP=1),
    "20 HTN + fumador": p(Age=28, BMI=27.0, BP=146, LDL=135, HDL=40, TG=175, HTN=1, Current_Smoker=1, DLP=1),
    "21 fumador + FH": p(Age=29, BMI=26.0, BP=130, LDL=135, HDL=42, TG=170, Current_Smoker=1, FH=1, DLP=1),
    "22 mujer con FBS + DLP": p(Age=29, Sex=0, BMI=29.0, BP=130, LDL=145, HDL=38, TG=210, FBS=1, DLP=1),
    "23 obesidad severa joven": p(Age=29, BMI=38.0, BP=138, LDL=165, HDL=32, TG=280, FBS=1, Obesity=1, DLP=1),
    "24 muy mal estilo vida": p(Age=30, BMI=34.0, BP=145, LDL=170, HDL=34, TG=290, HTN=1, Current_Smoker=1, FBS=1, Obesity=1, DLP=1),
    "25 DM + HTN": p(Age=30, BMI=31.0, BP=148, LDL=150, HDL=36, TG=230, DM=1, HTN=1, FBS=1, Obesity=1, DLP=1),
    "26 DM + fumador": p(Age=30, BMI=30.5, BP=136, LDL=150, HDL=38, TG=220, DM=1, Current_Smoker=1, FBS=1, Obesity=1, DLP=1),
    "27 multiple con FH": p(Age=30, BMI=32.0, BP=140, LDL=160, HDL=35, TG=260, Current_Smoker=1, FH=1, FBS=1, Obesity=1, DLP=1),
    "28 atleta con FH": p(Age=30, BMI=23.0, BP=116, LDL=95, HDL=68, TG=80, FH=1),
    "29 deportista masculino": p(Age=30, BMI=23.0, BP=115, LDL=80, HDL=72, TG=70),
    "30 combinacion extrema joven": p(Age=30, BMI=36.0, BP=155, LDL=180, HDL=30, TG=320, DM=1, HTN=1, Current_Smoker=1, FH=1, FBS=1, Obesity=1, DLP=1),
}


rows = []
for name, payload in scenarios.items():
    response = client.post("/recommend", json=payload)
    response.raise_for_status()
    data = response.json()
    res = data["resultado"]
    top_titles = [r["titulo"] for r in data["recomendaciones"][:3]]
    rows.append({
        "case": name,
        "prob": res["probabilidad"] * 100,
        "level": res["nivelPreventivo"],
        "level_model": res.get("nivelModelo"),
        "cv": res["indices"]["cardiovascular"],
        "lip": res["indices"]["lipidico"],
        "met": res["indices"]["metabolico"],
        "recs": len(data["recomendaciones"]),
        "top": " / ".join(top_titles),
    })

print("| # | Caso | Prob. | Nivel final | Modelo | CV | Lip | Met | Recs | Top 3 |")
print("|---:|---|---:|---|---|---:|---:|---:|---:|---|")
for i, row in enumerate(rows, start=1):
    print(
        f"| {i} | {row['case']} | {row['prob']:.2f}% | {row['level']} | "
        f"{row['level_model']} | {row['cv']:.1f} | {row['lip']:.1f} | "
        f"{row['met']:.1f} | {row['recs']} | {row['top']} |"
    )

print("\n## Orden por probabilidad")
for row in sorted(rows, key=lambda r: r["prob"], reverse=True):
    print(f"{row['case']:30s} {row['prob']:6.2f}% {row['level']}")

print("\n## Distribucion de niveles finales")
for level, count in Counter(r["level"] for r in rows).items():
    print(level, count)

print("\n## Distribucion de recomendaciones")
for count, n in sorted(Counter(r["recs"] for r in rows).items()):
    print(count, n)
