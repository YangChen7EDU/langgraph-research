# 01 - Simple Chatbot

A basic conversational chatbot demonstrating the fundamental concepts of LangGraph.

## Learning Objectives

- **StateGraph**: The core abstraction for building graph-based applications
- **State**: How to define and manage shared state across nodes
- **Nodes**: Functions that process and update state
- **Edges**: How to connect nodes to define execution flow
- **Checkpointer**: Persisting conversation state across invocations

## Architecture

```
┌─────────┐     ┌──────────┐     ┌─────────┐
│  START  │ ──► │ chatbot  │ ──► │   END   │
└─────────┘     └──────────┘     └─────────┘
```

This is the simplest possible LangGraph - a single node that:
1. Receives user messages
2. Calls the LLM
3. Returns the response

## Key Concepts Explained

### 1. State Definition (`state.py`)

```python
class ChatState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
```

- `TypedDict` defines the structure of our state
- `Annotated` with `add_messages` tells LangGraph to **append** new messages instead of replacing

### 2. Graph Construction (`graph.py`)

```python
# Create the graph builder
graph_builder = StateGraph(ChatState)

# Add a node (name, function)
graph_builder.add_node("chatbot", chatbot_node)

# Connect nodes with edges
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# Compile with a checkpointer for memory
graph = graph_builder.compile(checkpointer=memory)
```

### 3. Node Function

```python
def chatbot_node(state: ChatState) -> ChatState:
    response = model.invoke(state["messages"])
    return {"messages": [response]}  # Returns state updates
```

- Receives current state
- Returns a **partial state update** (only the fields to update)

### 4. Memory with Checkpointer

```python
memory = MemorySaver()
graph = graph_builder.compile(checkpointer=memory)

# Each invocation uses a thread_id to maintain separate conversations
config = {"configurable": {"thread_id": "user-123"}}
graph.invoke({"messages": [...]}, config=config)
```

## Project Structure

```
01-simple-chatbot/
├── README.md       # This file
├── state.py        # State definition
├── graph.py        # LangGraph definition
└── main.py         # FastAPI application
```

## Running the Example

```bash
# From the project root
cd 01-simple-chatbot

# Make sure you have set OPENAI_API_KEY in .env
# Run the server
uv run uvicorn main:app --reload --port 8000
```

## API Endpoints

### POST /chat
Send a message and receive a response.

```bash
# Start a new conversation
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello! My name is Alice."}'

# Response:
# {"response": "Hello Alice! Nice to meet you...", "thread_id": "abc-123"}

# Continue the conversation (using the thread_id)
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is my name?", "thread_id": "abc-123"}'

# Response:
# {"response": "Your name is Alice!", "thread_id": "abc-123"}
```

### GET /history/{thread_id}
Retrieve conversation history.

```bash
curl http://localhost:8000/history/abc-123
```

### GET /health
Health check endpoint.

## Try It Out

1. Start the server
2. Open http://localhost:8000/docs for interactive Swagger UI
3. Try sending messages with and without `thread_id` to see how memory works

## Next Steps

Move on to [02-tool-calling-agent](../02-tool-calling-agent/) to learn how to give your agent the ability to use tools!
