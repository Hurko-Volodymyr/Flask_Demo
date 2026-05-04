import os
import time
from flask import Flask, jsonify, render_template, request
from flask_caching import Cache

app = Flask(__name__)

# SimpleCache is enough for a demo and works on Render.
app.config["CACHE_TYPE"] = "SimpleCache"
app.config["CACHE_DEFAULT_TIMEOUT"] = 60
cache = Cache(app)


def _build_reply(user_message: str) -> str:
    """Imitate expensive bot processing."""
    time.sleep(2)
    return (
        f"Бот: отримав '{user_message}'. "
        "Це демонстрація того, що перший запит повільніший, "
        "а повторний віддається з кешу."
    )


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()

    if not message:
        return jsonify({"error": "Повідомлення не може бути порожнім."}), 400

    cache_key = f"chat_reply:{message.lower()}"
    started = time.perf_counter()

    cached_reply = cache.get(cache_key)
    if cached_reply is not None:
        duration = round(time.perf_counter() - started, 4)
        return jsonify(
            {
                "reply": cached_reply,
                "cached": True,
                "processing_seconds": duration,
            }
        )

    reply = _build_reply(message)
    cache.set(cache_key, reply)
    duration = round(time.perf_counter() - started, 4)

    return jsonify(
        {
            "reply": reply,
            "cached": False,
            "processing_seconds": duration,
        }
    )


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
