"""Emotion analysis client for the IBM Watson NLP service."""

import requests

WATSON_URL = (
    "https://sn-watson-emotion.labs.skills.network/"
    "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
MODEL_ID = "emotion_aggregated-workflow_lang_en_stock"
EMOTION_KEYS = ("anger", "disgust", "fear", "joy", "sadness")


def _empty_result():
    """Return a consistent empty result when input or service response is invalid."""
    return {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }


def emotion_detector(text_to_analyze):
    """Detect five emotions in text and identify the dominant emotion."""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return _empty_result()

    headers = {"grpc-metadata-mm-model-id": MODEL_ID}
    payload = {"raw_document": {"text": text_to_analyze}}

    try:
        response = requests.post(
            WATSON_URL,
            headers=headers,
            json=payload,
            timeout=20,
        )
        if response.status_code == 400:
            return _empty_result()
        response.raise_for_status()
        response_data = response.json()
        emotions = response_data["emotionPredictions"][0]["emotion"]
        result = {key: float(emotions[key]) for key in EMOTION_KEYS}
        result["dominant_emotion"] = max(EMOTION_KEYS, key=result.__getitem__)
        return result
    except (
        requests.RequestException,
        ValueError,
        KeyError,
        IndexError,
        TypeError,
    ):
        return _empty_result()
