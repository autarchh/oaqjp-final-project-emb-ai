"""Serveur Flask pour l'analyse des émotions à partir d'un texte."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

APP = Flask("Emotion Detector")


@APP.route("/emotionDetector")
def sent_analyzer():
    """Analyse l'émotion d'un texte reçu via les paramètres de requête."""
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    anger = response["anger"]
    disgust = response["disgust"]
    fear = response["fear"]
    joy = response["joy"]
    sadness = response["sadness"]
    dominant_emotion = response["dominant_emotion"]

    if dominant_emotion is None:
        return "Texte invalide ! Veuillez réessayer !"

    return (
        f"Pour l'énoncé donné, la réponse du système est 'anger' : {anger}, "
        f"'disgust' : {disgust}, 'fear' : {fear}, 'joy' : {joy} et "
        f"'sadness' : {sadness}. L'émotion dominante est {dominant_emotion}."
    )


@APP.route("/")
def render_index_page():
    """Affiche la page d'accueil de l'application web."""
    return render_template("index.html")


if __name__ == "__main__":
    APP.run(host="0.0.0.0", port=5000)
