"""
State definitions for the simple chatbot.

In LangGraph, State is the shared data structure that flows through the graph.
Each node receives the current state and returns updates to it.
"""

from typing import Annotated, Sequence
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class ChatState(TypedDict):
    """
    The state of our chatbot.
    
    Attributes:
        messages: A list of messages in the conversation. The `add_messages` 
                  annotation tells LangGraph to append new messages to the 
                  existing list rather than replacing it.
    """
    messages: Annotated[Sequence[BaseMessage], add_messages]
