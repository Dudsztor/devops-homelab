# devops-homelab

Small Python API (Flask) used as a DevOps learning project.

## Endpoints
- `GET /health` - liveness check
- `GET /version` - returns `APP_VERSION` env variable (default: `dev`) and service name

## Run locally
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Test
```bash
python -m pytest -v
```

## Problems & solutions
- Merge conflict on `/version` endpoint: resolved by keeping the feature change and updating tests to check specific keys instead of the whole JSON.
