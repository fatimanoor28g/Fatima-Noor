
# NovaTech AI Customer Support System

A real-time AI-powered customer support system built with FastAPI, WebSockets, LangChain, Groq and Astra DB.

## Features

- Real-time AI chat using WebSockets
- Knowledge Agent for product FAQs and policies
- Support Agent for customer support tickets
- RAG-based knowledge retrieval
- Astra DB vector database
- Hugging Face sentence embeddings
- SQLite ticket and conversation history
- LangSmith tracing

## Technologies

- Python
- FastAPI
- LangChain
- Groq
- Astra DB
- Hugging Face
- SQLite
- HTML, CSS and JavaScript

## Project Structure

```text
class04-ai-support/
├── backend/
├── frontend/
├── data/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure API credentials in `.env`.
4. Initialize the database:

```bash
python -c "from backend.database import init_db; init_db()"
```

5. Ingest the knowledge documents after configuring Astra DB:

```bash
python -m backend.ingest
```

6. Start the application:

```bash
uvicorn backend.main:app --reload
```

7. Open:

http://127.0.0.1:8000

## Required Environment Variables

Configure Groq, Astra DB and LangSmith credentials in `.env`.

Never commit your `.env` file or expose API keys.

## Database

SQLite stores tickets, chat history and document metadata.

Astra DB stores document embeddings for semantic knowledge retrieval.
