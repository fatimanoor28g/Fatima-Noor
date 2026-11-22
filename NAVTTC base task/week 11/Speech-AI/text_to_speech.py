
import os
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv

load_dotenv()

SPEECH_KEY = os.getenv("SPEECH_KEY")
SPEECH_REGION = os.getenv("SPEECH_REGION")


def text_to_speech(text):

    if not SPEECH_KEY or not SPEECH_REGION:
        print("Speech credentials are not configured.")
        print("Text to Speech will run after Azure resource setup.")
        return

    try:
        config = speechsdk.SpeechConfig(
            subscription=SPEECH_KEY,
            region=SPEECH_REGION
        )

        config.speech_synthesis_voice_name = "en-US-JennyNeural"

        synthesizer = speechsdk.SpeechSynthesizer(
            speech_config=config
        )

        result = synthesizer.speak_text_async(text).get()

        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            print("Speech generated successfully.")

        else:
            print("Speech generation failed.")
            print(result.reason)

    except Exception as error:
        print("Azure Speech Error:", error)


text = "Hello! Welcome to Azure Artificial Intelligence."
text_to_speech(text)
