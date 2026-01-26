"""
LangGraph definition for the simple chatbot.

This module demonstrates the core concepts of LangGraph:
- StateGraph: The main graph structure
- Nodes: Functions that process state
- Edges: Connections between nodes
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from state import ChatState

load_dotenv()


def create_chatbot_graph():
    """
    Create and compile the chatbot graph.
    
    Graph Structure:
        START --> chatbot --> END
    
    This is the simplest possible graph - a single node that processes
    messages and returns a response.
    """
    
    model = ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0.7,
    )
    
    def chatbot_node(state: ChatState) -> ChatState:
        """
        The chatbot node - processes messages and generates a response.
        
        Args:
            state: Current state containing the conversation messages
            
        Returns:
            Updated state with the assistant's response appended
        """
        response = model.invoke(state["messages"])
        return {"messages": [response]}
    
    # Create the graph
    graph_builder = StateGraph(ChatState)
    
    # Add the chatbot node
    graph_builder.add_node("chatbot", chatbot_node)
    
    # Define the edges
    graph_builder.add_edge(START, "chatbot")
    graph_builder.add_edge("chatbot", END)
    
    # Add memory for conversation persistence across invocations
    memory = MemorySaver()
    
    # Compile the graph
    graph = graph_builder.compile(checkpointer=memory)
    
    return graph


# Create a singleton instance
chatbot_graph = create_chatbot_graph()
