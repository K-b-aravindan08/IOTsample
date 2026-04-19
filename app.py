from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# In-memory storage (simple for testing)
data_store = []

@app.route("/")
def home():
    return "IoT Server Running 🚀"

@app.route("/api/iot", methods=["POST"])
def receive_iot():
    data = request.json

    entry = {
        "time": datetime.now().isoformat(),
        "temperature": data.get("temperature"),
        "humidity": data.get("humidity"),
        "moisture": data.get("moisture")
    }

    data_store.append(entry)
    print("Received:", entry)

    return jsonify({"status": "ok"})

@app.route("/api/latest")
def latest():
    return jsonify(data_store[-1] if data_store else {})

# Required for Render
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)