from fastapi import APIRouter

from app.api.deps import CurrentUser, DbSession
from app.models.entities import PredictionResult
from app.schemas.analytics import AnalyticsSummary

router = APIRouter()


@router.get("/summary", response_model=AnalyticsSummary)
def summary(
    db: DbSession,
    current_user: CurrentUser,
) -> AnalyticsSummary:
    rows = (
        db.query(PredictionResult)
        .filter(PredictionResult.user_id == current_user.id)
        .all()
    )
    total = len(rows)
    if total == 0:
        return AnalyticsSummary(
            total_predictions=0,
            low_risk=0,
            elevated_risk=0,
            high_risk=0,
            average_probability=0,
        )

    return AnalyticsSummary(
        total_predictions=total,
        low_risk=sum(1 for row in rows if row.risk_category == "low"),
        elevated_risk=sum(1 for row in rows if row.risk_category == "elevated"),
        high_risk=sum(1 for row in rows if row.risk_category == "high"),
        average_probability=round(sum(row.risk_probability for row in rows) / total, 4),
    )
