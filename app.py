import os
import random
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request
from config import CONFIG

app = Flask(__name__)
POSTS = []


@app.route("/")
def home():
    return render_template("index.html", app_name=CONFIG["app_name"])


@app.route("/api/health")
def health():
    return jsonify({
        "ok": True,
        "app": CONFIG["app_name"],
        "mode": "BOTH",
    })


@app.route("/api/signal")
def signal():
    pair = (request.args.get("pair") or "EUR/USD").strip().upper()
    tf = (request.args.get("tf") or "1M").strip().upper()
    direction = random.choice(["UP", "DOWN"])
    confidence = random.randint(75, 92)

    return jsonify({
        "ok": True,
        "pair": pair,
        "timeframe": tf,
        "direction": direction,
        "confidence": confidence,
        "time": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
    })


@app.route("/api/post", methods=["POST"])
def create_post():
    data = request.get_json(silent=True) or {}
    item = {
        "pair": (data.get("pair") or "EUR/USD").strip().upper(),
        "direction": (data.get("direction") or "UP").strip().upper(),
        "confidence": data.get("confidence", 80),
        "time": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
    }
    POSTS.insert(0, item)
    del POSTS[15:]
    return jsonify({"ok": True, "posts": POSTS})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
