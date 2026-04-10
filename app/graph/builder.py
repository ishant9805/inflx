from langgraph.graph import StateGraph, END

from app.graph.state import AgentState
from app.graph.router import route
from app.nodes.intent_extractor import extract_intent
from app.nodes.state_updater import update_stage
from app.nodes.rag_node import rag_response
from app.nodes.lead_collection import collect_lead
from app.nodes.small_talk import small_talk_response


def build_graph() -> StateGraph:
    graph = StateGraph(AgentState)

    graph.add_node("intent_extractor", extract_intent)
    graph.add_node("state_updater", update_stage)
    graph.add_node("rag_node", rag_response)
    graph.add_node("lead_collection", collect_lead)
    graph.add_node("small_talk", small_talk_response)

    graph.set_entry_point("intent_extractor")

    graph.add_edge("intent_extractor", "state_updater")

    graph.add_conditional_edges(
        "state_updater",
        route,
        {
            "lead_collection": "lead_collection",
            "rag_node": "rag_node",
            "small_talk": "small_talk",
        },
    )

    graph.add_edge("rag_node", END)
    graph.add_edge("lead_collection", END)
    graph.add_edge("small_talk", END)

    return graph.compile()
