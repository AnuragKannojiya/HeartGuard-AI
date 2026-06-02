from html import escape

from app.core.safety import MEDICAL_DISCLAIMER
from app.schemas.prediction import PredictionCreate, PredictionResponse


def build_prediction_report(payload: PredictionCreate, prediction: PredictionResponse) -> str:
    risk_percent = round(prediction.risk_probability * 100, 1)
    factors = "\n".join(
        f"<li><strong>{escape(item.label)}</strong>: {escape(item.explanation)}</li>"
        for item in prediction.explanation
    )

    return f"""
    <article class="heartguard-ai-report">
      <header>
        <h1>HeartGuard AI Risk Screening Report</h1>
        <p>{escape(MEDICAL_DISCLAIMER)}</p>
      </header>
      <section>
        <h2>Result</h2>
        <p><strong>Risk estimate:</strong> {risk_percent}%</p>
        <p><strong>Risk category:</strong> {escape(prediction.risk_category.title())}</p>
        <p><strong>Model version:</strong> {escape(prediction.model_version)}</p>
      </section>
      <section>
        <h2>Key contributing factors</h2>
        <ul>{factors}</ul>
      </section>
      <section>
        <h2>Submitted assessment summary</h2>
        <ul>
          <li>Age: {payload.age}</li>
          <li>Resting blood pressure: {payload.resting_bp}</li>
          <li>Cholesterol: {payload.cholesterol}</li>
          <li>Maximum heart rate: {payload.max_heart_rate}</li>
        </ul>
      </section>
      <footer>
        <p>Discuss this report with a licensed clinician before making health decisions.</p>
      </footer>
    </article>
    """.strip()

