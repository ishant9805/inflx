from app.graph.state import AgentState
from app.services.llm import generate_response

_PROMPT_TEMPLATE = """You are a friendly assistant. Respond warmly to the user's greeting or casual message.

User: {user_input}

Response:"""


def small_talk_response(state: AgentState) -> AgentState:
    prompt = _PROMPT_TEMPLATE.format(user_input=state["user_input"])
    response = generate_response(prompt)
    return {**state, "response": response}
