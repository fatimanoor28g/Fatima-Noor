
import uuid

from flask import Flask, render_template, request, jsonify

from agents.router import StudyTutorRouter
from memory.chat_memory import save_message, get_chat_history
from database.db import init_db


app = Flask(__name__)

init_db()

router = StudyTutorRouter()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}

    message = data.get("message", "").strip()
    session_id = data.get("session_id", "").strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400

    if not session_id:
        session_id = str(uuid.uuid4())

    try:
        history = get_chat_history(session_id)

        save_message(session_id, "user", message)

        result = router.route(
            message,
            session_id,
            history
        )

        response = result["response"]

        save_message(session_id, "assistant", response)

        return jsonify({
            "session_id": session_id,
            "agent": result["agent"],
            "response": response
        })

    except Exception as error:
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": "Something went wrong while processing your message."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)