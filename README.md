# devops-homelab

Small Python API (Flask + Redis) used as a DevOps learning project. It covers Git, Python testing, Docker, Docker Compose, CI with Azure DevOps on a self-hosted agent, and publishing images to Azure Container Registry.

## Endpoints

| Method | Path       | Description                                                                                  |
|--------|------------|----------------------------------------------------------------------------------------------|
| GET    | `/health`  | Liveness check, returns `{"status": "ok"}`                                                   |
| GET    | `/version` | Returns `APP_VERSION` env variable (default `dev`) and service name                          |
| GET    | `/visits`  | Increments a counter stored in Redis, returns `{"visits": N}`. Returns `503` if Redis is down |

## Configuration

| Variable      | Default     | Purpose                             |
|---------------|-------------|-------------------------------------|
| `APP_VERSION` | `dev`       | Version reported by `/version`      |
| `REDIS_HOST`  | `localhost` | Redis host (`redis` inside Compose) |
| `REDIS_PORT`  | `6379`      | Redis port                          |

## Run locally (without Docker)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

`/visits` needs Redis reachable at `REDIS_HOST`. Without it the endpoint returns `503`.

## Run with Docker Compose

```bash
docker compose up -d --build
docker compose ps
curl localhost:8000/health
curl localhost:8000/visits
docker compose down
```

Compose starts two services:
- `app` – built from the `Dockerfile`, runs `gunicorn` as a non-root user on port `8000`.
- `redis` – `redis:7-alpine` with a `PING` healthcheck. `app` starts after Redis is healthy.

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

## CI/CD

The pipeline is defined in `azure-pipelines.yml` and runs in Azure DevOps on every push to `main`.

Pipeline: <LINK_DO_PIPELINE_AZURE_DEVOPS>

| Stage / step                         | What it does                                                           |
|--------------------------------------|------------------------------------------------------------------------|
| Install dependencies                 | Creates a venv and installs `requirements.txt`                         |
| Run tests                            | Runs `pytest` and writes JUnit results                                 |
| Publish test results                 | Shows results in the Tests tab, even when tests fail                   |
| Build image and smoke test           | Builds `devops-homelab:$(Build.BuildId)`, starts it, checks `/health`  |
| Cleanup smoke test container         | Removes the temporary container (runs always)                          |

The pipeline runs on a **self-hosted agent** installed on an Ubuntu Server VM (VirtualBox NAT). The agent runs as a systemd service and connects outbound to Azure DevOps, so no inbound ports are open. Docker is installed on the VM and the agent user belongs to the `docker` group.

### Azure Container Registry

The image built by the pipeline is pushed manually to Azure Container Registry (Basic SKU) as a delivery step:

```bash
az acr login -n <ACR_NAME>
docker tag devops-homelab:<BUILD_ID> <ACR_NAME>.azurecr.io/devops-homelab:<BUILD_ID>
docker push <ACR_NAME>.azurecr.io/devops-homelab:<BUILD_ID>
```

Automatic push and deployment to Azure Container Apps are planned but not automated yet. The push is manual on purpose, to avoid storage costs on every run.

## Scripts

`scripts/count_logs.py` reads log lines from stdin and counts heartbeat and error entries:

```bash
ssh vm1 'journalctl -u heartbeat --no-pager' | python3 scripts/count_logs.py
```
