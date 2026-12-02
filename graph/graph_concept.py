from typing import TypedDict
from langgraph.graph import START, StateGraph


# Definition of state
class Essay(TypedDict):
    topic: str
    content: str | None
    score: str | None


essay = Essay(topic="this is the topic", content="this is the content", score=2.2)


# Nodes which defines some action
def write_essay(essay: Essay):
    return {"content": f"The essay is about {essay['topic']}"}


def score_essay(essay: Essay):
    return {"score": 10}


# Graph around the state schema defined
builder = StateGraph(Essay)

# Adding nodes to graph
builder.add_node(write_essay)
builder.add_node(score_essay)

# Adding Edges
builder.add_edge(START, "write_essay")
builder.add_edge("write_essay", "score_essay")

graph = builder.compile()

state = graph.invoke({"topic": "programming", "content": None, "score": None})

print(state)
