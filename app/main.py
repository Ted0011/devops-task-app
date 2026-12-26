import logging
import os
import sys
import time

from fastapi import FastAPI, Request
from prometheus_client import Counter, Histogram, make_asgi_app

APP_ENV = os.getenv("APP_ENV", "local")
LOG_FILE = os.getenv("LOG_FILE", "logs/app.log")

# Log to stdout and to a file so Alloy can collect both
os.makedirs(os.path.dirname(LOG_FILE) or ".", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler(LOG_FILE)],
)
log = logging.getLogger("app")

REQUESTS = Counter("http_requests_total", "HTTP requests", ["method", "path", "status"])
LATENCY = Histogram("http_request_duration_seconds", "Request duration", ["path"])

app = FastAPI(title="devops-task-app")
app.mount("/metrics", make_asgi_app())


@app.middleware("http")
async def observe(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    elapsed = time.perf_counter() - start
    route = request.scope.get("route")
    # Use the route template so unknown URLs do not create endless label values
    path = getattr(route, "path", "other")
    REQUESTS.labels(request.method, path, str(response.status_code)).inc()
    LATENCY.labels(path).observe(elapsed)
    log.info("%s %s %s %.4fs", request.method, request.url.path, response.status_code, elapsed)
    return response


@app.get("/")
def index():
    return {"app": "devops-task-app", "environment": APP_ENV}


@app.get("/health")
def health():
    return {"status": "ok"}
