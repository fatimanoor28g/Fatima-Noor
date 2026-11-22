
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TRANSLATOR_KEY = os.getenv("TRANSLATOR_KEY")
TRANSLATOR_REGION = os.getenv("TRANSLATOR_REGION")
TRANSLATOR_ENDPOINT = os.getenv(
    "TRANSLATOR_ENDPOINT",
    "https://api.cognitive.microsofttranslator.com"
)

TEXT = "Hello, how are you?"


def local_demo():
    print("\n========== LOCAL LANGUAGE TRANSLATION ==========")
    print("Source Language: English")
    print("Target Language: Urdu")
    print("Original Text:", TEXT)

    # Predefined example, not a live translation service
    sample_translation = "ہیلو، آپ کیسے ہیں؟"

    print("Sample Translation:", sample_translation)
    print("\nThis is a predefined example.")
    print("Live Azure Translator service is pending credentials.")


def azure_translation():
    url = TRANSLATOR_ENDPOINT.rstrip("/") + "/translate"

    params = {
        "api-version": "3.0",
        "from": "en",
        "to": "ur"
    }

    headers = {
        "Ocp-Apim-Subscription-Key": TRANSLATOR_KEY,
        "Ocp-Apim-Subscription-Region": TRANSLATOR_REGION,
        "Content-Type": "application/json"
    }

    body = [{"text": TEXT}]

    response = requests.post(
        url,
        params=params,
        headers=headers,
        json=body,
        timeout=30
    )

    response.raise_for_status()
    result = response.json()

    print("\n========== AZURE TRANSLATION ==========")
    print("Original Text:", TEXT)
    print("Translated Text:", result[0]["translations"][0]["text"])
    print("Target Language: Urdu")


def main():
    print("Microsoft Azure Language Translation")

    if TRANSLATOR_KEY and TRANSLATOR_REGION:
        try:
            azure_translation()
        except requests.RequestException as error:
            print("Azure Translator request failed:", error)
        except (KeyError, IndexError, ValueError) as error:
            print("Unexpected response:", error)
    else:
        print("\nAzure Translator credentials are not configured.")
        local_demo()


if __name__ == "__main__":
    main()
