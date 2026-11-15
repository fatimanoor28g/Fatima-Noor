"""The visible two-agent workflow uses ONLY normal edges."""
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, MessagesState, StateGraph
from agents import research_agent, quiz_agent


class LessonState(MessagesState):
    topic: str
    explanation: str
    quiz: str


def last_text(result) -> str:
    """Read the final AI message from a LangChain agent result."""
    message = result["messages"][-1]
    content = message.content
    if isinstance(content, str):
        return content
    return str(content)


def research_node(state: LessonState):
    """Agent 1: teach the topic, using earlier chat messages."""
    result = research_agent.invoke({"messages": state["messages"]})
    return {"explanation": last_text(result)}


def quiz_node(state: LessonState):
    """Agent 2: create a quiz using Agent 1's explanation."""
    prompt = (
        f"Topic: {state['topic']}\n"
        f"Explanation:\n{state['explanation']}\n"
        "Make 5 MCQs. Save the quiz using your tool."
    )
    result = quiz_agent.invoke({"messages": [HumanMessage(content=prompt)]})
    quiz_text = last_text(result)
    combined = f"EXPLANATION\n{state['explanation']}\n\nQUIZ\n{quiz_text}"
    return {
        "quiz": quiz_text,
        "messages": [AIMessage(content=combined)],
    }


builder = StateGraph(LessonState)
builder.add_node("research_agent", research_node)
builder.add_node("quiz_agent", quiz_node)
builder.add_edge(START, "research_agent")
builder.add_edge("research_agent", "quiz_agent")
builder.add_edge("quiz_agent", END)

graph = builder.compile(checkpointer=InMemorySaver())
