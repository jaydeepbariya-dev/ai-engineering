import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field

dotenv.load_dotenv()


class User(BaseModel):
    name: str = Field(description="the name of the user")
    age: int = Field(description="age of the user")
    companies: list[str] = Field(description="companies asscocited with user")
    net_worth: str = Field(description="the net worth of user")


class Agent:
    def __init__(self):
        self.llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.5)

    def chat(self):
        structured_llm = self.llm.with_structured_output(User, method="json_schema")

        response = structured_llm.invoke(
            "My father is Elon Musk, born on June 28, 1971, in Pretoria, South Africa. He is a famous entrepreneur and businessman. He is the founder of Tesla and SpaceX. He is hardworking, intelligent, and innovative. He inspires me to dream big and never give up."
        )

        print(response)


def main():
    agent = Agent()
    agent.chat()


if __name__ == "__main__":
    main()
