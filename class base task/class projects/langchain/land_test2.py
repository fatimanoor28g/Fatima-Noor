
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load API key from .env
load_dotenv()

# Model setup
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_tokens=800,
    timeout=30,
    max_retries=2
)

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an AI teacher. "
        "Explain clearly using easy wording for the given student level."
    ),
    (
        "human",
        "Topic: {topic}\n"
        "Student level: {level}"
    )
])

# Output parser
parser = StrOutputParser()

# Create chain: Prompt -> Model -> Parser
chain = prompt | model | parser

# Run the chain
answer = chain.invoke({
    "topic": "Transformer",
    "level": "Beginner"
})

# Display answer
print(answer)
