import os

import redis
from flask import Flask, jsonify

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True,
    socket_timeout=2,
)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/version")
def version():
    return jsonify(version=os.getenv("APP_VERSION", "dev"), name="devops-homelab")


@app.get("/visits")
def visits():
    try:
        count = redis_client.incr("visits")
    except redis.RedisError:
        return jsonify(error="redis unavailable"), 503
    return jsonify(visits=count)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
