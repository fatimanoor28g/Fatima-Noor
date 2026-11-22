import os

speech_key = os.getenv("SPEECH_KEY")
speech_region = os.getenv("SPEECH_REGION")

print("AZURE SPEECH AI")

print("\nMain Features:")
print("1. Speech to Text")
print("2. Text to Speech")
print("3. Speech Translation")

if not speech_key or not speech_region:
    print("\nSpeech credentials are not configured.")
    print("Connect to Azure Speech after resource setup.")

else:
    import azure.cognitiveservices.speech as speechsdk

    speech_config = speechsdk.SpeechConfig(
        subscription=speech_key,
        region=speech_region
    )

    speech_config.speech_recognition_language = "en-US"

    audio_config = speechsdk.audio.AudioConfig(
        use_default_microphone=True
    )

    recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config,
        audio_config=audio_config
    )

    print("\nSpeak a short sentence.")

    result = recognizer.recognize_once_async().get()

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        print("Recognized Text:", result.text)

    elif result.reason == speechsdk.ResultReason.NoMatch:
        print("Speech could not be recognized.")

    else:
        print("Speech recognition was cancelled.")