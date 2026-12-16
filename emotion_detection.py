import json
import requests


def emotion_detector(text_to_analyze):
    """Return the emotion scores for the supplied text."""
    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    payload = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=payload, headers=headers, timeout=30)
    response.raise_for_status()
    formatted_response = json.loads(response.text)
    emotion_scores = formatted_response["emotionPredictions"][0]["emotion"]

    emotions = {
        emotion: emotion_scores[emotion]
        for emotion in ("anger", "disgust", "fear", "joy", "sadness")
    }
    emotions["dominant_emotion"] = max(emotions, key=emotions.get)

    return emotions