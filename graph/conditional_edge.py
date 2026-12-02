from langgraph.graph import START, StateGraph, END


def add(state):
    return state + 1


def multiply(state):
    return state * 2


def should_continue(state):
    return END if state > 10 else "multiply"


workflow = StateGraph(int)

workflow.add_node(add)
workflow.add_node(multiply)

workflow.add_edge("multiply", "add")

# execute should_continue after "add" function
workflow.add_conditional_edges("add", should_continue)

# entrypoint
workflow.set_entry_point("multiply")

app = workflow.compile()

res = app.invoke(1)
print(res)
