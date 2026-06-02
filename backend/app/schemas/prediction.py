from typing import Any, Literal

from pydantic import BaseModel, Field

Sex = Literal["male", "female"]
ChestPainType = Literal["typical", "atypical", "non_anginal", "asymptomatic"]
RestingEcg = Literal["normal", "st_t_abnormality", "left_ventricular_hypertrophy"]
Slope = Literal["upsloping", "flat", "downsloping"]
Thalassemia = Literal["normal", "fixed_defect", "reversible_defect"]
RiskCategory = Literal["low", "elevated", "high"]


class PredictionCreate(BaseModel):
    age: int = Field(..., ge=18, le=100)
    sex: Sex
    chest_pain_type: ChestPainType
    resting_bp: int = Field(..., ge=80, le=240)
    cholesterol: int = Field(..., ge=100, le=700)
    fasting_blood_sugar: bool
    resting_ecg: RestingEcg
    max_heart_rate: int = Field(..., ge=60, le=230)
    exercise_angina: bool
    oldpeak: float = Field(..., ge=0, le=10)
    st_slope: Slope
    major_vessels: int = Field(..., ge=0, le=4)
    thalassemia: Thalassemia


class FeatureContribution(BaseModel):
    feature: str
    label: str
    impact: float
    direction: Literal["increases", "decreases"]
    explanation: str


class PredictionRead(BaseModel):
    id: int
    model_version: str
    risk_probability: float
    risk_category: RiskCategory
    explanation: list[FeatureContribution]
    report_html: str
    created_at: Any

    model_config = {"from_attributes": True}


class PredictionResponse(BaseModel):
    risk_probability: float
    risk_category: RiskCategory
    model_version: str
    explanation: list[FeatureContribution]
    report_html: str

