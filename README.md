# devops-task-app

FastAPI service with a GitHub Actions pipeline that deploys through GitOps.

- Infrastructure: https://github.com/Ted0011/devops-task-infra
- GitOps: https://github.com/Ted0011/devops-task-gitops

## Endpoints
`/`, `/health`, `/metrics/`. Logs go to stdout and to `LOG_FILE`.

## Run locally

    python3 -m venv .venv && . .venv/bin/activate
    pip install -r requirements-dev.txt
    python -m pytest
    uvicorn app.main:app --port 8000

## Docker

    docker build -t devops-task-app .
    docker run --rm -p 8000:8000 devops-task-app

## CI/CD (.github/workflows/ci-cd.yml)

| Branch | GitHub Environment |
|---|---|
| `develop`, `staging` | staging |
| `main`, `prod` | production |

The pipeline runs tests, pushes the image to Docker Hub tagged with the short commit SHA, and updates the tag in the GitOps repository.

Each environment needs:

| Name | Type |
|---|---|
| `DOCKERHUB_USERNAME` | variable |
| `DOCKERHUB_TOKEN` | secret |
| `GITOPS_TOKEN` | secret (Contents: read and write on the GitOps repo) |
