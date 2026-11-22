
import os
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv

load_dotenv()

SPEECH_KEY = os.getenv("SPEECH_KEY")
SPEECH_REGION = os.getenv("SPEECH_REGION")


def translate_speech():

    if not SPEECH_KEY or not SPEECH_REGION:
        print("Speech credentials are not configured.")
        print("Speech Translation will run after Azure resource setup.")
        return

    try:
        config = speechsdk.translation.SpeechTranslationConfig(
            subscription=SPEECH_KEY,
            region=SPEECH_REGION,
            speech_recognition_language="en-US"
        )

        config.add_target_language("ur")

        audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)

        recognizer = speechsdk.translation.TranslationRecognizer(
            translation_config=config,
            audio_config=audio_config
        )

        print("Speak in English to translate into Urdu...")

        result = recognizer.recognize_once_async().get()

        if result.reason == speechsdk.ResultReason.TranslatedSpeech:
            print("Original:", result.text)
            print("Urdu Translation:", result.translations["ur"])

        else:
            print("Translation could not be completed.")
            print("Reason:", result.reason)

    except Exception as error:
        print("Azure Speech Error:", error)


translate_speech()
