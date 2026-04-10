from app.graph.state import AgentState
from app.services.llm import generate_response
from app.services.retriever import retrieve_context

_PROMPT_TEMPLATE = """
You are an assistant for AutoStream.

Answer ONLY using the provided context.

Rules:

* Do NOT mix information from different plans
* If question is about a specific plan, answer ONLY for that plan
* Be precise and structured

Format your answer as:

Plan: <Plan Name>

Features:

* Feature 1
* Feature 2
* Feature 3


If the answer is not in the context:
Say: "I can only help with AutoStream-related questions."

Context:
{retrieved_context}

Question:
{user_input}

"""


_FALLBACK_RESPONSE = "I can help with AutoStream's pricing, features, and plans."
_MIN_CONTEXT_LENGTH = 50


def rag_response(state: AgentState) -> AgentState:
    context = retrieve_context(state["user_input"])

    if not context or len(context.strip()) < _MIN_CONTEXT_LENGTH:
        return {**state, "response": _FALLBACK_RESPONSE}

    prompt = _PROMPT_TEMPLATE.format(
        retrieved_context=context,
        user_input=state["user_input"],
    )
    response = generate_response(prompt)
    return {**state, "response": response}
