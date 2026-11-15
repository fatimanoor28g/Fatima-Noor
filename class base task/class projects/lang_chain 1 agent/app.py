
from flask import Flask, request, jsonify, render_template

from database import (
    init_db,
    save_message,
    get_messages,
    reset_messages
)

from memory import load_chat_history
from agent import get_agent_reply


app = Flask(__name__)

# Initialize database and seed data
init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:

        data = request.get_json(silent=True) or {}

        session_id = data.get("session_id", "")
        message = data.get("message", "")

        if not isinstance(session_id, str) or not session_id.strip():
            return jsonify({
                "error": "Valid session ID is required."
            }), 400

        if len(session_id) > 100:
            return jsonify({
                "error": "Session ID is too long."
            }), 400

        if not isinstance(message, str) or not message.strip():
            return jsonify({
                "error": "Message cannot be empty."
            }), 400

        if len(message) > 5000:
            return jsonify({
                "error": "Message is too long."
            }), 400

        # Load previous conversation
        history = load_chat_history(session_id)

        # Save user message
        save_message(session_id, "user", message)

        # Get AI response
        reply = get_agent_reply(history, message)

        # Save assistant response
        save_message(session_id, "assistant", reply)

        return jsonify({
            "reply": reply,
            "session_id": session_id
        })

    except Exception:
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


@app.route("/history", methods=["GET"])
def history():

    session_id = request.args.get("session_id", "")

    if not session_id.strip() or len(session_id) > 100:
        return jsonify({
            "error": "Valid session ID is required."
        }), 400

    return jsonify({
        "messages": get_messages(session_id)
    })


@app.route("/reset", methods=["POST"])
def reset():

    data = request.get_json(silent=True) or {}

    session_id = data.get("session_id", "")

    if not isinstance(session_id, str) or not session_id.strip():
        return jsonify({
            "error": "Valid session ID is required."
        }), 400

    reset_messages(session_id)

    return jsonify({
        "message": "Chat history cleared."
    })


if __name__ == "__main__":

    app.run(
        debug=False,
        host="127.0.0.1",
        port=5000
    )
