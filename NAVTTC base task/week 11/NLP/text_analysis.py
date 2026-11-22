import os

endpoint = os.getenv("LANGUAGE_ENDPOINT")
key = os.getenv("LANGUAGE_KEY")

if not endpoint or not key:
    print("Azure Language credentials are not configured.")
    print("Text analysis practical will connect after resource setup.")
else:
    from azure.ai.textanalytics import TextAnalyticsClient
    from azure.core.credentials import AzureKeyCredential

    client = TextAnalyticsClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key)
    )

    text = [
        "Artificial Intelligence is changing the world.",
        "Python is useful for machine learning."
    ]

    # Detect language
    languages = client.detect_language(text)

    print("LANGUAGE DETECTION:")

    for result in languages:
        print(result.primary_language.name)

    # Extract key phrases
    phrases = client.extract_key_phrases(text)

    print("\nKEY PHRASES:")

    for result in phrases:
        print(result.key_phrases)