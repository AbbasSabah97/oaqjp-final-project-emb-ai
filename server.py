"""Flask web application for IBM Watson emotion detection."""

from flask import Flask, jsonify, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    """Render the application interface."""
    return render_template("index.html")


@app.route("/emotionDetector", methods=["GET"])
def emotion_detector_route():
    """Analyze supplied text and return its emotion scores."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    if not text_to_analyze.strip():
        return jsonify({
            "error": "Please enter some text before analyzing.",
            "dominant_emotion": None,
        }), 400

    result = emotion_detector(text_to_analyze)
    if result["dominant_emotion"] is None:
        return jsonify({
            "error": "Emotion analysis could not be completed. Please try again.",
            **result,
        }), 502
    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
