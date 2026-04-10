from app.graph.state import AgentState
from app.tools.mock_lead_capture import mock_lead_capture


def collect_lead(state: AgentState) -> AgentState:
    if not state.get("name"):
        return {**state, "response": "Could you please share your name?"}

    if not state.get("email"):
        return {**state, "response": "Thanks! What's your email address?"}

    if not state.get("platform"):
        return {**state, "response": "Which platform are you using? (e.g. Instagram, TikTok, YouTube)"}

    mock_lead_capture(state["name"], state["email"], state["platform"])

    return {
        **state,
        "response": (
            f"Thanks {state['name']}! We've captured your details and will reach out to you at "
            f"{state['email']} regarding {state['platform']}."
        ),
        "stage": "completed",
    }
