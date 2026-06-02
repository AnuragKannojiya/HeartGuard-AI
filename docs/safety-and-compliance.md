# Safety And Compliance Notes

## Required Medical Boundary

HeartGuard AI should use language such as "risk screening" or "risk estimate." Avoid "diagnosis," "clearance," "treatment plan," or any phrasing that implies the app has made a clinical decision.

## Chatbot Guardrails

- Explain risk factors and reports in plain language.
- Encourage users to talk to a licensed clinician for medical decisions.
- Route chest pain, severe shortness of breath, fainting, stroke-like symptoms, or suspected heart attack symptoms to emergency care.
- Do not prescribe medication, change medication, or suggest delaying care.
- Do not claim that a low score means the user is safe.

## Privacy

If HeartGuard AI handles protected health information in the United States, use HIPAA-eligible infrastructure and sign Business Associate Agreements with vendors that process PHI. Do not send PHI to any model provider without an appropriate agreement and data-processing review.

## Security Controls

- TLS everywhere.
- Strong password hashing.
- JWT expiration and rotation strategy.
- Row-level access checks.
- Rate limiting.
- Audit logs.
- Encrypted backups.
- Centralized logging without sensitive payloads.
- Vulnerability scanning in CI.

## Clinical Validation

The sample pipeline is for engineering development. A production medical product needs representative data, expert review, model calibration, subgroup performance analysis, and prospective monitoring.

