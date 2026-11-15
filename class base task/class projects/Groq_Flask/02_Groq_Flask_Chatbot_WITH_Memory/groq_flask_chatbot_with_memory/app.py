import os
import re

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from groq import Groq

from memory import get_memory, add_message, clear_memory


# ============================================================
# 1. LOAD API KEY
# ============================================================

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# ============================================================
# 2. CREATE FLASK APP
# ============================================================

app = Flask(__name__)


# ============================================================
# 3. CREATE GROQ CLIENT
# ============================================================

client = Groq(
    api_key=GROQ_API_KEY
)


# ============================================================
# 4. MODEL SETTINGS
# ============================================================

MODEL_NAME = "openai/gpt-oss-120b"

SYSTEM_MESSAGE = (
    "You are a helpful AI assistant. "
    "Answer clearly and in easy language."
)


# ============================================================
# 5. CHECK chat_id FORMAT
# ============================================================

CHAT_ID_PATTERN = re.compile(
    r"^[A-Za-z0-9-]{8,80}$"
)


def valid_chat_id(chat_id):

    return bool(
        CHAT_ID_PATTERN.fullmatch(
            chat_id
        )
    )


# ============================================================
# 6. HOME PAGE
# ============================================================

@app.route("/")
def home():
    return render_template("index.html")


# ============================================================
# 7. CHAT API
# ============================================================

@app.route("/chat", methods=["POST"])
def chat():

    # Browser sends:
    #
    # {
    #     "chat_id": "abc-12345",
    #     "message": "Hello"
    # }

    data = request.get_json(silent=True) or {}

    chat_id = str(
        data.get("chat_id", "")
    ).strip()

    user_message = str(
        data.get("message", "")
    ).strip()


    # --------------------------------------------------------
    # CHECK INPUT
    # --------------------------------------------------------

    if not valid_chat_id(chat_id):
        return jsonify(
            {
                "error": "A valid chat_id is required."
            }
        ), 400

    if not user_message:
        return jsonify(
            {
                "error": "Please type a message."
            }
        ), 400

    if not GROQ_API_KEY:
        return jsonify(
            {
                "error": "GROQ_API_KEY is missing."
            }
        ), 500


    # --------------------------------------------------------
    # LOAD OLD MESSAGES
    # --------------------------------------------------------

    history = get_memory(
        chat_id
    )


    # --------------------------------------------------------
    # BUILD MODEL INPUT
    # --------------------------------------------------------
    #
    # We send:
    # System prompt
    # + old conversation
    # + new user message

    messages = [
        {
            "role": "system",
            "content": SYSTEM_MESSAGE
        }
    ]

    messages.extend(
        history
    )

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )


    # --------------------------------------------------------
    # CALL GROQ
    # --------------------------------------------------------

    try:

        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=0.7,
            max_completion_tokens=1024
        )

        answer = (
            completion
            .choices[0]
            .message
            .content
        )


        # ----------------------------------------------------
        # SAVE NEW CONVERSATION MESSAGES
        # ----------------------------------------------------

        add_message(
            chat_id,
            "user",
            user_message
        )

        add_message(
            chat_id,
            "assistant",
            answer
        )


        return jsonify(
            {
                "reply": answer,
                "model": MODEL_NAME,
                "chat_id": chat_id,
                "memory_messages":
                    len(
                        get_memory(
                            chat_id
                        )
                    )
            }
        )

    except Exception as error:

        print("Groq error:", repr(error))

        return jsonify(
            {
                "error": "Could not get a response from Groq."
            }
        ), 500


# ============================================================
# 8. CLEAR ONE CONVERSATION
# ============================================================

@app.route("/clear-memory", methods=["POST"])
def clear_chat():

    data = request.get_json(silent=True) or {}

    chat_id = str(
        data.get("chat_id", "")
    ).strip()

    if not valid_chat_id(chat_id):
        return jsonify(
            {
                "error": "A valid chat_id is required."
            }
        ), 400

    clear_memory(
        chat_id
    )

    return jsonify(
        {
            "status": "memory cleared"
        }
    )


# ============================================================
# 9. RUN FLASK
# ============================================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
