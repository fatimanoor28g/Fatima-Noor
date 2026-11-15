
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.messages import SystemMessage, HumanMessage

# .env file se API key load karo
load_dotenv()

# Model setup
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_tokens=800,
    timeout=30,
    max_retries=2
)

# 1. One call
#result = model.invoke("Explain CNN in easy words.")
#print("\n--- CNN ---")
#print(result.content)

# 2. Multiple independent inputs
results = model.batch([
    "Explain CNN.",
    "Explain RNN.",
    "Explain Transformer."
])

print("\n--- Batch Results ---")
for response in results:
    print(response.content)
    print("-" * 40)

# 3. Streaming response
print("\n--- Streaming: Attention ---")
for chunk in model.stream("Explain attention in easy words."):
    print(chunk.content, end="", flush=True)

print("\n")

# 4. SystemMessage + HumanMessage
messages = [
    SystemMessage(
        content="You are an AI teacher. Explain concepts using easy wording."
    ),
    HumanMessage(
        content="Explain self-attention."
    )
]

response = model.invoke(messages)

print("\n--- Self-Attention ---")
print(response.content)
