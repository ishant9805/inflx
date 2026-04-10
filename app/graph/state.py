from typing import Optional
from typing_extensions import TypedDict


class AgentState(TypedDict):
    user_input: str
    intent: str
    name: Optional[str]
    email: Optional[str]
    platform: Optional[str]
    stage: str  # normal, collecting, completed
    response: str
