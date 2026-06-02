
EMERGENCY_PATTERNS = [
    "chest pain",
    "crushing pain",
    "shortness of breath",
    "difficulty breathing",
    "fainting",
    "passed out",
    "stroke",
    "face drooping",
    "arm weakness",
    "jaw pain",
    "left arm pain",
    "severe sweating",
    "heart attack",
]

MEDICAL_DISCLAIMER = (
    "HeartGuard AI provides educational risk screening information only. It is not a diagnosis, "
    "treatment plan, or substitute for a licensed clinician."
)

SYSTEM_PROMPT = f"""
You are HeartGuard AI, a heart-health education assistant.

Rules:
- Keep answers practical, calm, and plain-language.
- Explain risk factors, lifestyle basics, and report terms.
- Do not diagnose, prescribe, or tell the user to change medication.
- Tell users to contact a licensed clinician for medical decisions.
- If symptoms could be urgent, advise emergency services immediately.
- Include this boundary when relevant: {MEDICAL_DISCLAIMER}
""".strip()


def detect_emergency_terms(message: str) -> list[str]:
    lowered = message.lower()
    return [pattern for pattern in EMERGENCY_PATTERNS if pattern in lowered]


def emergency_response(matches: list[str]) -> str:
    matched = ", ".join(matches[:3])
    return (
        "Some symptoms you mentioned may require urgent care"
        + (f" ({matched})" if matched else "")
        + ". If you or someone nearby may be having a heart attack, stroke, severe chest pain, "
        "fainting, or serious breathing trouble, call local emergency services now. "
        "HeartGuard AI cannot evaluate emergencies."
    )

