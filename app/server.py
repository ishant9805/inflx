import os
import uuid

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from app.graph.builder import build_graph
from app.graph.state import AgentState
from app.services import llm, retriever

app = FastAPI()

_HTML_PATH = Path(__file__).parent.parent / "static" / "index.html"

_graph = build_graph()
_sessions: dict[str, AgentState] = {}


def _default_state() -> AgentState:
    return {
        "user_input": "",
        "intent": "",
        "name": None,
        "email": None,
        "platform": None,
        "stage": "normal",
        "response": "",
    }


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ApiKeyRequest(BaseModel):
    api_key: str


@app.get("/", response_class=HTMLResponse)
async def index():
    return _HTML_PATH.read_text(encoding="utf-8")


@app.post("/chat")
async def chat(request: ChatRequest):
    session_id = request.session_id or str(uuid.uuid4())
    state = _sessions.get(session_id, _default_state())
    state = _graph.invoke({**state, "user_input": request.message})
    _sessions[session_id] = state
    return {"response": state["response"], "session_id": session_id}


@app.post("/settings/api-key")
async def update_api_key(request: ApiKeyRequest):
    os.environ["GEMINI_API_KEY"] = request.api_key
    llm.reset_client()
    retriever.reset_embeddings()
    return {"status": "ok"}
