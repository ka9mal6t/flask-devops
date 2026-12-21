from flask import Flask, jsonify
import socket

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify({"message": "Hello World"})


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/sum/<int:a>/<int:b>")
def calculate(a, b):
    return jsonify({"result": a + b})

@app.get("/pod")
def pod_info():
    hostname = socket.gethostname()

    print(f"Request received by: {hostname}", flush=True)

    return jsonify({
        "pod": hostname
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)