# globaly-app

Small FastAPI service for the DevOps assessment.

## Run locally

    python3 -m venv .venv && . .venv/bin/activate
    pip install -r requirements-dev.txt
    python -m pytest
    uvicorn app.main:app --port 8000

## Run with Docker

    docker build -t globaly-app .
    docker run --rm -p 8000:8000 -e APP_ENV=local globaly-app

Endpoints: `/`, `/health`, `/metrics/`
