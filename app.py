from flask import Flask, jsonify, render_template_string
import os
import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>TestProject</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 80px auto; padding: 0 20px; }
        h1 { color: #333; }
        .card { background: #f5f5f5; border-radius: 8px; padding: 20px; margin-top: 20px; }
        .badge { display: inline-block; background: #4caf50; color: white; padding: 4px 10px; border-radius: 4px; font-size: 0.85em; }
    </style>
</head>
<body>
    <h1>TestProject <span class="badge">running</span></h1>
    <div class="card">
        <p><strong>Time:</strong> {{ time }}</p>
        <p><strong>Env:</strong> {{ env }}</p>
        <p><strong>Hostname:</strong> {{ host }}</p>
    </div>
    <div class="card">
        <h3>API</h3>
        <p><a href="/api/status">/api/status</a> — JSON status</p>
        <p><a href="/api/ping">/api/ping</a> — pong</p>
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML,
        time=datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        env=os.getenv("APP_ENV", "development"),
        host=os.uname().nodename,
    )

@app.route("/api/status")
def status():
    return jsonify(status="ok", env=os.getenv("APP_ENV", "development"), time=str(datetime.datetime.utcnow()))

@app.route("/api/ping")
def ping():
    return jsonify(message="pong")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=os.getenv("APP_ENV") != "production")
