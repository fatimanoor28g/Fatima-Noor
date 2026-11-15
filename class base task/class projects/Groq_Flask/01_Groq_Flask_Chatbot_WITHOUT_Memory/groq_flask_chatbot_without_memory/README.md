# Version 1 - Flask Chatbot Without Memory

This is the simplest chatbot version.

## Flow

```text
User message
   ↓
JavaScript
   ↓
Flask /chat
   ↓
Groq GPT-OSS 120B
   ↓
Flask gets answer
   ↓
Browser shows answer
```

Each request contains only the current message.

Example:

```json
{
  "message": "My name is Hamza."
}
```

If the next question is:

```text
What is my name?
```

the earlier sentence is not added to the new model request.

## Setup

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

Install:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add:

```env
GROQ_API_KEY=gsk_your_real_key_here
```

Run:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Learning goal

Understand the basic connection:

```text
Frontend → Flask → Groq → Flask → Frontend
```
