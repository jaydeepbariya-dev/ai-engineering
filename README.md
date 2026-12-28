# AI Engineering Learning Projects

A hands-on path through 10 projects, ordered from core LLM applications to
stateful workflows and multi-agent systems. Each project is a small example to
run, inspect, and revisit; it is not intended as a production-ready application.

## Learning path

| # | Project | What to explore | Example |
|---|---|---|---|
| 1 | Chatbot | Groq chat, streaming responses, tokenization, conversation context, summarization, token budgets, and cost estimates. | [`projects/01-chatbot/chatbot.py`](projects/01-chatbot/chatbot.py) |
| 2 | Classifier | Local Hugging Face zero-shot classification using an NLI model and candidate labels. | [`projects/02-classifier/sentiment_analysis.py`](projects/02-classifier/sentiment_analysis.py) |
| 3 | Embeddings | Sentence Transformers vectors, cosine similarity, and a small semantic-search example. | [`projects/03-embeddings/embedding.py`](projects/03-embeddings/embedding.py) |
| 4 | RAG | Load a PDF, split its text, embed and store chunks in Chroma, retrieve context, and answer with a grounded prompt. | [`projects/04-rag/rag.py`](projects/04-rag/rag.py) |
| 5 | Agents | A LangChain agent with Tavily web search and a custom weather tool. | [`projects/05-agents/agent.py`](projects/05-agents/agent.py) |
| 6 | Structured output | Prompt templates, model output structured with Pydantic, and Pydantic validation. | [`projects/06-structured-output/`](projects/06-structured-output/) |
| 7 | Memory | In-memory and PostgreSQL checkpointer concepts and conversation thread configuration. | [`projects/07-memory/checkpointers.py`](projects/07-memory/checkpointers.py) |
| 8 | Middleware | Automatic conversation summarization with LangChain middleware. This example is combined with the memory project. | [`projects/08-middleware/README.md`](projects/08-middleware/README.md) |
| 9 | LangGraph | Stateful graphs, conditional edges, and a draft-review-revise writing loop. | [`projects/09-langgraph/`](projects/09-langgraph/) |
| 10 | Multi-agent | A supervisor agent delegating questions to specialist agents and tools. | [`projects/10-multi-agent/multi_agent.py`](projects/10-multi-agent/multi_agent.py) |

The examples build on one another: start with the chatbot, then move through
classification and retrieval before exploring agents, persistence, workflows,
and delegation.

## Local setup

Use **Python 3.11.8** and create one virtual environment at the repository root.
Install Python 3.11.8 before running the commands below. Check the version first:

```bash
python3.11 --version
```

It should print `Python 3.11.8`. On Windows, use `py -3.11 --version`.

### macOS and Linux

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
```

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Add credentials needed by the examples to the **single root `.env` file**:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
HF_TOKEN=your_hugging_face_token
DATABASE_URL=postgresql://user:password@localhost:5432/database
```

Only `GROQ_API_KEY` is needed for Groq-backed examples; the agent also uses
`TAVILY_API_KEY`. `HF_TOKEN` is optional for public model downloads. The current memory script
attempts a PostgreSQL connection, so it needs a reachable database and
`DATABASE_URL`. Keep `.env` private; `.env.example` contains placeholders
only. The examples load the root environment file; no project-specific `.env`
files are needed.

## Run a project

Run commands from the repository root after activating `.venv`, except for RAG,
which uses local file paths relative to its project directory.

```bash
python projects/01-chatbot/chatbot.py
python projects/02-classifier/sentiment_analysis.py
python projects/03-embeddings/embedding.py
python projects/05-agents/agent.py
python projects/06-structured-output/prompt-templates/chat_prompt_template.py
python projects/06-structured-output/prompt-templates/prompt_template.py
python projects/06-structured-output/pydantic/pydantic_validation.py
python projects/07-memory/checkpointers.py
python projects/09-langgraph/graph_concept.py
python projects/09-langgraph/conditional_edge.py
python projects/09-langgraph/article_writer.py
python projects/10-multi-agent/multi_agent.py
```

Run RAG from its project folder so the PDF and local Chroma paths resolve:

```bash
cd projects/04-rag
python rag.py
```

Some projects call hosted APIs or download models on first run. The memory
example includes in-memory and PostgreSQL checkpointer setup, but its current
constructor/checkpointer wiring needs a code fix before the script can run
successfully. It is documented here for study and left unchanged to preserve
the requested no-Python-changes scope.

## Repository structure

```text
.
├── projects/
│   ├── 01-chatbot/
│   ├── 02-classifier/
│   ├── 03-embeddings/
│   ├── 04-rag/
│   ├── 05-agents/
│   ├── 06-structured-output/
│   │   ├── prompt-templates/
│   │   └── pydantic/
│   ├── 07-memory/
│   ├── 08-middleware/
│   ├── 09-langgraph/
│   └── 10-multi-agent/
├── .env.example
├── requirements.txt
└── README.md
```

The root `.env` and `.venv/` are local-only and ignored by Git. Model caches and
generated Chroma data are local artifacts, not source files.
