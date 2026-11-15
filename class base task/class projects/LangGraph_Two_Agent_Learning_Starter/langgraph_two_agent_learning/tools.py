"""Tools are ordinary Python functions exposed to an AI agent."""
from langchain.tools import tool
from database import insert_quiz

TOPIC_NOTES = {
    "cnn": "CNN uses filters to find patterns in images. "
           "Convolution extracts features, pooling reduces size, "
           "and a classifier predicts the label.",
    "knn": "KNN predicts using the nearest labelled examples. "
           "Choose k, calculate distances, then vote among neighbors.",
    "rag": "RAG first retrieves relevant document chunks and then "
           "passes those chunks to an LLM to write a grounded answer.",
    "langgraph": "LangGraph connects workflow nodes with edges. "
                 "Nodes return state updates; state carries shared data.",
    "python": "Python uses variables, functions, conditions, loops, "
              "and modules to build programs.",
    "database": "A relational database stores records in tables. "
                "SQL can insert, select, update, and delete rows.",
}


@tool
def get_topic_notes(topic: str) -> str:
    """Find beginner notes for CNN, KNN, RAG, LangGraph, Python or database."""
    text = topic.lower()
    for key, notes in TOPIC_NOTES.items():
        if key in text:
            return f"Topic: {key.upper()}\nNotes: {notes}"
    return "No matching local notes. Explain using basic knowledge."


@tool
def save_quiz(topic: str, quiz_text: str) -> str:
    """Save five multiple-choice quiz questions in the SQLite database."""
    quiz_id = insert_quiz(topic, quiz_text)
    return f"Quiz saved successfully. Quiz ID: {quiz_id}"
