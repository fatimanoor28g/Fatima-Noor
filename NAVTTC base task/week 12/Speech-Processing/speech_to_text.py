
import os
from dotenv import load_dotenv

load_dotenv()

SPEECH_KEY = os.getenv("SPEECH_KEY")
SPEECH_REGION = os.getenv("SPEECH_REGION")


def local_demo():
    print("\n========== SPEECH PROCESSING ==========")
    print("Service: Speech-to-Text")
    print("Input: Human speech")
    print("Processing: Speech recognition")
    print("Output: Text transcript")
    print("\nAzure credentials are not configured.")
    print("Live microphone recognition is pending.")


def azure_speech_to_text():
    import azure.cognitiveservices.speech as speechsdk

    speech_config = speechsdk.SpeechConfig(
        subscription=SPEECH_KEY,
        region=SPEECH_REGION
    )

    speech_config.speech_recognition_language = "en-US"

    audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)

    recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config,
        audio_config=audio_config
    )

    print("\nSpeak into your microphone...")
    result = recognizer.recognize_once()

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        print("\nRecognized Text:")
        print(result.text)

    elif result.reason == speechsdk.ResultReason.NoMatch:
        print("No speech could be recognized.")

    elif result.reason == speechsdk.ResultReason.Canceled:
        details = result.cancellation_details
        print("Recognition canceled:", details.reason)
        print("Details:", details.error_details)


def main():
    print("Microsoft Azure Speech Processing")

    if SPEECH_KEY and SPEECH_REGION:
        try:
            azure_speech_to_text()
        except Exception as error:
            print("Speech service error:", error)
    else:
        local_demo()


if __name__ == "__main__":
    main()
