import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/health")
def health():
	return jsonify(status="ok")

@app.get("/version")
def version():
	return jsonify(version=os.getenv("APP_VERSION", "dev"), name="devops-homelab")

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=8000)
