"""Flask receives the question and returns the complete lesson."""
import os
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

load_dotenv()
if not os.getenv("GROQ_API_KEY"):
    raise RuntimeError("GROQ_API_KEY missing. Add it to your .env file.")

from langchain_core.messages import HumanMessage  # noqa: E402
from database import init_db  # noqa: E402
from graph import graph  # noqa: E402

app = Flask(__name__)
init_db()


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    session_id = str(data.get("session_id", "")).strip()
    if not message or not session_id:
        return jsonify({"error": "message and session_id are required"}), 400

    try:
        state = graph.invoke(
            {
                "topic": message,
                "messages": [HumanMessage(content=message)],
            },
            config={"configurable": {"thread_id": session_id}},
        )
        return jsonify({
            "explanation": state["explanation"],
            "quiz": state["quiz"],
            "session_id": session_id,
        })
    except Exception:
        app.logger.exception("Lesson generation failed")
        return jsonify({"error": "AI request failed. See server logs."}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
