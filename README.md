# AI Engineering

Small, runnable examples for LLM applications, LangChain, LangGraph, embeddings, retrieval-augmented generation (RAG), and structured data.

## Setup

Use Python 3.11 and the single virtual environment at the repository root:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
```

Add credentials to the root `.env` file as needed. Keep this file private and never commit it.

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
HF_TOKEN=your_hugging_face_token
DATABASE_URL=postgresql://user:password@localhost:5432/database
```

`GROQ_API_KEY` is used by the Groq-backed LLM examples. `TAVILY_API_KEY` is needed for web search in the agent example. `DATABASE_URL` is optional and enables PostgreSQL-backed checkpoints; without it, the checkpointer example uses in-memory storage. Hugging Face model downloads may work without `HF_TOKEN`; set one if your account or model access requires it.

Run commands below from the repository root after activating `.venv`, unless noted. Some examples download models on first run and require network access.

## Examples

### 1. Tool-using agent — `agent/agent.py`

Combines a Groq chat model with a Tavily web-search tool and a sample weather tool (the weather result is hard-coded). Start a conversation and enter `q` to quit.

```bash
python agent/agent.py
```

Requires `GROQ_API_KEY` and `TAVILY_API_KEY`.

### 2. Streaming chatbot — `chatbot/chatbot.py`

Runs an interactive Groq chatbot with streaming output, a short input limit, bounded conversation history, summarization, and token-usage estimates. Enter `q` to quit.

```bash
python chatbot/chatbot.py
```

Requires `GROQ_API_KEY`.

### 3. Conversation checkpoints — `checkpointers/checkpointers.py`

Shows LangGraph conversation memory and summarization. Uses in-memory checkpoints by default; when `DATABASE_URL` is set, uses PostgreSQL checkpoints instead. Enter `ch` to switch the conversation thread and `q` to quit.

```bash
python checkpointers/checkpointers.py
```

Requires `GROQ_API_KEY`. PostgreSQL mode also requires a reachable database and `DATABASE_URL`.

### 4. Semantic similarity — `embedding/embedding.py`

Embeds a sample query and a list of sentences with `all-MiniLM-L6-v2`, then prints the closest match. The model is downloaded on first run.

```bash
python embedding/embedding.py
```

No API key is normally needed.

### 5. Draft-and-review graph — `graph/article_writer.py`

Uses a LangGraph workflow to draft a short paragraph, score it, and revise it based on feedback, up to three drafts.

```bash
python graph/article_writer.py
```

Requires `GROQ_API_KEY`.

### 6. Conditional graph edges — `graph/conditional_edge.py`

Demonstrates a LangGraph conditional loop that applies arithmetic operations until its stopping condition is met.

```bash
python graph/conditional_edge.py
```

No API key is needed.

### 7. Basic state graph — `graph/graph_concept.py`

Demonstrates a simple stateful graph that writes and scores an essay state.

```bash
python graph/graph_concept.py
```

No API key is needed.

### 8. Multi-agent delegation — `multi_agent_system/multi_agent.py`

Routes a sample fruit question through a main agent to specialized fruit and vegetable agents. The agents use small local fact dictionaries.

```bash
python multi_agent_system/multi_agent.py
```

Requires `GROQ_API_KEY`.

### 9. Chat prompt template — `prompt-template/chat_prompt_template.py`

Shows a chat prompt with a system instruction, prior conversation history, and input, using an LLM as an English-to-Hindi translator.

```bash
python prompt-template/chat_prompt_template.py
```

Requires `GROQ_API_KEY`.

### 10. Structured LLM output — `prompt-template/prompt_template.py`

Requests structured user information from an LLM and validates the response against a Pydantic model.

```bash
python prompt-template/prompt_template.py
```

Requires `GROQ_API_KEY`.

### 11. Pydantic validation — `pydantic/pydantic_validation.py`

Demonstrates field constraints and type coercion for a small user model.

```bash
python pydantic/pydantic_validation.py
```

No API key is needed.

### 12. PDF question answering (RAG) — `rag/rag.py`

Loads `rag/human_disease_and_symtoms.pdf`, splits and embeds its contents, saves vectors in a local Chroma store, retrieves relevant chunks, and asks a Groq model to answer from that context. This is a learning example, not medical advice.

Run this example from its directory so its relative PDF and Chroma paths resolve correctly:

```bash
cd rag && python rag.py
```

Requires `GROQ_API_KEY`. The embedding model is downloaded on first run. The local vector store is generated under `rag/chroma/`.

### 13. Zero-shot text classification — `sentiment-analysis/sentiment_analysis.py`

Uses a Hugging Face zero-shot classifier to categorize entered text as finance, health, or entertainment. The model is downloaded on first run.

```bash
python sentiment-analysis/sentiment_analysis.py
```

No API key is normally needed.
