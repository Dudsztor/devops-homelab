# devops-homelab

Small Python API (Flask + Redis) used as a DevOps learning project. It covers Git, Python testing, Docker, Docker Compose and, next, Azure DevOps pipelines and Azure deployment.

## Endpoints

| Method | Path       | Description                                              |
|--------|------------|----------------------------------------------------------|
| GET    | `/health`  | Liveness check, returns `{"status": "ok"}`               |
| GET    | `/version` | Returns `APP_VERSION` env variable (default `dev`) and service name |
| GET    | `/visits`  | Increments a counter stored in Redis, returns `{"visits": N}`. Returns `503` if Redis is unavailable |

## Configuration

| Variable      | Default     | Purpose                              |
|---------------|-------------|--------------------------------------|
| `APP_VERSION` | `dev`       | Version reported by `/version`       |
| `REDIS_HOST`  | `localhost` | Redis host (`redis` inside Compose)  |
| `REDIS_PORT`  | `6379`      | Redis port                           |

## Run locally (without Docker)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Note: `/visits` needs a Redis instance reachable at `REDIS_HOST`. Without it the endpoint returns `503`.

## Run with Docker Compose

```bash
docker compose up -d --build
docker compose ps
curl localhost:8000/health
curl localhost:8000/visits
docker compose down
```

Compose starts two services:
- `app` – built from the `Dockerfile`, runs `gunicorn` as a non-root user, port `8000`.
- `redis` – `redis:7-alpine` image with a `PING` healthcheck. `app` waits until Redis is healthy.

## Build the image only

```bash
docker build -t devops-homelab:0.1.0 .
docker run -d --name homelab -p 8000:8000 -e APP_VERSION=0.1.0 devops-homelab:0.1.0
```

## Test

```bash
python -m pytest -v
```

Run from the project root. Tests replace the Redis client with a fake object, so they do not need a running Redis.

## Scripts

`scripts/count_logs.py` reads log lines from stdin and counts heartbeat and error entries:

```bash
ssh vm1 'journalctl -u heartbeat --no-pager' | python3 scripts/count_logs.py
```
