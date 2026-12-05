from app import app


def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_version_default(monkeypatch):
    monkeypatch.delenv("APP_VERSION", raising=False)
    client = app.test_client()
    data = client.get("/version").get_json()
    assert data["version"] == "dev"


def test_version_from_env(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "1.2.3")
    client = app.test_client()
    data = client.get("/version").get_json()
    assert data["version"] == "1.2.3"


def test_version_includes_name():
    client = app.test_client()
    data = client.get("/version").get_json()
    assert data["name"] == "devops-homelab"

