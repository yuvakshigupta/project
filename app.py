from flask import Flask, request, jsonify
import base64
import numpy as np

app = Flask(__name__)
def decode_audio(audio_base64):
    audio_bytes = base64.b64decode(audio_base64)
    return np.frombuffer(audio_bytes, dtype=np.int16)

def compute_stats(signal):
    if len(signal) == 0:
        return {}

    return {
        "rows": len(signal),
        "columns": ["amplitude"],
        "mean": {"amplitude": float(np.mean(signal))},
        "std": {"amplitude": float(np.std(signal))},
        "variance": {"amplitude": float(np.var(signal))},
        "min": {"amplitude": int(np.min(signal))},
        "max": {"amplitude": int(np.max(signal))},
        "median": {"amplitude": float(np.median(signal))},
        "mode": {"amplitude": int(np.bincount(signal).argmax()) if len(signal) > 0 else 0},
        "range": {"amplitude": int(np.max(signal) - np.min(signal))},
        "allowed_values": {},
        "value_range": {"amplitude": [int(np.min(signal)), int(np.max(signal))]},
        "correlation": []
    }

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()

    audio_base64 = data.get("audio_base64", "")
    signal = decode_audio(audio_base64)

    stats = compute_stats(signal)

    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True)