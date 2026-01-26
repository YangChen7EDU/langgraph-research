"""
FastAPI application for the simple chatbot.

This module provides REST API endpoints to interact with the LangGraph chatbot.
"""

import uuid
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, AIMessage

from graph import chatbot_graph


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    yield


app = FastAPI(
    title="Simple Chatbot API",
    description="A simple conversational chatbot built with LangGraph",
    version="1.0.0",
    lifespan=lifespan,
)


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str = Field(..., description="The user's message")
    thread_id: str | None = Field(
        default=None, 
        description="Thread ID for conversation continuity. If not provided, a new thread will be created."
    )


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str = Field(..., description="The assistant's response")
    thread_id: str = Field(..., description="Thread ID for this conversation")


class ThreadHistoryResponse(BaseModel):
    """Response model for conversation history."""
    thread_id: str
    messages: list[dict]


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "Simple Chatbot API",
        "description": "A LangGraph-powered chatbot with conversation memory",
        "endpoints": {
            "POST /chat": "Send a message and get a response",
            "GET /history/{thread_id}": "Get conversation history",
            "GET /health": "Health check",
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a message to the chatbot and receive a response.
    
    The chatbot maintains conversation history per thread_id, allowing
    for multi-turn conversations with context.
    """
    thread_id = request.thread_id or str(uuid.uuid4())
    
    config = {"configurable": {"thread_id": thread_id}}
    
    try:
        result = chatbot_graph.invoke(
            {"messages": [HumanMessage(content=request.message)]},
            config=config,
        )
        
        ai_message = result["messages"][-1]
        
        return ChatResponse(
            response=ai_message.content,
            thread_id=thread_id,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/history/{thread_id}", response_model=ThreadHistoryResponse)
async def get_history(thread_id: str):
    """
    Get the conversation history for a specific thread.
    
    This demonstrates how LangGraph's checkpointer maintains state
    across multiple invocations.
    """
    config = {"configurable": {"thread_id": thread_id}}
    
    try:
        state = chatbot_graph.get_state(config)
        
        if state.values is None or "messages" not in state.values:
            raise HTTPException(status_code=404, detail="Thread not found")
        
        messages = []
        for msg in state.values["messages"]:
            if isinstance(msg, HumanMessage):
                messages.append({"role": "user", "content": msg.content})
            elif isinstance(msg, AIMessage):
                messages.append({"role": "assistant", "content": msg.content})
        
        return ThreadHistoryResponse(
            thread_id=thread_id,
            messages=messages,
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
