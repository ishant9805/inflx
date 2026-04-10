from app.graph.state import AgentState


def route(state: AgentState) -> str:
    if state["stage"] == "collecting":
        next_node = "lead_collection"
    elif state["intent"] == "inquiry":
        next_node = "rag_node"
    elif state["intent"] == "greeting":
        next_node = "small_talk"
    else:
        next_node = "rag_node"

    print(f"[INFO] Intent: {state['intent']} → routing to {next_node}")
    return next_node
