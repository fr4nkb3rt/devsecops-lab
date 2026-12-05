from flask import Flask, request
import subprocess

app = Flask(__name__)

@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    # VULNERABILE: l'input dell'utente finisce in una shell
    out = subprocess.run("ping -c 1 " + host, shell=True, capture_output=True, text=True)
    return out.stdout

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
