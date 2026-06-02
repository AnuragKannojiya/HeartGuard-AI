from fastapi import APIRouter, HTTPException

from app.api.deps import CurrentUser, DbSession
from app.models.entities import PredictionResult
from app.schemas.prediction import PredictionCreate, PredictionRead, PredictionResponse
from app.services.predictor import HeartRiskPredictor, payload_to_features
from app.services.reporting import build_prediction_report

router = APIRouter()
predictor = HeartRiskPredictor()


@router.post("", response_model=PredictionResponse)
def create_prediction(
    payload: PredictionCreate,
    db: DbSession,
    current_user: CurrentUser,
) -> PredictionResponse:
    prediction = predictor.predict(payload)
    report_html = build_prediction_report(payload, prediction)
    prediction.report_html = report_html

    record = PredictionResult(
        user_id=current_user.id,
        model_version=prediction.model_version,
        input_features=payload_to_features(payload),
        risk_probability=prediction.risk_probability,
        risk_category=prediction.risk_category,
        explanation=[item.model_dump() for item in prediction.explanation],
        report_html=report_html,
    )
    db.add(record)
    db.commit()
    return prediction


@router.get("", response_model=list[PredictionRead])
def list_predictions(
    db: DbSession,
    current_user: CurrentUser,
) -> list[PredictionResult]:
    return (
        db.query(PredictionResult)
        .filter(PredictionResult.user_id == current_user.id)
        .order_by(PredictionResult.created_at.desc())
        .limit(100)
        .all()
    )


@router.get("/{prediction_id}", response_model=PredictionRead)
def get_prediction(
    prediction_id: int,
    db: DbSession,
    current_user: CurrentUser,
) -> PredictionResult:
    prediction = (
        db.query(PredictionResult)
        .filter(PredictionResult.id == prediction_id, PredictionResult.user_id == current_user.id)
        .first()
    )
    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")
    return prediction
