# app/schemas.py - Esquemas Pydantic para la API

from pydantic import BaseModel, Field, field_validator, model_validator
from typing import List, Dict, Optional
from datetime import datetime


class UserData(BaseModel):
    """Datos de entrada del usuario para prediccion."""
    # Variables numericas
    Age: int = Field(..., ge=18, le=100, description="Edad en anos")
    BMI: Optional[float] = Field(None, ge=10.0, le=60.0, description="IMC kg/m2")
    WeightKg: Optional[float] = Field(None, ge=30.0, le=250.0, description="Peso en kg")
    HeightCm: Optional[float] = Field(None, ge=120.0, le=230.0, description="Altura en cm")
    WaistCm: Optional[float] = Field(None, ge=40.0, le=200.0, description="Cintura en cm")
    BP: float = Field(..., ge=60, le=250, description="Presion arterial sistolica mmHg")
    LDL: float = Field(..., ge=20, le=300, description="Colesterol LDL mg/dL")
    HDL: float = Field(..., ge=10, le=150, description="Colesterol HDL mg/dL")
    TG: float = Field(..., ge=30, le=600, description="Trigliceridos mg/dL")

    # Variables binarias directas
    DM: int = Field(..., ge=0, le=1, description="Diabetes: 0=No, 1=Si")
    HTN: int = Field(..., ge=0, le=1, description="Hipertension: 0=No, 1=Si")
    Current_Smoker: int = Field(..., ge=0, le=1, description="Fumador actual: 0=No, 1=Si")
    FH: int = Field(..., ge=0, le=1, description="Antecedente familiar coronario: 0=No, 1=Si")
    FBS: int = Field(..., ge=0, le=1, description="Glucosa en ayunas elevada: 0=No, 1=Si")

    # Variables que se convierten a one-hot para el modelo
    Sex: int = Field(..., ge=0, le=1, description="Sexo: 0=Femenino, 1=Masculino")
    Obesity: Optional[int] = Field(None, ge=0, le=1, description="Obesidad: 0=No, 1=Si")
    DLP: int = Field(..., ge=0, le=1, description="Dislipidemia: 0=No, 1=Si")

    @field_validator('BMI')
    @classmethod
    def validar_imc(cls, v):
        if v is None:
            return v
        return round(v, 2)

    @model_validator(mode="after")
    def calcular_antropometria(self):
        """Calcula IMC/obesidad cuando llegan peso, altura y/o cintura."""
        if self.BMI is None:
            if self.WeightKg is None or self.HeightCm is None:
                raise ValueError("Debe enviar BMI o WeightKg + HeightCm")
            altura_m = self.HeightCm / 100
            self.BMI = round(self.WeightKg / (altura_m ** 2), 2)

        ica = None
        if self.WaistCm is not None and self.HeightCm is not None:
            ica = self.WaistCm / self.HeightCm

        obesidad_por_imc = self.BMI >= 30
        obesidad_por_ica = ica is not None and ica >= 0.60
        sobrepeso_con_ica = ica is not None and self.BMI >= 25 and ica >= 0.50

        if self.Obesity is None or self.WaistCm is not None:
            self.Obesity = int(obesidad_por_imc or obesidad_por_ica or sobrepeso_con_ica)

        return self


class IndicesClinicos(BaseModel):
    """Indices clinicos calculados."""
    cardiovascular: float
    lipidico: float
    metabolico: float


class Recomendacion(BaseModel):
    """Estructura de una recomendacion preventiva."""
    id: str
    titulo: str
    accion: str
    justificacion: str
    variable: str
    dominio: str
    nivelPreventivo: str
    tipoIntervencion: str
    modificabilidad: str
    scorePrioridad: float
    referenciaId: str
    valorPaciente: float
    impactoExplicativo: float
    porcentajeExplicativo: float


class SemanaPlan(BaseModel):
    """Una semana del plan."""
    semana: int
    descripcion: str
    recomendacionIds: List[str]


class DominioResumen(BaseModel):
    """Resumen de un dominio de riesgo."""
    nivelPreventivo: str
    score: float


class ScoringInfo(BaseModel):
    """Informacion de la formula de scoring."""
    formula: str
    weights: Dict[str, float]


class MetadataResponse(BaseModel):
    """Metadata del modelo."""
    modelVersion: str
    threshold: float
    explainer: str
    generatedAt: str


class ResultadoPreventivo(BaseModel):
    """Resultado del analisis preventivo."""
    probabilidad: float
    nivelPreventivo: str
    indices: IndicesClinicos


class RecommendResponse(BaseModel):
    """Respuesta completa del endpoint /recommend."""
    metadata: MetadataResponse
    resultado: ResultadoPreventivo
    scoring: ScoringInfo
    recomendaciones: List[Recomendacion]
    plan_semanal: List[SemanaPlan]
    dominios_resumen: Dict[str, DominioResumen]
