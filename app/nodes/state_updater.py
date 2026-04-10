from app.graph.state import AgentState


def update_stage(state: AgentState) -> AgentState:
    if state["intent"] == "high_intent" and state["stage"] != "completed":
        return {**state, "stage": "collecting"}
    return state
