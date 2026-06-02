.PHONY: setup-backend setup-frontend dev-backend dev-frontend test lint format train

setup-backend:
	cd backend && python3 -m venv .venv && . .venv/bin/activate && pip install -e ".[dev,ml]"

setup-frontend:
	cd frontend && npm install

dev-backend:
	cd backend && . .venv/bin/activate && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

dev-frontend:
	cd frontend && npm run dev -- --host 0.0.0.0

test:
	cd backend && . .venv/bin/activate && pytest
	cd frontend && npm test -- --run

lint:
	cd backend && . .venv/bin/activate && ruff check app tests
	cd frontend && npm run lint

format:
	cd backend && . .venv/bin/activate && ruff format app tests
	cd frontend && npm run format

train:
	cd backend && . .venv/bin/activate && python ../ml/train.py --data ../ml/data/raw/heart.csv --out ../ml/artifacts/heartguard_ai_model.skops

