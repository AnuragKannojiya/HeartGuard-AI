
from app.core.config import settings
from app.core.safety import SYSTEM_PROMPT, detect_emergency_terms, emergency_response


class HeartHealthChatbot:
    def __init__(self) -> None:
        self.model = settings.openai_model

    def respond(self, message: str, history: list[dict]) -> tuple[str, bool]:
        matches = detect_emergency_terms(message)
        if matches:
            return emergency_response(matches), True

        if not settings.openai_api_key:
            return self._local_response(message), False

        try:
            from openai import OpenAI

            client = OpenAI(api_key=settings.openai_api_key)
            response = client.responses.create(
                model=self.model,
                input=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *history[-8:],
                    {"role": "user", "content": message},
                ],
            )
            return response.output_text, False
        except Exception:
            return self._local_response(message), False

    @staticmethod
    def _local_response(message: str) -> str:
        lowered = message.lower()
        if "cholesterol" in lowered:
            return (
                "Cholesterol is one risk factor HeartGuard AI considers. In general, "
                "clinicians look at LDL, HDL, triglycerides, blood pressure, diabetes risk, "
                "smoking, age, and family history together. Discuss your numbers with a "
                "clinician before changing care."
            )
        if "blood pressure" in lowered or "bp" in lowered:
            return (
                "Blood pressure can influence cardiovascular risk. A clinician can help interpret "
                "your readings in context and decide whether lifestyle steps, monitoring, "
                "or treatment are appropriate."
            )
        if "report" in lowered or "risk" in lowered:
            return (
                "Your HeartGuard AI report is a screening estimate, not a diagnosis. "
                "The percentage reflects patterns from structured inputs and should be "
                "reviewed with a licensed clinician."
            )
        return (
            "I can help explain heart-health risk factors, HeartGuard AI report terms, "
            "and prevention basics. For personal medical decisions, please consult a "
            "licensed clinician."
        )
