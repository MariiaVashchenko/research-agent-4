"""
Research Agent з підтримкою RAG.
"""
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from config import OPENAI_API_KEY, MODEL_NAME, SYSTEM_PROMPT, MAX_ITERATIONS
from tools import all_tools


def create_research_agent():
    """
    Створює Research Agent з RAG-можливостями.
    """
    if not OPENAI_API_KEY:
        raise ValueError(
            "API ключ не знайдено! "
            "Додайте OPENAI_API_KEY у файл .env"
        )

    llm = ChatOpenAI(
        model=MODEL_NAME,
        api_key=OPENAI_API_KEY,
        temperature=0.1  # Низька температура для консистентності
    )

    memory = MemorySaver()

    agent = create_react_agent(
        model=llm,
        tools=all_tools,
        checkpointer=memory,
        prompt=SYSTEM_PROMPT,
    )

    return agent


def run_agent(agent, user_input: str, thread_id: str = "default") -> str:
    """
    Запускає агента з заданим запитом.

    Args:
        agent: Екземпляр агента
        user_input: Запит користувача
        thread_id: ID сесії для збереження контексту

    Returns:
        Відповідь агента
    """
    config = {
        "configurable": {
            "thread_id": thread_id
        },
        "recursion_limit": MAX_ITERATIONS
    }

    result = agent.invoke(
        {"messages": [("user", user_input)]},
        config=config
    )

    # Отримуємо останнє повідомлення
    last_message = result["messages"][-1]

    return last_message.content