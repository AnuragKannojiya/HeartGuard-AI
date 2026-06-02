from app.schemas.prediction import PredictionCreate
from app.services.predictor import HeartRiskPredictor


def test_predictor_returns_probability_and_explanation():
    payload = PredictionCreate(
        age=58,
        sex="male",
        chest_pain_type="asymptomatic",
        resting_bp=148,
        cholesterol=260,
        fasting_blood_sugar=True,
        resting_ecg="st_t_abnormality",
        max_heart_rate=132,
        exercise_angina=True,
        oldpeak=2.1,
        st_slope="flat",
        major_vessels=2,
        thalassemia="reversible_defect",
    )

    result = HeartRiskPredictor().predict(payload)

    assert 0 <= result.risk_probability <= 1
    assert result.risk_category in {"low", "elevated", "high"}
    assert result.explanation

