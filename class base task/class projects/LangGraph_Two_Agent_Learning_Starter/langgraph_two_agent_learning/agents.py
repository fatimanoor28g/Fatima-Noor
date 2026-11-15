"""Two specialized agents, both using Groq GPT-OSS 120B."""
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from tools import get_topic_notes, save_quiz

model = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

research_agent = create_agent(
    model=model,
    tools=[get_topic_notes],
    system_prompt=(
        "You are a friendly teacher for beginners. "
        "Use get_topic_notes for known class topics. "
        "Explain in easy English with an example and three key points. "
        "If no notes exist, say you are using general knowledge."
    ),
)

quiz_agent = create_agent(
    model=model,
    tools=[save_quiz],
    system_prompt=(
        "You make quizzes from explanations. Create exactly five MCQs, "
        "each with four options A-D and one answer. "
        "Call save_quiz with the topic and the FULL quiz text. "
        "Finish with the five questions and the saved Quiz ID."
    ),
)
