from flask import Flask, jsonify, render_template_string
import redis
import os

app = Flask(__name__)

r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Compteur de visites</title>
    <style>
        body { font-family: monospace; background: #0f0f0f; color: #e0e0e0;
               display: flex; justify-content: center; align-items: center;
               height: 100vh; margin: 0; flex-direction: column; gap: 12px; }
        h1   { font-size: 1.2rem; color: #888; margin: 0; }
        .count { font-size: 5rem; font-weight: bold; color: #00d4aa; }
        small  { color: #555; }
    </style>
</head>
<body>
    <h1>Visites totales</h1>
    <div class="count">{{ count }}</div>
    <small>Flask + Redis + Nginx — Projet DevOps #1</small>
</body>
</html>
"""

@app.route("/")
def index():
    count = r.incr("visits")
    return render_template_string(HTML, count=count)

@app.route("/health")
def health():
    try:
        r.ping()
        return jsonify({"status": "ok", "redis": "connected"})
    except Exception as e:
        return jsonify({"status": "error", "redis": str(e)}), 500

@app.route("/reset")
def reset():
    r.set("visits", 0)
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)