from flask import Flask, render_template, request
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr
import os

app = Flask(__name__)

# Language options
languages = {
    "auto": "Auto Detect",
    "en": "English",
    "hi": "Hindi",
    "fr": "French",
    "de": "German",
    "es": "Spanish",
    "ar": "Arabic"
}

@app.route("/", methods=["GET", "POST"])
def home():
    translated_text = ""
    audio_file = ""

    if request.method == "POST":
        text = request.form.get("text", "")
        src = request.form.get("src")
        dest = request.form.get("dest")

        try:
            # Translation
            translated_text = GoogleTranslator(source=src, target=dest).translate(text)

            # Text-to-Speech
            tts = gTTS(translated_text)
            audio_file = "static/output.mp3"
            tts.save(audio_file)

        except Exception as e:
            translated_text = "Error: " + str(e)

    return render_template("index.html",
                           translated_text=translated_text,
                           languages=languages,
                           audio_file=audio_file)


# 🎤 Voice Input
@app.route("/voice")
def voice():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
    except:
        text = "Could not recognize"

    return text


if __name__ == "__main__":
    app.run(debug=True)