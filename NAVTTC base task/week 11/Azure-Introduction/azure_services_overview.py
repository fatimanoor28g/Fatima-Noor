services = {
    "Azure AI Vision": [
        "Image analysis",
        "Object detection",
        "OCR"
    ],
    "Azure AI Language": [
        "Sentiment analysis",
        "Key phrase extraction",
        "Language detection",
        "Question answering"
    ],
    "Azure AI Speech": [
        "Speech to text",
        "Text to speech",
        "Speech translation"
    ],
    "Azure AI Search": [
        "Document indexing",
        "Knowledge mining",
        "Search"
    ]
}

print("AZURE AI SERVICES OVERVIEW")

for service, features in services.items():
    print(f"\n{service}")

    for feature in features:
        print(" -", feature)