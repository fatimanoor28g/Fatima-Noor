
# AI Study Tutor & Quiz Coach

## Project Overview

AI Study Tutor is a single-agent educational assistant
built using Python, LangChain, Groq, Flask and SQLite.

It helps students:
- Search educational notes.
- Generate topic-based quizzes.
- Save quiz results.
- Continue conversations using persistent memory.

## Technologies

- Python
- LangChain
- Groq LLM
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Custom Tools

1. search_notes(topic)
2. generate_quiz(topic)
3. save_quiz_result(student_id, topic, score)

## Database Tables

- notes
- quiz_questions
- quiz_results
- chat_messages

## Installation

1. Clone the repository.
2. Create a virtual environment:

   python -m venv venv

3. Activate it:

   venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create a .env file and add your Groq API key:

   GROQ_API_KEY=your_api_key

6. Run the application:

   python app.py

7. Open:

   http://127.0.0.1:5000

## API Endpoints

POST /chat

GET /history?session_id=demo-1

POST /reset

## Memory

Conversation history is stored in SQLite using
unique session IDs. It can be restored after
a browser refresh or application restart.

## Project Architecture

Browser UI → Flask → LangChain Agent →
Custom Tools → SQLite → Response

## Author

Fatima Noor

