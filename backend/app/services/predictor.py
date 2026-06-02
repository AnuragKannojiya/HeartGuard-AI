from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.core.config import settings
from app.schemas.prediction import FeatureContribution, PredictionCreate, PredictionResponse

MODEL_VERSION = "clinical-fallback-0.1.0"


@dataclass(frozen=True)
class FactorRule:
    feature: str
    label: str
    impact: float
    direction: str
    explanation: str


def _sigmoid(value: float) -> float:
    return 1 / (1 + math.exp(-value))


def _risk_category(probability: float) -> str:
    if probability < 0.25:
        return "low"
    if probability < 0.55:
        return "elevated"
    return "high"


def _add(condition: bool, rules: list[FactorRule], rule: FactorRule) -> None:
    if condition:
        rules.append(rule)


class HeartRiskPredictor:
    """Deterministic fallback predictor used until a validated artifact is deployed."""

    model_version = MODEL_VERSION

    def __init__(self) -> None:
        self.artifact_model = self._load_artifact()

    def predict(self, payload: PredictionCreate) -> PredictionResponse:
        response = self._fallback_predict(payload)
        if self.artifact_model is None:
            return response

        try:
            probability = self._predict_with_artifact(payload)
            response.risk_probability = probability
            response.risk_category = _risk_category(probability)
            response.model_version = Path(settings.model_artifact_path).stem
            return response
        except Exception:
            return response

    def _fallback_predict(self, payload: PredictionCreate) -> PredictionResponse:
        score = -3.0
        rules: list[FactorRule] = []

        age_points = max(payload.age - 45, 0) * 0.035
        score += age_points
        _add(
            age_points > 0,
            rules,
            FactorRule(
                "age",
                "Age",
                round(age_points, 3),
                "increases",
                "Risk tends to rise with age, especially when other factors are present.",
            ),
        )

        sex_points = 0.35 if payload.sex == "male" else 0.0
        score += sex_points
        _add(
            sex_points > 0,
            rules,
            FactorRule(
                "sex",
                "Sex",
                sex_points,
                "increases",
                "The source datasets often show higher observed risk in male patients.",
            ),
        )

        chest_pain_weights = {
            "typical": 0.4,
            "atypical": 0.15,
            "non_anginal": 0.05,
            "asymptomatic": 0.75,
        }
        chest_points = chest_pain_weights[payload.chest_pain_type]
        score += chest_points
        _add(
            chest_points >= 0.4,
            rules,
            FactorRule(
                "chest_pain_type",
                "Chest pain pattern",
                chest_points,
                "increases",
                "Some chest pain patterns in the dataset correlate with higher observed risk.",
            ),
        )

        bp_points = max(payload.resting_bp - 120, 0) * 0.012
        score += bp_points
        _add(
            bp_points > 0,
            rules,
            FactorRule(
                "resting_bp",
                "Resting blood pressure",
                round(bp_points, 3),
                "increases",
                "Higher resting blood pressure can add cardiovascular strain.",
            ),
        )

        cholesterol_points = max(payload.cholesterol - 200, 0) * 0.004
        score += cholesterol_points
        _add(
            cholesterol_points > 0,
            rules,
            FactorRule(
                "cholesterol",
                "Cholesterol",
                round(cholesterol_points, 3),
                "increases",
                "Higher cholesterol may be associated with plaque buildup and vascular risk.",
            ),
        )

        sugar_points = 0.25 if payload.fasting_blood_sugar else 0.0
        score += sugar_points
        _add(
            sugar_points > 0,
            rules,
            FactorRule(
                "fasting_blood_sugar",
                "Fasting blood sugar",
                sugar_points,
                "increases",
                "Elevated fasting blood sugar can travel with broader metabolic risk.",
            ),
        )

        ecg_points = 0.25 if payload.resting_ecg != "normal" else -0.1
        score += ecg_points
        _add(
            payload.resting_ecg != "normal",
            rules,
            FactorRule(
                "resting_ecg",
                "Resting ECG",
                ecg_points,
                "increases",
                "A non-normal resting ECG finding can contribute to risk assessment.",
            ),
        )

        heart_rate_protection = -0.35 if payload.max_heart_rate >= 160 else 0.2
        score += heart_rate_protection
        rules.append(
            FactorRule(
                "max_heart_rate",
                "Maximum heart rate",
                abs(heart_rate_protection),
                "decreases" if heart_rate_protection < 0 else "increases",
                "Higher achieved maximum heart rate can be a favorable exercise-test signal.",
            )
        )

        angina_points = 0.65 if payload.exercise_angina else 0.0
        score += angina_points
        _add(
            payload.exercise_angina,
            rules,
            FactorRule(
                "exercise_angina",
                "Exercise angina",
                angina_points,
                "increases",
                "Chest discomfort during exertion is an important clinical signal.",
            ),
        )

        oldpeak_points = payload.oldpeak * 0.28
        score += oldpeak_points
        _add(
            oldpeak_points > 0,
            rules,
            FactorRule(
                "oldpeak",
                "ST depression",
                round(oldpeak_points, 3),
                "increases",
                "ST depression during exercise can contribute to higher risk estimates.",
            ),
        )

        slope_weights = {"upsloping": -0.2, "flat": 0.25, "downsloping": 0.45}
        slope_points = slope_weights[payload.st_slope]
        score += slope_points
        rules.append(
            FactorRule(
                "st_slope",
                "ST slope",
                abs(slope_points),
                "decreases" if slope_points < 0 else "increases",
                "The slope pattern helps interpret exercise-test response.",
            )
        )

        vessel_points = payload.major_vessels * 0.35
        score += vessel_points
        _add(
            vessel_points > 0,
            rules,
            FactorRule(
                "major_vessels",
                "Major vessels",
                round(vessel_points, 3),
                "increases",
                "More affected major vessels can raise the risk estimate.",
            ),
        )

        thal_weights = {"normal": -0.15, "fixed_defect": 0.35, "reversible_defect": 0.55}
        thal_points = thal_weights[payload.thalassemia]
        score += thal_points
        rules.append(
            FactorRule(
                "thalassemia",
                "Thalassemia result",
                abs(thal_points),
                "decreases" if thal_points < 0 else "increases",
                "This test result is one part of the structured risk model.",
            )
        )

        probability = round(_sigmoid(score), 4)
        explanation = sorted(rules, key=lambda item: item.impact, reverse=True)[:6]
        return PredictionResponse(
            risk_probability=probability,
            risk_category=_risk_category(probability),
            model_version=self.model_version,
            explanation=[FeatureContribution(**rule.__dict__) for rule in explanation],
            report_html="",
        )

    def _load_artifact(self) -> Any:
        if not settings.model_artifact_path:
            return None

        artifact_path = Path(settings.model_artifact_path)
        if not artifact_path.exists():
            return None

        try:
            if artifact_path.suffix == ".skops":
                import skops.io as sio

                return sio.load(artifact_path, trusted=True)

            import joblib

            return joblib.load(artifact_path)
        except Exception:
            return None

    def _predict_with_artifact(self, payload: PredictionCreate) -> float:
        import pandas as pd

        frame = pd.DataFrame(
            [
                {
                    "age": payload.age,
                    "sex": 1 if payload.sex == "male" else 0,
                    "cp": {
                        "typical": 0,
                        "atypical": 1,
                        "non_anginal": 2,
                        "asymptomatic": 3,
                    }[payload.chest_pain_type],
                    "trestbps": payload.resting_bp,
                    "chol": payload.cholesterol,
                    "fbs": int(payload.fasting_blood_sugar),
                    "restecg": {
                        "normal": 0,
                        "st_t_abnormality": 1,
                        "left_ventricular_hypertrophy": 2,
                    }[payload.resting_ecg],
                    "thalach": payload.max_heart_rate,
                    "exang": int(payload.exercise_angina),
                    "oldpeak": payload.oldpeak,
                    "slope": {"upsloping": 0, "flat": 1, "downsloping": 2}[payload.st_slope],
                    "ca": payload.major_vessels,
                    "thal": {
                        "normal": 1,
                        "fixed_defect": 2,
                        "reversible_defect": 3,
                    }[payload.thalassemia],
                }
            ]
        )
        probability = float(self.artifact_model.predict_proba(frame)[0][1])
        return round(probability, 4)


def payload_to_features(payload: PredictionCreate) -> dict[str, Any]:
    return payload.model_dump()
