from app.graph.state import AgentState


def route(state: AgentState) -> str:
    if state["stage"] == "collecting":
        return "lead_collection"
    if state["intent"] == "inquiry":
        return "rag_node"
    if state["intent"] == "greeting":
        return "small_talk"
    return "rag_node"
