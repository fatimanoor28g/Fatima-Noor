
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(
    0, str(BASE_DIR / "Language-Understanding")
)

sys.path.insert(
    0, str(BASE_DIR / "Question-Answering")
)

from intent_model import classify_intent
from qa_solution import answer_question


def chatbot_response(message):
    intent, confidence = classify_intent(message)

    if intent == "Greeting":
        response = "Hello! How can I help you today?"

    elif intent == "Farewell":
        response = "Goodbye! Have a nice day."

    elif intent == "Booking":
        response = "Your booking request has been recognized. Please contact the booking team."

    elif intent == "Cancellation":
        response = "Your cancellation request has been recognized."

    elif intent == "Support":
        response = "I can help you. Please describe your issue."

    else:
        response = answer_question(message)

    return response, intent, confidence


def main():
    print("AZURE CONVERSATIONAL AI - CHATBOT DEMO")
    print("Type 'exit' to close the chatbot.")

    while True:
        message = input("\nYou: ")

        if message.lower().strip() == "exit":
            print("Chatbot: Goodbye!")
            break

        response, intent, confidence = chatbot_response(message)

        print("Detected Intent:", intent)
        print("Confidence:", round(confidence * 100, 2), "%")
        print("Chatbot:", response)


if __name__ == "__main__":
    main()
