# HeartGuard AI Architecture

## Product Boundary

HeartGuard AI is designed as a heart disease risk screening and education tool. It should not present outputs as a diagnosis, treatment instruction, or emergency triage decision.

## High-Level Architecture

```mermaid
flowchart LR
  User["Patient or clinician user"] --> Web["React web app"]
  Web --> API["FastAPI backend"]
  API --> DB["PostgreSQL"]
  API --> Model["ML inference service"]
  API --> Chat["Guarded AI chatbot service"]
  API --> Reports["Report generator"]
  API --> Audit["Audit logs"]
  Model --> Artifacts["Versioned model artifacts"]
```

## Backend Responsibilities

- Validate assessment input.
- Run versioned model inference.
- Store prediction input, risk score, explanation, and reports.
- Provide safe chatbot responses for heart-health education.
- Maintain user history and analytics.
- Record audit events for sensitive operations.

## Frontend Responsibilities

- Guide users through the assessment without clinical jargon overload.
- Present probability, risk category, and contributing factors clearly.
- Preserve a calm healthcare UI with strong accessibility and responsive behavior.
- Avoid diagnosis language and show medical safety boundaries at decision points.

## ML Responsibilities

- Keep data processing, training, evaluation, and artifact export reproducible.
- Track model version, feature schema, metrics, and decision thresholds.
- Prefer calibrated probabilities and explainable factors over opaque labels.
- Monitor drift, data quality, and performance after deployment.

## Data Stores

- `users`: account and role information.
- `prediction_results`: submitted features, model output, explanation, and report HTML.
- `chat_sessions` and `chat_messages`: chatbot conversation history.
- `model_versions`: deployed model metadata.
- `audit_logs`: security and safety events.

