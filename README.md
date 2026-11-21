## Environment Setup

1. Download & Install VS Code
2. Install Python Interpreter
3. Check if Python Installed via CLI
4. Create python virtual environment

virtual environment -> isolated python environment for particular project
python -m venv .venv
source .venv/bin/activate
exit -> to exit from virtual environment

## ChatBot

With AI tools what we do is ask our query directly.

Connecting Our Chatbot to an LLM

Our app makes an intermediate layer between them.

### Fundamentals

Generally,
You <-> ChatGPT

Now,
You <-> Your Program <-> ChatGPT

What is AI Engineering ?
Your App + LLMs = AI Native Application
Building AI Native Application is "AI Engineering"
Hot Role in Market

ML Engineer vs AI Engineer:

ML Engineer: Build & Train Models, Works from Scratch,
Math-heavy & research-focused, Design, trains and improves
models

AI Engineer: Uses pre-trained models, Builds smarter apps,
Integrates into real projects, Adds AI-powered features

Simply,
ML Engineers build & train models
AI Engineers uses models

NLP - Natural Language Processing:
The goal of NLP is to enable computer understand natural
human language and make them converse with human using various algorithms and architectures.

Computer -- generates --> Human Language
Human Language -- understands --> Computer

RNN -> Transformers --- Powers today's AI chatbots

LM -> Language Model - understands and generates language

LLM -> Large Language Model:
Trained on massive amount of data

LMM -> Large Multimodal Model:
Addition to text it can work with other formats:
Audio, Video, Images

--

What does an LLM Actually Do ?

generates most appropriate next word in sentence or response

Token & Tokenization
Token IDs
Next Token Prediction -> Append & Repeat
One Token & at a time in a loop

Popular

### Hugging Face

Github is For ?
Open source hub for code.
1. Publish Projects
2. Collab on code
3. Work together
4. Open source Projects

So, is Hugging Face.

Anyone can take a model they have trained and publish it here. And, can share it with similar interest people.

Purpose of Hugging Face: Share, Find, Improve -> Models, Datasets, Spaces

Find -> Download -> Improve -> Train -> Publish -> Share ----
|                                                            |
|                                                            |   _____________________________________________________________|

==> Parameters & Libraries:
Fewer Parameters: Smaller Models, Fewer Resources but, Lower Capacity
Libraries: Relevant libraries. PyTorch, TenserFlow, Transformers

==> Llama on Hugging Face:
can be same underlying model.
Different number of parameters.

==> Identifier & Model Card:
You need name to use the model and download it.

From model card you can find:
What is the model for and is
Who created
How it was trained
Datasets used
Benchmarks

Inference providers -> Test it right here.
Hugging Face guides you to use whatever model there.

Hugging face is important place for collaboration and models.

Commercial Model:
User -> Anthropic -> Sonnet
User -> OpenAI -> GPT 6.0

Open Source Models:
You have two options:
1. You own hardware -> Run it locally. On-Premise. Use it directly.
2. Use a provider -> They host it. You call it. Deployed on their hardware.

Mostly, we use provider open source model. As mostly, we dont have infrastructure
capacity to run open source models - But, you can.

So, what we will do ?
Open source provider -> Groq(Others are Llama, Qwen, Mistral, Gemma)

Why Groq ?
A generous Free Tier
Real-word projects -> Reasonable Pricing
Affordable at Scale

Create Account & Generate API key from Groq Console:
Playground try models directly.

Free Tier - Rate Limits:
There are limits on requests and tokens usage at a regular intervals.

What is an API ?
Application Programming interface where client can send requests, get it processed by server and receive a expected
response.

You rarely call APIs directly !!

I. The manual way:
1. import requests
2. Build an HTTP requests
3. Add your API key
4. Send it
5. Parse the response

II. Better, Standard Approach -> Wrapper:
Wrapper is a software which sits around another software which makes easier to interact with that software

That wrapper in our case is -> Groq

Groq's Own Wrapper -> Python Library
Really simple and easy to implement.

Similarly,
OpenAI has SDK.
LangChain -> Library

Why not call the API directly ?
- Simplification
- Less Errors
- Abstraction
- Standardization

Wrappers: Dont re-invent the wheel.

We can use OpenAI wrappers and can do API request to other
provider(groq) in some cases.

OpenAI Wrapper --- X ---> OpenAI Servers APIs
               ---------> Groq Servers APIs

### ChatBot Development

Install openai & dotenv

llm.chat.completions.create

where,
chat = we want to use chat interface to communicate with LLM
completions = The model completes text, one token at a time
create = trigger that sends request

response.choices[0].message.content

where,
choices[0] = it may be possible that there are more than one response choices.
message.content = content of message from llm response

role: "user"
content: "hello"

where,
role = who is sending message ?
content = message content












