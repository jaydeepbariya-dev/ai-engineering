# AI Engineering Learning Notes

A beginner-friendly collection of notes and a small chatbot project for learning how large language models (LLMs) are used in real applications.

> **AI engineering** means combining application code with a pre-trained AI model to build useful features. It is different from training a model from scratch.

## Table of Contents

- [What You Will Learn](#what-you-will-learn)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [How the Chatbot Works](#how-the-chatbot-works)
- [Core AI Concepts](#core-ai-concepts)
- [Hugging Face](#hugging-face)
- [Using an AI Provider](#using-an-ai-provider)
- [APIs and SDKs](#apis-and-sdks)
- [Chatbot Code Explained](#chatbot-code-explained)
- [Security Checklist](#security-checklist)
- [Next Improvements](#next-improvements)
- [Useful Commands](#useful-commands)

## What You Will Learn

- Set up Python and an isolated virtual environment
- Understand AI, machine learning, NLP, and AI engineering
- Learn how language models create text
- Use Hugging Face to discover models
- Connect an application to Groq using the OpenAI-compatible Python SDK
- Keep API keys safe with environment variables
- Improve a basic chatbot in small steps

## Project Structure

```text
ai-engineering/
├── README.md
├── .gitignore
├── .venv/                 # Local Python environment (not committed)
└── chatbot/
    ├── chatbot.py         # Sends a prompt to Groq and prints the reply
    └── .env               # Stores GROQ_API_KEY (not committed)
```

## Quick Start

### 1. Check Python

```bash
python3 --version
```

If Python is not installed, download it from [python.org](https://www.python.org/) or install it using a package manager.

### 2. Create a virtual environment

A virtual environment keeps this project's Python packages separate from other projects.

```bash
python3 -m venv .venv
```

Activate it:

**macOS or Linux**

```bash
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

You should see `(.venv)` at the beginning of your terminal prompt. Deactivate it when finished:

```bash
deactivate
```

### 3. Install packages

```bash
python -m pip install --upgrade pip
python -m pip install openai python-dotenv
```

### 4. Add a Groq API key

1. Create an account in the [Groq Console](https://console.groq.com/).
2. Open the API keys section.
3. Create a key.
4. Create `chatbot/.env`:

```dotenv
GROQ_API_KEY=your_api_key_here
```

Never place a real API key directly in Python code or commit it to Git.

### 5. Run the chatbot

From the project root:

```bash
python chatbot/chatbot.py
```

Example:

```text
Ask Something: Explain an API in simple words
An API lets one application ask another application for a service or data.
```

## How the Chatbot Works

The chatbot adds a small application layer between you and the AI provider:

```text
You -> chatbot.py -> Groq API -> AI model -> chatbot.py -> You
```

The request flow is:

1. The program asks you to enter text.
2. It sends the text to an AI model.
3. The model predicts a useful response.
4. The program extracts the response text.
5. The program prints the result.

## Core AI Concepts

### AI engineering and machine learning

| Role | Main work |
|---|---|
| ML engineer | Builds, trains, and improves models |
| AI engineer | Uses existing models and connects them to applications |

An ML engineer may work on training a model from raw data. An AI engineer can use that model to build a chatbot, search feature, assistant, or other product.

### Natural Language Processing (NLP)

**Natural Language Processing (NLP)** helps computers understand, summarize, translate, and generate human language.

Examples of NLP tasks include:

- Sentiment analysis: "This movie was excellent!" → Positive
- Translation: English text → Spanish text
- Summarization: A long article → A short summary
- Chat: A question → A helpful answer

Older NLP systems often used models such as recurrent neural networks (RNNs). Modern chatbots usually use transformer-based models.

### Language models

A **language model (LM)** learns patterns in language and predicts likely words or text.

A **large language model (LLM)** is a language model trained on very large collections of text. It can:

- Answer questions
- Explain concepts
- Write code
- Summarize documents
- Follow instructions

An LLM does not search for a memory of an exact answer. It uses learned patterns to predict the next piece of text.

### Multimodal models

A **large multimodal model (LMM)** can understand or generate more than one type of information.

For example, a model may accept:

- Text
- Images
- Audio
- Video

The chatbot in this project currently uses text only.

## What an LLM Actually Does

An LLM creates text one **token** at a time.

```text
Input: "The sky is"

Step 1: predict "blue"
Step 2: append "blue"
Step 3: predict "and"
Step 4: append "and"
Continue until the response is complete.
```

### Tokens and tokenization

**Tokenization** splits text into small pieces before the model processes it. A token is not always exactly one word.

For example:

```text
"chatbot" -> possibly ["chat", "bot"]
```

The exact tokens depend on the model's tokenizer.

The model converts tokens into IDs, predicts the next token, converts it back into text, and repeats the process. Requests and responses may be charged or limited by token usage.

## Hugging Face

Hugging Face is a community platform for sharing and discovering:

- AI models
- Training datasets
- Model demos called Spaces
- Example code and documentation

Think of it as GitHub for machine learning:

```text
GitHub -> developers share code
Hugging Face -> developers share models, datasets, and AI demos
```

### What to check on a model card

A Hugging Face model card can tell you:

- What the model is designed to do
- Which organization or person created it
- How it was trained
- Which datasets were used
- Benchmark results
- Allowed uses and important limitations

Always read the model card and license before using a model in a project.

### Parameters

Model parameters are learned values inside a model.

- Fewer parameters: usually less memory and lower cost
- More parameters: may have more knowledge and stronger capabilities
- Speed and output quality also depend on the provider and hardware

A model name does not guarantee that every version has the same size or behavior. For example, Llama model families may offer variants with different parameter counts.

## Using an AI Provider

You can run open-source models in two ways:

### Run them locally

Your own computer or server performs the work.

**Advantages**

- Data can remain on your hardware
- No provider API usage fee

**Trade-offs**

- Requires enough memory, storage, and processing power
- Large models can be slow on normal laptops

### Use a hosted provider

A provider runs the model on its hardware. You send a request through an API.

Examples include providers for models such as Llama, Qwen, Mistral, and Gemma.

This project uses **Groq** because it provides an OpenAI-compatible API and hosted models. Provider features, model names, and free-tier limits can change, so check the provider's current documentation.

## APIs and SDKs

### What is an API?

An **API** is a defined way for one application to communicate with another application.

```text
chatbot.py -> API request -> AI provider
AI provider -> API response -> chatbot.py
```

An API usually includes a URL, authentication information, and a request format.

### API key

An API key identifies or authenticates the application making the request.

Treat an API key like a password:

- Store it in `.env`
- Never publish it in screenshots or source code
- Revoke and replace it if it is exposed
- Rotate keys used in shared environments

### SDK or wrapper

You can call an API with a low-level HTTP library, but an SDK is usually easier:

- Provides ready-made classes and functions
- Handles request formatting
- Handles response parsing
- Reduces repetitive code
- Makes code easier to maintain

The project uses the OpenAI Python SDK with Groq's OpenAI-compatible API URL.

```python
llm = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)
```

Changing `base_url` allows the SDK to connect to a compatible provider instead of calling a provider-specific HTTP API manually.

## Chatbot Code Explained

The main request is:

```python
response = llm.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": "What is an API?"}
    ],
)
```

### What each part does

| Part | Meaning |
|---|---|
| `chat.completions` | Uses the chat completion interface |
| `create` | Sends the request and creates a completion |
| `model` | Selects the model |
| `messages` | Sends the conversation messages |
| `role` | Identifies who wrote the message |
| `content` | Contains the message text |

### Roles

Common chat roles are:

- `system`: Gives general behavior or instructions to the model
- `user`: Contains the human's message
- `assistant`: Contains a previous AI response

Example conversation payload:

```python
messages = [
    {"role": "system", "content": "You are a helpful Python tutor."},
    {"role": "user", "content": "What is a variable?"},
]
```

The current chatbot sends only a `user` message, so it has no memory of earlier questions.

### Reading the response

```python
response.choices[0].message.content
```

- `choices` may contain one or more generated responses
- `[0]` selects the first choice
- `message.content` contains the text answer

Example:

```python
def bot(message):
    response = llm.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": message}],
    )
    return response.choices[0].message.content
```

## Security Checklist

- [ ] Add `.env` and `.venv` to `.gitignore`
- [ ] Create a separate API key for each project
- [ ] Never commit API keys
- [ ] Check provider usage and rate limits
- [ ] Do not send private or sensitive data to an external model
- [ ] Validate and sanitize data in production applications
- [ ] Rotate an API key immediately if it is exposed

## Next Improvements

### 1. Add conversation memory

Store previous messages and send them with every new prompt:

```python
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "My name is Jaydeep."},
    {"role": "assistant", "content": "Nice to meet you, Jaydeep."},
    {"role": "user", "content": "What is my name?"},
]
```

### 2. Add an interactive loop

Allow multiple questions in one run:

```python
while True:
    question = input("You: ")

    if question.lower() in {"exit", "quit"}:
        break

    print("Bot:", bot(question))
```

### 3. Add a system prompt

Set the assistant's personality and behavior:

```python
messages = [
    {"role": "system", "content": "Answer clearly for a beginner."},
    {"role": "user", "content": "Explain vector databases."},
]
```

### 4. Add error handling

Use clear messages for missing keys, network problems, rate limits, and invalid model names.

### 5. Build toward a complete AI application

Possible next steps include:

- A chat interface
- Streaming responses
- Conversation history
- Retrieval-Augmented Generation (RAG)
- Function calling or tools
- Prompt templates
- Tests and usage logging

## Useful Commands

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate on macOS/Linux
source .venv/bin/activate

# Activate on Windows PowerShell
.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install openai python-dotenv

# Run the chatbot
python chatbot/chatbot.py

# Leave the virtual environment
deactivate
```
