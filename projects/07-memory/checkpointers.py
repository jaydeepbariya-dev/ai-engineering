import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.postgres import PostgresSaver
from langchain.agents.middleware import SummarizationMiddleware

dotenv.load_dotenv()


class Agent:
    def __init__(self, checkpointer=None):
        self.llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.5)
        self.agent = create_agent(
            model=self.llm,
            tools=[],
            system_prompt="give short answer",
            checkpointer=checkpointer or InMemorySaver(),
            middleware=SummarizationMiddleware(
                model=self.llm, trigger=("tokens", 500), keep=("messages", 5)
            ),
        )

    def chat_loop(self):
        active_session = "session_1"

        while True:
            user_input = input("Ask something(type 'q' for termination): ")

            if user_input == "q":
                print("good luck")
                break

            if user_input == "ch":
                print("session changed")
                active_session = "session_2"
                continue

            config = {"configurable": {"thread_id": active_session}}

            response = self.agent.invoke(
                {"messages": [HumanMessage(content=user_input)]}, config=config
            )

            print(response["messages"][-1].content)


def main():
    db_url = os.getenv("DATABASE_URL")

    if db_url:
        with PostgresSaver.from_conn_string(db_url) as checkpointer:
            checkpointer.setup()
            print("PostgreSQL connection successful!")
            agent = Agent(checkpointer)
            agent.chat_loop()
    else:
        agent = Agent()
        agent.chat_loop()


if __name__ == "__main__":
    main()
