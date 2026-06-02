from pydantic import BaseModel


class AnalyticsSummary(BaseModel):
    total_predictions: int
    low_risk: int
    elevated_risk: int
    high_risk: int
    average_probability: float

