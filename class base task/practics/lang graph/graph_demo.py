
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define State
class State(TypedDict):
    question: str
    route: str
    answer: str


# 2. Classification Node
def classify(s: State):
    kind = "ticket" if "broken" in s["question"].lower() else "faq"
    return {"route": kind}


# 3. FAQ Node
def faq(s: State):
    return {"answer": "Read the university FAQ."}


# 4. Ticket Node
def ticket(s: State):
    return {"answer": "Please report the broken item."}


# 5. Create StateGraph
b = StateGraph(State)


# 6. Add Nodes
b.add_node("classify", classify)
b.add_node("faq", faq)
b.add_node("ticket", ticket)


# 7. Add Edges
b.add_edge(START, "classify")

b.add_conditional_edges(
    "classify",
    lambda s: s["route"],
    {
        "faq": "faq",
        "ticket": "ticket"
    }
)

b.add_edge("faq", END)
b.add_edge("ticket", END)


# 8. Compile Graph
graph = b.compile()


# 9. Run Graph
output = graph.invoke({
    "question": "Broken projector",
    "route": "",
    "answer": ""
})


# 10. Print Answer
print(output["answer"])
