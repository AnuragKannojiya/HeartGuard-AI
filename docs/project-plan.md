# HeartGuard AI Step-By-Step Build Plan

## Phase 1: Product And Safety Scope

Define intended users, supported geographies, data retention, disclaimers, emergency escalation language, and whether protected health information will be processed.

Deliverables:

- Intended-use statement.
- Safety and refusal rules.
- Privacy posture.
- MVP feature list.

## Phase 2: Local Application

Run the frontend and backend locally with SQLite. Use demo mode until authentication and API connectivity are ready.

Deliverables:

- Working assessment form.
- Prediction result view.
- Report preview and download.
- Local chat fallback.

## Phase 3: Backend Persistence

Enable account creation, login, prediction history, chat sessions, and analytics using the FastAPI API.

Deliverables:

- PostgreSQL database.
- Authenticated API calls.
- Stored prediction history.
- Stored chat messages.

## Phase 4: ML Training

Train baseline models from a reviewed dataset. Track metrics and keep the selected model artifact versioned.

Deliverables:

- Training dataset documentation.
- Metrics JSON.
- Versioned model artifact.
- Model card draft.

## Phase 5: AI Chatbot

Connect the guarded chatbot service to an approved model provider. Do not process PHI without a signed BAA and data review.

Deliverables:

- Production prompt.
- Emergency symptom handling.
- Chat audit events.
- Abuse and rate-limit controls.

## Phase 6: Reports And Analytics

Add PDF export, clinician-friendly report summaries, dashboard filters, and admin-level aggregate analytics.

Deliverables:

- PDF reports.
- Report templates.
- Analytics charts.
- Export controls.

## Phase 7: Production Hardening

Move secrets to a secret manager, enforce HTTPS, run migrations, add backups, and enable monitoring.

Deliverables:

- Staging environment.
- Production deployment pipeline.
- Monitoring dashboard.
- Incident playbook.

## Phase 8: Clinical Validation

Validate the model against representative data, run subgroup analysis, document limitations, and establish post-launch monitoring.

Deliverables:

- Validation report.
- Model card.
- Risk-management file.
- Drift monitoring plan.

