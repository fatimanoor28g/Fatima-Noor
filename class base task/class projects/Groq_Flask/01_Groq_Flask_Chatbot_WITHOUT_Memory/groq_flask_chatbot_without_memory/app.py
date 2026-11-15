import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from groq import Groq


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
# 5. HOME PAGE
# ============================================================

@app.route("/")
def home():
    return render_template("index.html")


# ============================================================
# 6. CHAT API
# ============================================================

@app.route("/chat", methods=["POST"])
def chat():

    # Browser sends:
    #
    # {
    #     "message": "Hello"
    # }

    data = request.get_json(silent=True) or {}

    user_message = str(
        data.get("message", "")
    ).strip()


    # --------------------------------------------------------
    # CHECK THE INPUT
    # --------------------------------------------------------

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
    # BUILD MODEL INPUT
    # --------------------------------------------------------
    #
    # Only the current user message is sent.
    # Earlier questions are not included.

    messages = [
        {
            "role": "system",
            "content": SYSTEM_MESSAGE
        },
        {
            "role": "user",
            "content": user_message
        }
    ]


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

        return jsonify(
            {
                "reply": answer,
                "model": MODEL_NAME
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
# 7. RUN FLASK
# ============================================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
