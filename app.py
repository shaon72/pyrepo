from flask import Flask, request
from flask_cors import CORS
import subprocess
import os

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "OK"

@app.route("/run", methods=["POST"])
def run():
    file = request.files.get("file")
    path = "/tmp/code.py"
    file.save(path)

    result = subprocess.run(
        ["python", path],
        capture_output=True,
        text=True,
        timeout=3
    )

    return {
        "stdout": result.stdout,
        "stderr": result.stderr
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)