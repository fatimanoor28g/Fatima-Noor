# Version 2 - Flask Chatbot With Memory

This version adds simple conversation memory.

## Main idea

The page creates one `chat_id`.

Every message sends:

```json
{
  "chat_id": "abc-12345",
  "message": "My name is Hamza."
}
```

Flask uses `chat_id` to find the correct conversation in `memory.py`.

## Flow

```text
User message + chat_id
        ↓
JavaScript
        ↓
Flask /chat
        ↓
memory.py finds old messages
        ↓
Flask builds model context
        ↓
Groq GPT-OSS 120B
        ↓
Flask saves new messages
        ↓
Browser shows answer
```

## Example

Query 1:

```text
My name is Hamza.
```

After the answer, `memory.py` may contain:

```python
{
    "abc-12345": [
        {
            "role": "user",
            "content": "My name is Hamza."
        },
        {
            "role": "assistant",
            "content": "Nice to meet you, Hamza."
        }
    ]
}
```

Query 2:

```text
What is my name?
```

Flask loads the old messages and sends them with the new question.

The model can now answer:

```text
Your name is Hamza.
```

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

## Important idea

The model does not magically remember earlier requests.

The application:

```text
stores old messages
        ↓
loads them using chat_id
        ↓
adds them to the next model request
```

That is why the next answer can use earlier conversation context.
