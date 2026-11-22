import os
from dotenv import load_dotenv

load_dotenv()

AZURE_ENDPOINT = os.getenv("LANGUAGE_ENDPOINT")
AZURE_KEY = os.getenv("LANGUAGE_KEY")


# Sample text
TEXT = """
Microsoft is developing artificial intelligence solutions.
Azure AI helps businesses analyze text and improve customer services.
The technology is useful and powerful.
"""


def local_text_analysis(text):
    """Local demonstration when Azure credentials are unavailable."""

    print("\n========== LOCAL TEXT ANALYSIS ==========")

    words = text.lower().replace(".", "").split()

    print("\n1. Text Analysis")
    print("Total Words:", len(words))

    print("\n2. Sentiment Analysis")
    positive_words = ["good", "great", "useful", "powerful", "excellent"]
    negative_words = ["bad", "poor", "difficult", "weak"]

    positive = sum(word in positive_words for word in words)
    negative = sum(word in negative_words for word in words)

    if positive > negative:
        sentiment = "Positive"
    elif negative > positive:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    print("Sentiment:", sentiment)

    print("\n3. Key Phrase Extraction")
    keywords = ["artificial intelligence", "azure ai", "businesses",
                "technology", "customer services"]

    for phrase in keywords:
        if phrase in text.lower():
            print("-", phrase)

    print("\n4. Language Detection")
    print("Detected Language: English")


def azure_text_analysis(text):
    """Analyze text using Microsoft Azure AI Language."""

    from azure.ai.textanalytics import TextAnalyticsClient
    from azure.core.credentials import AzureKeyCredential

    client = TextAnalyticsClient(
        endpoint=AZURE_ENDPOINT,
        credential=AzureKeyCredential(AZURE_KEY)
    )

    documents = [text]

    print("\n========== AZURE TEXT ANALYSIS ==========")

    # Sentiment Analysis
    sentiment_result = client.analyze_sentiment(documents)[0]

    print("\n1. Sentiment Analysis")
    print("Sentiment:", sentiment_result.sentiment)
    print("Positive:", sentiment_result.confidence_scores.positive)
    print("Neutral:", sentiment_result.confidence_scores.neutral)
    print("Negative:", sentiment_result.confidence_scores.negative)

    # Key Phrase Extraction
    phrase_result = client.extract_key_phrases(documents)[0]

    print("\n2. Key Phrase Extraction")
    for phrase in phrase_result.key_phrases:
        print("-", phrase)

    # Entity Recognition
    entity_result = client.recognize_entities(documents)[0]

    print("\n3. Entity Recognition")
    for entity in entity_result.entities:
        print(entity.text, "|", entity.category)

    # Language Detection
    language_result = client.detect_language(documents)[0]

    print("\n4. Language Detection")
    print("Language:", language_result.primary_language.name)
    print("ISO Code:", language_result.primary_language.iso6391_name)

    client.close()


def main():
    print("Microsoft Azure NLP - Text Analysis")

    if AZURE_ENDPOINT and AZURE_KEY:
        try:
            azure_text_analysis(TEXT)
        except Exception as error:
            print("\nAzure service error:", error)
    else:
        print("\nAzure credentials are not configured.")
        print("Running local demonstration instead.")
        local_text_analysis(TEXT)


if __name__ == "__main__":
    main()
