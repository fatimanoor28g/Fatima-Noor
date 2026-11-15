# Class 05: Two LangGraph Agents (NO conditional edges)

This classroom project teaches a topic and then produces five MCQs.

## Architecture

`Browser -> Flask POST /chat -> START -> Research Agent -> Quiz Agent -> END -> Browser`

The Research Agent has `get_topic_notes`. The Quiz Agent has `save_quiz`.
The outer StateGraph has three **normal** edges and **no conditional edges**.
Each `create_agent` manages its own internal model/tool loop; this is different
from the visible two-node, fixed-order graph.

## Setup

1. Make a virtual environment: `python -m venv .venv`
2. Activate: Windows `.venv\Scripts\activate` / macOS-Linux `source .venv/bin/activate`
3. Run `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in `GROQ_API_KEY`.
5. Run `python app.py` and open `http://127.0.0.1:5000`.

## REST API

POST `http://127.0.0.1:5000/chat`

```json
{"message":"Explain CNN in easy words", "session_id":"student-01"}
```

- The same `session_id` keeps prior chat messages in memory.
- A different `session_id` begins another conversation.
- `InMemorySaver` resets when the Python process restarts.
- SQLite saves quiz text in `data/quizzes.sqlite3` between restarts.
- The agent is prompted to save a quiz; verify the returned Quiz ID and SQLite
  record in a demo. Tool usage is controlled by the model and may vary.
- This Flask class example is response-after-completion, **not streaming**.

## Files

- `app.py`: Flask endpoint and validation
- `graph.py`: shared state, two nodes, three normal edges, memory
- `agents.py`: two Groq-powered agents, each with one tool
- `tools.py`: topic lookup and SQLite quiz-saving tools
- `database.py`: creates SQLite table and inserts quizzes
- `templates/index.html`: minimal frontend for testing

## Key difference for the weekend

The weekend assignment asks students to replace Flask with FastAPI,
add a third agent, native WebSocket streaming, a full chat UI, persistent
conversation history, LangSmith traces, and automated tests.
