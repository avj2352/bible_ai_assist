"""
    Agent Layer
    Contains the main agent logic for the Bible AI Assistant app.
"""
from typing import Protocol, Literal


class IMessage(Protocol):
    role: Literal["user", "assistant"]
    content: str

# Agent response
def get_agent_response(prompt: IMessage) -> IMessage:
    return {"role": "assistant", "content": "This is a test response."}