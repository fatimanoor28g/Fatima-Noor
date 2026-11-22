import os

endpoint = os.getenv("LANGUAGE_ENDPOINT")
key = os.getenv("LANGUAGE_KEY")

if not endpoint or not key:
    print("Azure Language credentials are not configured.")
    print("Sentiment analysis will connect after resource setup.")
else:
    from azure.ai.textanalytics import TextAnalyticsClient
    from azure.core.credentials import AzureKeyCredential

    client = TextAnalyticsClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key)
    )

    documents = [
        "I really enjoyed learning Python.",
        "The application is very confusing.",
        "The class starts at nine in the morning."
    ]

    results = client.analyze_sentiment(documents)

    print("SENTIMENT ANALYSIS:")

    for text, result in zip(documents, results):
        print("\nText:", text)

        if not result.is_error:
            print("Sentiment:", result.sentiment)
            print("Positive:", result.confidence_scores.positive)
            print("Negative:", result.confidence_scores.negative)
            print("Neutral:", result.confidence_scores.neutral)