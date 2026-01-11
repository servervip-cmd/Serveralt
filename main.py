from flask import Flask, request, jsonify
import os
import time

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "service": "SideStore Pairing Helper",
        "status": "running",
        "timestamp": int(time.time())
    })

# health check (Render ใช้)
@app.route("/health", methods=["GET"])
def health():
    return "OK", 200

# endpoint สำหรับ SideStore เรียก
@app.route("/pair", methods=["POST"])
def pair():
    try:
        data = request.get_json(force=True)
    except Exception:
        data = None

    return jsonify({
        "success": True,
        "message": "Pairing helper reached successfully",
        "received": data
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=port)