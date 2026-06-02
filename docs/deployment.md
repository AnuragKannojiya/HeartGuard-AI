# Deployment Guide

## Recommended Environments

- Development: SQLite, local frontend dev server, optional local PostgreSQL.
- Staging: PostgreSQL, Redis, managed secrets, production-like logging.
- Production: managed database, managed cache, HTTPS, backups, monitoring, alerts, and strict access control.

## Backend

Deploy the FastAPI app behind a reverse proxy or a managed container service.

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

For production, run multiple workers through a process manager such as Gunicorn with Uvicorn workers.

## Frontend

Build the React app:

```bash
npm run build
```

Serve `frontend/dist` from a static host or CDN. Set `VITE_API_BASE_URL` to the production API URL at build time.

## Database

Use PostgreSQL in production. Keep migrations in source control and run them as part of deployment.

## Secrets

Never store production secrets in `.env` files committed to source control. Use the cloud provider's secret manager.

## Monitoring

Track:

- API latency and error rates.
- Prediction volume and model version usage.
- Chatbot refusal and emergency escalation counts.
- Model drift and data validation failures.
- Authentication failures and rate-limit events.

