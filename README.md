# LangGraph Research

A collection of practical LangGraph examples to help you understand graph-based AI agent workflows.

## What is LangGraph?

[LangGraph](https://github.com/langchain-ai/langgraph) is a library built on top of LangChain for building **stateful, multi-actor applications with LLMs**. It extends the LangChain Expression Language (LCEL) with the ability to coordinate multiple chains (or actors) across multiple steps of computation in a cyclic manner.

### Key Concepts

| Concept | Description |
|---------|-------------|
| **StateGraph** | The core abstraction - a graph where nodes are functions and edges define the flow |
| **State** | A shared data structure (typically TypedDict) that flows through the graph |
| **Node** | A function that takes the current state and returns updates to the state |
| **Edge** | Connections between nodes that define the execution flow |
| **Conditional Edge** | Edges that route to different nodes based on the current state |
| **Checkpointer** | Persistence layer for saving and resuming graph state |

### Why LangGraph?

1. **Cycles & Loops** - Unlike DAG-based chains, LangGraph supports cycles, essential for agent loops
2. **Fine-grained Control** - Full control over application flow and state
3. **Persistence** - Built-in support for saving and resuming state (human-in-the-loop)
4. **Streaming** - First-class support for streaming both tokens and intermediate states
5. **Debugging** - Easy to visualize and debug complex agent workflows

### LangGraph vs LangChain

```
LangChain LCEL:  Input → Chain1 → Chain2 → Chain3 → Output  (Linear/DAG)

LangGraph:       ┌─────────────────────────┐
                 │                         │
                 ▼                         │
              [Agent] ──► [Tool] ──► [Evaluate] ──► Done?
                 ▲                         │        │
                 │                         │        ▼
                 └─────────────────────────┘      Output
                        (Cycles allowed!)
```

## Project Structure

This repository contains 6 progressive examples:

| # | Project | Description | Key Concepts |
|---|---------|-------------|--------------|
| 01 | [simple-chatbot](./01-simple-chatbot/) | Basic conversational chatbot with memory | StateGraph, Nodes, Edges, State Management |
| 02 | [tool-calling-agent](./02-tool-calling-agent/) | Agent that can use external tools | Tool Binding, Conditional Edges, Agent Loop |
| 03 | [multi-agent-collaboration](./03-multi-agent-collaboration/) | Multiple agents working together | Subgraphs, Agent Communication, Task Distribution |
| 04 | [human-in-the-loop](./04-human-in-the-loop/) | Workflow with human approval steps | Interrupts, Checkpoints, State Persistence |
| 05 | [rag-agent](./05-rag-agent/) | Retrieval-augmented generation agent | Retrieval Nodes, Document Processing, Adaptive RAG |
| 06 | [plan-and-execute](./06-plan-and-execute/) | Complex task planning and execution | Dynamic Planning, Task Decomposition |

## Getting Started

### Prerequisites

- Python 3.11+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip
- OpenAI API key

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/langgraph-research.git
cd langgraph-research

# Install dependencies with uv
uv sync

# Or with pip
pip install -e .

# Set up environment variables
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### Running Examples

Each example is a standalone FastAPI application:

```bash
# Navigate to an example directory
cd 01-simple-chatbot

# Run the FastAPI server
uv run uvicorn main:app --reload --port 8000

# Or without uv
python -m uvicorn main:app --reload --port 8000
```

Then visit `http://localhost:8000/docs` for the interactive API documentation.

## Tech Stack

- **[LangGraph](https://github.com/langchain-ai/langgraph)** - Graph-based agent orchestration
- **[LangChain](https://github.com/langchain-ai/langchain)** - LLM application framework
- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern Python web framework
- **[uv](https://github.com/astral-sh/uv)** - Fast Python package manager

## License

MIT
