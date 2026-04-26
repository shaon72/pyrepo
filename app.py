from flask import Flask, request
import subprocess
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "OK"

@app.route("/run", methods=["POST"])
def run():
    code = request.json.get("code", "")

    with open("/tmp/code.py", "w") as f:
        f.write(code)

    result = subprocess.run(
        ["python", "/tmp/code.py"],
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