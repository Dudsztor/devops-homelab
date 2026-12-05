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

class FakeRedis:
    def __init__(self):
        self.n = 0

    def incr(self, key):
        self.n += 1
        return self.n


def test_visits_counts(monkeypatch):
    monkeypatch.setattr("app.redis_client", FakeRedis())
    client = app.test_client()
    assert client.get("/visits").get_json()["visits"] == 1
    assert client.get("/visits").get_json()["visits"] == 2
