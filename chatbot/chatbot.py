import os
import logging
from dotenv import load_dotenv
from openai import OpenAI
import tiktoken


# Load environment variables from the .env file.
load_dotenv()

# Read the Groq API key from environment variables.
API_KEY = os.getenv("GROQ_API_KEY")

# Groq provides an OpenAI-compatible API endpoint.
BASE_URL = "https://api.groq.com/openai/v1"

# Model used for both chat and summarization.
MODEL_NAME = "openai/gpt-oss-20b"

# Token limits for user input and conversation history.
MAX_INPUT_TOKENS = 10
MAX_HISTORY_MESSAGES = 6

# Approximate token prices per million tokens.
# Update these values according to your model's pricing.
INPUT_PRICE_PER_MILLION = 0.05
OUTPUT_PRICE_PER_MILLION = 0.08


class ChatBot:
    def __init__(self):
        # Stop initialization if the API key is missing.
        if not API_KEY:
            raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")

        # Initialize the OpenAI client using Groq's API.
        self.llm = OpenAI(
            api_key=API_KEY,
            base_url=BASE_URL,
            timeout=30.0,
        )

        # Store the system prompt separately.
        self.system_message = {
            "role": "system",
            "content": (
                "You are a helpful assistant. Your name is Marich. "
                "Introduce yourself in your first response. "
                "Give short and meaningful answers."
            ),
        }

        # Conversation history contains user and assistant messages.
        self.messages = []

        # Track token usage across chat requests.
        self.input_token_count = 0
        self.output_token_count = 0

        # Track the number of tokens used by all requests,
        # including summarization requests when usage is available.
        self.total_token_count = 0

        # Initialize the tokenizer once instead of repeatedly.
        self.encoding = tiktoken.get_encoding("cl100k_base")

    def bot(self, user_message):
        """Send a message to the AI and return its response."""

        # Add the user's message to the conversation history.
        self.messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        # Send the system prompt along with conversation history.
        conversation = [
            self.system_message,
            *self.messages,
        ]

        try:
            # Request a streaming response from the model.
            response = self.llm.chat.completions.create(
                model=MODEL_NAME,
                messages=conversation,
                stream=True,
                stream_options={"include_usage": True},
            )

            assistant_response = ""

            # Read the response chunk by chunk.
            for chunk in response:
                if chunk.choices:
                    content = chunk.choices[0].delta.content

                    if content:
                        # Display the response as it arrives.
                        print(content, end="", flush=True)
                        assistant_response += content

                # Usage information is usually available
                # in the final streaming chunk when supported.
                if chunk.usage:
                    self.input_token_count += chunk.usage.prompt_tokens
                    self.output_token_count += chunk.usage.completion_tokens
                    self.total_token_count += chunk.usage.total_tokens

            print()

            # Save the assistant's response to conversation history.
            self.messages.append(
                {
                    "role": "assistant",
                    "content": assistant_response,
                }
            )

            # Summarize older messages before trimming history.
            self.summarize_messages()

            # Keep the conversation history within a reasonable size.
            self.trim_messages()

            return assistant_response

        except Exception:
            # Remove the failed user message from history so
            # it does not remain as an unanswered message.
            if self.messages and self.messages[-1]["role"] == "user":
                self.messages.pop()

            logging.error("The LLM request failed.")

            return "Sorry, something went wrong while contacting the AI."

    def chat(self):
        """Run the interactive chat loop."""

        while True:
            user_input = input("Ask something (type 'q' to quit): ").strip()

            # Check the exit command before token validation.
            if user_input.lower() == "q":
                print("Good luck!")
                break

            # Reject empty messages.
            if not user_input:
                print("Please enter a message.")
                continue

            # Count tokens in the user's input.
            token_count = len(self.encoding.encode(user_input))

            # Enforce the input token limit.
            if token_count > MAX_INPUT_TOKENS:
                print(
                    f"Your message exceeds the "
                    f"{MAX_INPUT_TOKENS}-token limit. "
                    "Please try a shorter message."
                )
                continue

            # Get the assistant's response.
            answer = self.bot(user_input)

            print(f"\nMarich: {answer}\n")

    def report(self):
        """Display conversation history and token usage."""

        print("\n--- Conversation History ---")

        # Display the system prompt.
        print(self.system_message)

        # Display conversation messages.
        for message in self.messages:
            print(message)

        print("\n--- Usage Report ---")
        print(f"Total tokens: {self.total_token_count}")
        print(f"Input tokens: {self.input_token_count}")
        print(f"Output tokens: {self.output_token_count}")

        # Calculate estimated API cost.
        input_cost = self.input_token_count * INPUT_PRICE_PER_MILLION / 1_000_000

        output_cost = self.output_token_count * OUTPUT_PRICE_PER_MILLION / 1_000_000

        total_cost = input_cost + output_cost

        print(f"Estimated cost: ${total_cost:.8f}")

    def trim_messages(self):
        """Keep only the most recent conversation messages."""

        # Preserve the latest messages without removing
        # the system prompt, which is stored separately.
        self.messages = self.messages[-MAX_HISTORY_MESSAGES:]

    def summarize_messages(self):
        """Summarize older messages to preserve conversation context."""

        # Summarize only when the conversation becomes long.
        if len(self.messages) <= MAX_HISTORY_MESSAGES:
            return

        # Keep the latest messages as normal conversation history.
        old_messages = self.messages[:-MAX_HISTORY_MESSAGES]
        recent_messages = self.messages[-MAX_HISTORY_MESSAGES:]

        try:
            # Convert older messages into a concise summary.
            response = self.llm.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Summarize the conversation concisely. "
                            "Preserve important facts, preferences, "
                            "decisions, and unresolved questions."
                        ),
                    },
                    *old_messages,
                ],
                stream=False,
            )

            summary = response.choices[0].message.content

            # Count tokens used by the summarization request.
            if response.usage:
                self.input_token_count += response.usage.prompt_tokens
                self.output_token_count += response.usage.completion_tokens
                self.total_token_count += response.usage.total_tokens

            # Store the summary as a developer-independent
            # assistant context message.
            summary_message = {
                "role": "assistant",
                "content": (f"Summary of earlier conversation:\n{summary}"),
            }

            # Keep the summary and recent messages.
            self.messages = [
                summary_message,
                *recent_messages,
            ]

        except Exception:
            # If summarization fails, keep the original history.
            logging.error("Conversation summarization failed.")


def main():

    bot = ChatBot()

    try:
        bot.chat()
    finally:
        # Display usage information when the chat ends.
        bot.report()


# Run the chatbot only when this file is executed directly.
if __name__ == "__main__":
    main()
