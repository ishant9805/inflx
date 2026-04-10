from app.graph.state import AgentState
from app.services.llm import generate_response
from app.services.retriever import retrieve_context

_PROMPT_TEMPLATE = """You are a helpful assistant. Answer the user's question using ONLY the context below.
If the context does not contain enough information, say you don't have that information.

Context:
{context}

User question: {query}

Answer:"""


def rag_response(state: AgentState) -> AgentState:
    context = retrieve_context(state["user_input"])
    prompt = _PROMPT_TEMPLATE.format(context=context, query=state["user_input"])
    response = generate_response(prompt)
    return {**state, "response": response}
