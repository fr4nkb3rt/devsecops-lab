from flask import Flask, request
import re
import subprocess

app = Flask(__name__)

@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    # 1. Validazione: solo lettere, numeri, punti e trattini (un nome host valido)
    if not re.fullmatch(r"[A-Za-z0-9.-]{1,253}", host):
        return "host non valido", 400
    # 2. Niente shell: il comando è una lista, e host è sempre UN solo argomento
    out = subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True)
    return out.stdout

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
