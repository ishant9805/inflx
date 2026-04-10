import os
import uuid

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.graph.builder import build_graph
from app.graph.state import AgentState
from app.services import llm, retriever

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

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
    with open("static/index.html", encoding="utf-8") as f:
        return f.read()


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
