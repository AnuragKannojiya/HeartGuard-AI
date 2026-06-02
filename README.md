# HeartGuard AI

HeartGuard AI is an AI-powered healthcare web application for heart disease risk screening, heart-health education, prediction reports, history, and analytics.

Important: HeartGuard AI is not a diagnostic device and does not replace clinicians, emergency services, or professional medical judgment. Before using it with real patients or protected health information, complete clinical validation, privacy review, security hardening, and any required regulatory review.

## What Is Included

- FastAPI backend with authentication, prediction, chatbot, reports, history, analytics, and health endpoints.
- React + TypeScript frontend with a modern healthcare dashboard, assessment flow, report preview, history, analytics, and chat assistant.
- ML training pipeline for a structured heart disease dataset.
- Safe local fallback risk engine so the app can be demonstrated before a trained artifact exists.
- Docker Compose services for PostgreSQL and Redis.
- CI workflow, tests, docs, and deployment guidance.

## Project Structure

```text
backend/              FastAPI application
frontend/             React application
ml/                   Training scripts, data placeholders, model artifacts
docs/                 Architecture, compliance, and deployment notes
scripts/              Utility scripts
.github/workflows/    CI pipeline
```

## Local Development

1. Copy `.env.example` to `.env` and update secrets.
2. Install backend dependencies:

```bash
make setup-backend
```

3. Install frontend dependencies:

```bash
make setup-frontend
```

4. Start the backend:

```bash
make dev-backend
```

5. Start the frontend:

```bash
make dev-frontend
```

Backend API: `http://localhost:8000`

Frontend app: `http://localhost:5173`

API docs: `http://localhost:8000/docs`

## ML Workflow

Place a reviewed heart disease dataset at `ml/data/raw/heart.csv`, then run:

```bash
make train
```

The initial training script expects the common UCI-style feature set. Treat the included fallback predictor as a product demonstration aid, not a clinically validated model.

## Production Checklist

- Replace SQLite with PostgreSQL.
- Rotate `SECRET_KEY` and move secrets to a managed secret store.
- Add HTTPS, HSTS, WAF, rate limiting, and audit monitoring.
- Sign a BAA with any vendor processing PHI.
- Validate the model with representative clinical data.
- Document model card, intended use, contraindications, limitations, and drift monitoring.
- Run security, accessibility, and load testing before launch.

See `docs/` for architecture, safety, and deployment details.

## Suggested Build Order

Follow `docs/project-plan.md` for the recommended path from MVP to production hardening.
