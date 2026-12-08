import os
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

POSTED_SIGNALS = []


def get_env_summary() -> dict:
    keys_to_check = [
        "GROQ_AI_API_KEY",
        "GROQ_CONSOLE_ACTIVE_NEW",
        "GEMINI_AI_API_KEY",
        "MASTER_GEMINI_KEY_01",
        "OPENROUTER_API_KEY",
        "MASTER_OPENROUTER_KEY_10",
        "TWELVE_DATA_API_KEY",
        "TWELVE_DATA_ACTIVE_NEW",
        "ALPHA_VANTAGE_API_KEY",
        "FINNHUB_WEBHOOK_SECRET",
    ]
    configured = [k for k in keys_to_check if os.environ.get(k, "").strip()]
    return {
        "configuredCount": len(configured),
        "configuredKeys": configured,
    }


@app.route("/")
def terminal_home():
    return render_template("index.html")


@app.route("/api/status")
def api_status():
    env_info = get_env_summary()
    return jsonify({
        "ok": True,
        "terminal": "RA TRADING COMMUNITY",
        "mode": "PYTHON_FLASK_TERMINAL",
        "serverTimeUtc": datetime.now(timezone.utc).isoformat(),
        "env": env_info,
    })


@app.route("/api/broadcast-signal", methods=["POST"])
def api_broadcast_signal():
    data = request.get_json(silent=True) or {}
    symbol = str(data.get("symbol", "EUR/USD")).strip().upper()
    direction = str(data.get("direction", "CALL")).strip().upper()
    confidence = data.get("confidence", 75)
    entry_price = str(data.get("entryPrice", "0.00000")).strip()
    expiry = str(data.get("expiry", "1m")).strip()

    record = {
        "id": len(POSTED_SIGNALS) + 1,
        "symbol": symbol,
        "direction": direction,
        "confidence": confidence,
        "entryPrice": entry_price,
        "expiry": expiry,
        "postedAtUtc": datetime.now(timezone.utc).strftime("%H:%M:%S UTC"),
    }
    POSTED_SIGNALS.insert(0, record)
    POSTED_SIGNALS[:] = POSTED_SIGNALS[:25]

    return jsonify({
        "ok": True,
        "record": record,
        "history": POSTED_SIGNALS,
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
