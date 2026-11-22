import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env
load_dotenv()

# Read API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# Initialize LLM client
llm = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

# Initialize token counter
total_token_count = 0

# Conversation history
messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful assistant. Your name is Marich. "
            "Introduce yourself in your first response. "
            "Give short and meaningful answers."
        ),
    }
]


def bot(message):
    global total_token_count

    # Add user message to conversation history
    messages.append({"role": "user", "content": message})

    try:
        response = llm.chat.completions.create(
            model="openai/gpt-oss-20b", messages=messages
        )

        # Extract assistant response
        response_text = response.choices[0].message.content

        # Add assistant response to conversation history
        messages.append({"role": "assistant", "content": response_text})

        # Update total token usage
        if response.usage:
            total_token_count += response.usage.total_tokens

        return response_text

    except Exception as error:
        print(f"Error communicating with LLM: {error}")
        return "Sorry, something went wrong while contacting the AI."


def chat():
    while True:
        user_input = input("Ask something (type 'q' to terminate): ").strip()

        if user_input.lower() == "q":
            print("Good luck!")
            break

        if not user_input:
            print("Please enter a message.")
            continue

        bot_answer = bot(user_input)

        print(f"\nMarich: {bot_answer}\n")


def main():
    chat()

    print(f"\nTotal tokens consumed: {total_token_count}")


if __name__ == "__main__":
    main()
