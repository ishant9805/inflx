import json
import re

from app.graph.state import AgentState
from app.services.llm import generate_response

_PROMPT_TEMPLATE = """
You are an intent and entity extractor. Analyze the user message and return ONLY a JSON object.

User message: "{user_input}"

Extract the following and return as JSON:
{{
  "intent": "<one of: greeting, inquiry, high_intent>",
  "name": "<extracted name or null>",
  "email": "<extracted email or null>",
  "platform": "<extracted platform (e.g. instagram, tiktok, youtube) or null>"
}}

Rules:
- intent must be exactly one of: greeting, inquiry, high_intent
- Use null (not empty string) for any field that is not present
- Return only the JSON object, no explanation or markdown
"""


def _parse_llm_output(raw: str) -> dict:
    # Strip markdown code fences if present
    cleaned = re.sub(r"```(?:json)?|```", "", raw).strip()
    return json.loads(cleaned)


def extract_intent(state: AgentState) -> AgentState:
    prompt = _PROMPT_TEMPLATE.format(user_input=state["user_input"])
    raw = generate_response(prompt)

    try:
        extracted = _parse_llm_output(raw)
    except (json.JSONDecodeError, ValueError):
        extracted = {}

    return {
        **state,
        "intent": extracted.get("intent") or "inquiry",
        "name": extracted.get("name") or state.get("name"),
        "email": extracted.get("email") or state.get("email"),
        "platform": extracted.get("platform") or state.get("platform"),
    }
