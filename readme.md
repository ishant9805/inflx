# AutoStream AI Agent

A stateful, RAG-powered conversational agent that converts user intent into qualified leads by combining intent detection, knowledge retrieval, and controlled tool execution.

Built using LangGraph and Gemini to simulate a real-world AI sales workflow.

---

## State Schema

```python
state = {
  "user_input": str,

  "intent": str,  # greeting | inquiry | high_intent

  "name": str | None,
  "email": str | None,
  "platform": str | None,

  "stage": str,  # normal | collecting | completed

  "response": str
}
```

## Project Structure

```
nodes/     → business logic (graph execution units)
services/  → external systems (LLM, embeddings)
tools/     → side effects (lead capture)
graph/     → orchestration
scripts/   → one-time utilities (ingest)
static/    → frontend UI
```

---

## How to Run Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set your API key

```bash
# Windows
set GEMINI_API_KEY=your_key_here

# Mac/Linux
export GEMINI_API_KEY=your_key_here
```

### 3. Ingest the knowledge base

```bash
python scripts/ingest.py
```

This loads `data/knowledge_base.md`, chunks it, generates embeddings, and saves a FAISS vectorstore to `data/vectorstore/`.

### 4. Start the server

```bash
uvicorn app.server:app --reload
```

Open `http://localhost:8000` in your browser.

### 5. (Optional) CLI mode

```bash
python main.py
```

---

## Architecture

## LLM Usage Design

* LLM is used strictly for:

  * Intent classification
  * Entity extraction
  * Response generation

* All control logic (routing, state transitions, tool execution) is handled deterministically in code

* Prompts are constrained to produce structured outputs, reducing ambiguity and improving reliability


### Why LangGraph?

LangGraph was chosen over AutoGen because this agent has a **clearly defined, linear-with-branching flow** rather than a multi-agent conversation loop. LangGraph models the agent as a directed graph where each node is a pure function that receives and returns state — making it easy to reason about, test, and extend. AutoGen is better suited for scenarios where multiple autonomous agents negotiate with each other; here, there is one agent with deterministic routing logic.
A lightweight FAISS vector store is used for fast local retrieval given the small, static knowledge base.
### State Management

State is a typed dictionary (`AgentState`) that travels through the graph unchanged except by explicit node updates. Each node receives the full state and returns a partial or full update — no hidden side effects. The graph is stateless at the framework level; conversational memory is maintained in the FastAPI server layer by storing the latest `AgentState` per `session_id` in an in-memory dictionary, carried across turns by returning the session ID to the client.

### Graph Flow

```
user_input
    │
    ▼
intent_extractor  →  classifies intent, extracts name/email/platform
    │
    ▼
state_updater     →  sets stage = "collecting" if high_intent
    │
    ▼
  router
  ├── stage == "collecting"  →  lead_collection  →  asks for missing fields / captures lead
  ├── intent == "inquiry"    →  rag_node          →  retrieves context, answers grounded
  └── intent == "greeting"   →  small_talk        →  friendly response
```

## Robustness Considerations

* Handles partial user inputs (e.g., name + platform in one message)
* Validates user inputs such as email before proceeding
* Prevents mixing of plan details in RAG responses
* Ensures consistent behavior across multi-turn conversations


---

## WhatsApp Deployment via Webhooks

To deploy this agent on WhatsApp using the **WhatsApp Business Cloud API** (Meta):

1. **Register a webhook** in the Meta Developer Console pointing to a public endpoint on your server, e.g. `POST /webhook/whatsapp`.

2. **Verify the webhook** by handling the `GET /webhook/whatsapp` request Meta sends on registration — return the `hub.challenge` value when the token matches.

3. **Receive messages** — Meta sends a JSON payload to your webhook on each incoming message. Extract the sender's phone number and message text from the payload.

4. **Map to session** — use the sender's phone number as the `session_id` to load and persist `AgentState`, giving each WhatsApp user their own persistent conversation.

5. **Run the graph** — pass the extracted message into `graph.invoke(...)` exactly as the existing `/chat` endpoint does.

6. **Reply via the API** — call the WhatsApp Cloud API (`POST /messages`) with your access token to send the agent's response back to the user.

7. **Host publicly** — deploy on a cloud provider (Railway, Render, AWS) with HTTPS, as Meta requires a valid SSL endpoint.

This requires no changes to the core graph logic — only a new FastAPI route that translates between WhatsApp's webhook format and the existing `AgentState` interface. This design cleanly separates transport (WhatsApp) from core agent logic, enabling reuse across multiple channels.

## Key Capabilities

* **Intent-Aware Conversation Flow**

  * Classifies user intent into greeting, inquiry, and high-intent actions
  * Dynamically transitions from Q&A to lead capture

* **Retrieval-Augmented Generation (RAG)**

  * Answers product questions using a local knowledge base
  * Prevents hallucinations by grounding responses in retrieved context

* **Stateful Multi-Turn Interaction**

  * Maintains conversation memory across turns
  * Supports progressive information collection (name, email, platform)

* **Deterministic Tool Execution**

  * Lead capture is triggered only after all required fields are collected
  * Ensures no premature or invalid tool calls

* **Domain-Aware Responses**

  * Rejects out-of-scope queries gracefully
  * Focused strictly on AutoStream-related information
