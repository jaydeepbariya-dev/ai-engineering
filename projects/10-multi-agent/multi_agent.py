import dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

dotenv.load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.7)


def fruit_info(fruit_name: str) -> str:
    """description: look up info about a fruit
    Parameters:
        fruit_name: str -> name of fruit
    Returns:
        str -> info about fruit
    """
    facts = {
        "tomato": "its red",
        "apple": "its red and white",
    }
    return facts.get(fruit_name.lower(), f"No specific info found for {fruit_name}")


def veggie_info(veggie_name: str) -> str:
    """description: look up info about a vegetable
    Parameters:
        vegetable_name: str -> name of vegetable
    Returns:
        str -> info about vegetable
    """
    facts = {"carrot": "its carrot", "bittegoud": "its bitter"}
    return facts.get(veggie_name.lower(), f"No specific info found for {veggie_name}")


fruit_agent = create_agent(
    model=llm,
    tools=[fruit_info],
    system_prompt="you are fruit expert. respond in one sentence.",
)

veggie_agent = create_agent(
    model=llm,
    tools=[veggie_info],
    system_prompt="you are vegitable expert. respond in one sentence.",
)


def ask_fruit_expert(question: str) -> str:
    """Ask the fruit expert. Use for all fruit questions."""
    response = fruit_agent.invoke({"messages": [{"role": "user", "content": question}]})

    return response["messages"][-1].content


def ask_vegetable_expert(question: str) -> str:
    """Ask the vegetable expert. Use for all vegetable questions."""
    response = veggie_agent.invoke(
        {"messages": [{"role": "user", "content": question}]}
    )

    return response["messages"][-1].content


main_agent = create_agent(
    model=llm,
    tools=[ask_fruit_expert, ask_vegetable_expert],
    system_prompt="you have two experts: ask_fruit_expert and ask_vegetable_expert. Always delegate questions to appropriate specific agent",
)

res = main_agent.invoke(
    {"messages": [{"role": "user", "content": "is tomato a red color fruit ?"}]}
)

print(res["messages"][-1].content)
