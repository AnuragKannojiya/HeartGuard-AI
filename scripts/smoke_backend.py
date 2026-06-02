from app.schemas.prediction import PredictionCreate
from app.services.predictor import HeartRiskPredictor


payload = PredictionCreate(
    age=54,
    sex="male",
    chest_pain_type="atypical",
    resting_bp=138,
    cholesterol=242,
    fasting_blood_sugar=False,
    resting_ecg="normal",
    max_heart_rate=151,
    exercise_angina=False,
    oldpeak=1.2,
    st_slope="upsloping",
    major_vessels=1,
    thalassemia="normal",
)

result = HeartRiskPredictor().predict(payload)
print(
    {
        "probability": result.risk_probability,
        "category": result.risk_category,
        "model_version": result.model_version,
    }
)
